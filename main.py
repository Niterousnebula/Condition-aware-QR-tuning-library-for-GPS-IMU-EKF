"""Paper 2 (Library-Based, Condition-Aware Q/R Tuning for GPS-IMU Kalman Filters) in two commands:
main.py runs everything but the LLM (raw GPS, THETA0, Sage-Husa, GWO and BO in the main run, the truth suite
and the gm/ramp/t3 suites); llm_main.py runs the LLM in the same suites and the LLM ablations. Each ends with the
tables and figures, so after both they hold every system.

    python main.py                 # the non-LLM half, resumable
    python llm_main.py             # the LLM half (starts and stops the LLM server itself), resumable
    python main.py --plan          # what is done, what is left and a rough time estimate; runs nothing
    python main.py --plots-only    # rebuild the tables and figures from finished runs
    python main.py --smoke         # tiny budgets, rig car C only, GWO and BO (no LLM): checks the pipeline
    python main.py --force         # run finished steps again (deletes nothing; reruns overwrite)
    python main.py --no-seed-batch # no lockstep over the draws, one drive at a time (slower, same results)

The two share results/main/.main.lock: run them one after the other, in either order.

The LLM is a llama-server on this machine (LLAMA_SERVER below). llm_main.py starts it when the first LLM step
begins and nothing answers on its port, logs it to results/main/llama_server.log and stops it after each LLM
step. A server that was already running is used as it is and left running.

Drives (qrlib.config.DATASETS): iNav-WHU playground00 and street00 and rig cars A-C, each with noise draws of
its degraded sections (5 m, 15 m, outage; make_noisy_gps.py), and PPC nagoya_run1 and UrbanNav odaiba
(660-1241 s) with their real GPS only: no added noise and no outage, split at qrlib.config.SPLIT_FRAC of the
drive, so they have overall RMSE but no 15 m, outage or recovery numbers, and their seeds differ only in the
tuners' randomness.

Steps, each in its own process (so an ablation's settings cannot leak into the next step):
    1. main run        5 seeds x 7 drives (python -m qrlib) -> results/main/seed_<s>/; every run also has raw
                       GPS (scored at every truth sample, each fix held until the next one), THETA0,
                       Sage-Husa and the controls
    2. baselines       (main.py) finished runs (main, noise models, ablations) brought up to date: the Sage-Husa row added,
                       raw GPS rescored with each fix held until the next (python -m qrlib.add_baselines)
    3. truth suite     the same seeds and drives scored against the ground truth (--truth) -> results/main_truth/
    4. noise models    the five sectioned drives on the gm, ramp and t3 draws (--noise) -> results/main_<model>/
    5. ablations       (llm_main.py) LLM only, the first AB_DRAWS reported draws: initialization mode,
                       displacement score, best score wins, one-step score, Q over +- 1 decade -> results/initmode/,
                       delta/, noclose/, onestep/, narrowq/
    6. report          tables and figures (python -m qrlib.report) -> results/main/paper/, and for each noise
                       model -> results/main_<model>/paper/ (README.md and docs/ are written from results/main only)
Within a step the drives run side by side, one process each (qrlib.config.PARALLEL_DRIVES), and each drive's
draws search in lockstep (qrlib.config.BATCH_BUILD): GWO and BO share GPU passes, as paper 1's seeds did; the
LLM's requests reach the server's 8 slots together. Results in results/<scenario>/ (results_smoke/ for --smoke).
The tuners are GWO.py, BO.py and LLM.py, each with its *_config.py, as paper 1's optimizers.

--steps-at-once N runs N of the suites and ablations side by side, for a machine with a large GPU and many cores.
Resumable: a finished (seed, drive) is skipped, so after an interruption run
the same command again. Crashes are run again automatically: a drive whose process dies is retried once on its
own (qrlib run_parallel), and at the end a verification pass checks every (seed, drive) of every step and runs
any incomplete step once more (only what is missing), then rebuilds the tables and figures. The exit code is 1
if anything is still incomplete after that. Everything printed goes to
results/main/main.log, every session is appended to results/main/main_manifest.json, and
results/main/.main.lock marks a run in progress (reset.py refuses to delete while it exists).
"""
import argparse
import json
import os
import platform
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
from qrlib.config import DATASETS as DRIVES  # i2Nav-Robot x2, rig cars A-C, PPC nagoya_run1, UrbanNav odaiba
from qrlib.config import SEEDS  # the held-out noise draws
BUILDERS = ("llm", "gwo", "bo")  # the benchmark: baseline THETA0 (always run) against the GWO, BO and LLM builders
ABLATIONS = (("initialization mode (library built while driving)", "--init-mode", "initmode"),
             ("displacement score (not the innovation score)", "--delta-score", "delta"),
             ("best innovation score wins", "--no-close", "noclose"),
             ("one-step score (no simulated dropouts)", "--onestep", "onestep"),
             ("Q over THETA0 +- 1 decade", "--narrow-q", "narrowq"))
AB_DRAWS = 3                    # ablations run on the first 3 reported draws
NOISE_MODELS = ("gm", "ramp", "t3")  # GPS error models besides white (Section 4.3), each its own suite
SMOKE_DRIVES, SMOKE_BUILDERS, SMOKE_SEEDS = ("rig/carC_outages_s0",), ("gwo", "bo"), (0, 1)
# Minutes per noise draw of each drive with all five drives side by side (the run of 2026-12-07: a drive's wall
# time over its draws): GWO + BO, the LLM (main run), an LLM ablation, the initialization-mode ablation. The LLM
# shares the server's 8 slots with the other drives, so its time depends on all of them running together.
MINUTES = {"inavwhu/playground00_outages_s0": (10.8, 14.8, 17.2, 25.6),
           "inavwhu/street00_outages_s0": (11.3, 15.7, 18.2, 26.3),       # LLM: estimated (that run crashed)
           "rig/carA_outages_s0": (3.2, 9.7, 11.7, 18.0), "rig/carB_outages_s0": (3.1, 8.8, 10.4, 13.0),
           "rig/carC_outages_s0": (2.8, 9.5, 11.1, 18.0),
           # estimated, not timed yet: PPC by its IMU steps (between the rig and i2Nav-Robot) and its length,
           # UrbanNav odaiba as a rig car (fewer IMU steps, similar length)
           "ppc/nagoya_run1": (6.5, 15.0, 17.5, 25.0),
           "urbannav/odaiba_660_1241": (2.8, 9.5, 11.1, 18.0)}
# + the systems' run over the training part for the 5 m section (added after that run): ~1.7 min a draw on
# i2Nav-Robot, ~0.4 on a rig car


def estimate(left, col):
    """Minutes for the (seed, drive) pairs left: the drives run side by side, so the slowest drive decides."""
    per = {}
    for _, d in left:
        per[d] = per.get(d, 0) + MINUTES[d][col]
    return round(max(per.values(), default=0))


LLAMA_SERVER = [r"D:\llama-b9754-bin-win-cuda-13.3-x64\llama-server.exe",
                "-m", r"D:\Modelfile\Qwen_Qwen3.5-9B-Q4_K_M.gguf", "--alias", "qwen35-9b", "-c", "16384",
                "--port", "8070",
                "-np", "8",           # 8 parallel slots: the draws' and drives' requests together
                "--cache-ram", "0"]   # no host prompt cache: by default it holds up to 8 GB of RAM
REPORT = "tables and figures"
SERVER_LOAD_S = 300              # how long to wait for the model to load


def results_root(name="main", smoke=False):
    """results/<scenario>/ (results_smoke/ for --smoke), as in paper 1."""
    return ROOT / ("results_smoke" if smoke else "results") / name


def done(root, seed, ds, builders=None):
    """Finished with the current design (qrlib.config.DESIGN, stamped in run.json by qrlib.evaluate), with every
    builder in builders."""
    from qrlib import runs
    return runs.is_done(root / f"seed_{seed}" / runs.slug(ds), builders)


def steps(smoke, llm=False):
    """(name, python arguments, done?, minutes left) in order. llm=False: main.py's steps (raw GPS, THETA0,
    Sage-Husa, GWO and BO); llm=True: llm_main.py's (the LLM in every suite, and the LLM ablations). Both end
    with the tables and figures."""
    py = []
    if smoke:
        drives, builders, seeds, ab_seeds, ab_builders = SMOKE_DRIVES, SMOKE_BUILDERS, SMOKE_SEEDS, SMOKE_SEEDS[:1], SMOKE_BUILDERS
        extra = ["--smoke"]
    else:
        drives, builders, seeds, ab_seeds, ab_builders = DRIVES, BUILDERS, SEEDS, SEEDS[:AB_DRAWS], ("llm",)
        extra = []
    group = [b for b in builders if (b == "llm") == llm]   # this script's tuners (THETA0 etc. run with any)
    col = 1 if llm else 0
    noisy = [d for d in drives if d.endswith("_outages_s0")]   # drives with sections (the real-GPS ones have none)

    def suite(label, rt, flags, dss):
        if group:
            left = [(s, d) for s in seeds for d in dss if not done(rt, s, d, group)]
            py.append((f"{label}: seeds {list(seeds)} x {len(dss)} drives x {', '.join(group)}",
                       ["-m", "qrlib", *flags, "--seeds", *map(str, seeds), "--builders", *group, "--datasets", *dss,
                        *extra], not left, estimate(left, col)))

    root = results_root(smoke=smoke)
    suite("main run", root, [], drives)
    if not llm:
        # finished runs' baselines brought up to date: Sage-Husa added, raw GPS rescored (evaluate.RAW_GPS)
        # (no tuner runs again; new runs have both), in the main run, the noise models and the ablations
        from qrlib.add_baselines import missing
        for label, r, ss, flags in [
                ("main run", root, seeds, []),
                *[(f"noise {m}", results_root(f"main_{m}"), seeds, ["--noise", m]) for m in ([] if smoke else NOISE_MODELS)],
                *[(f"ablation {base}", results_root(base, smoke), ab_seeds, []) for _, _, base in ABLATIONS]]:
            left = missing(r, ss, drives)
            py.append((f"baselines updated in finished runs: {label}",
                       ["-m", "qrlib.add_baselines", "--root", str(r), "--seeds", *map(str, ss), "--datasets", *drives, *flags],
                       not left, round(0.5 * len(left))))
    # the truth variant: the same seeds and drives with the ground-truth score, no ablations
    suite("truth suite", results_root("main_truth", smoke), ["--truth"], drives)
    # the other GPS error models (make_noisy_gps.py --noise) on the drives with sections; not in --smoke
    for model in ([] if smoke else NOISE_MODELS):
        suite(f"noise {model}", results_root(f"main_{model}", smoke), ["--noise", model], noisy)
    if llm or smoke:
        for name, flag, base in ABLATIONS:
            r = results_root(base, smoke)
            left = [(s, d) for s in ab_seeds for d in drives if not done(r, s, d, ab_builders)]
            py.append((f"ablation: {name}", ["-m", "qrlib", flag, "--seeds", *map(str, ab_seeds), "--builders",
                                             *ab_builders, "--datasets", *drives, *extra],
                       not left, estimate(left, 3 if flag == "--init-mode" else 2)))
    py.append((REPORT, ["-m", "qrlib.report", "--root", str(root)], False, 1))
    for model in ([] if smoke else NOISE_MODELS):   # their own tables (README and docs/ stay with results/main)
        py.append((f"{REPORT} ({model})", ["-m", "qrlib.report", "--root", str(results_root(f"main_{model}")),
                                           "--no-publish"], False, 1))
    return py


class Tee:
    """Copy everything printed into the run log."""

    def __init__(self, path):
        self.f = open(path, "a", encoding="utf-8")

    def __call__(self, line):
        sys.stdout.write(line)
        sys.stdout.flush()
        self.f.write(line)
        self.f.flush()


def run_step(args, log, **extra):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1", **extra}
    p = subprocess.Popen([sys.executable, *args], cwd=ROOT, env=env, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    for line in p.stdout:
        log(line)
    return p.wait()


def start_server(llm, log_path):
    """Start LLAMA_SERVER unless one already answers; returns the process to stop later (None if not ours)."""
    try:
        llm.check_server()
        return None
    except RuntimeError:
        pass
    print(f"starting llama-server (log: {log_path})", flush=True)
    p = subprocess.Popen(LLAMA_SERVER, stdout=open(log_path, "a", encoding="utf-8"), stderr=subprocess.STDOUT)
    for _ in range(SERVER_LOAD_S):
        if p.poll() is not None:
            raise SystemExit(f"llama-server exited with code {p.returncode}; see {log_path}")
        try:
            llm.check_server()
            print("llama-server ready", flush=True)
            return p
        except RuntimeError:
            time.sleep(1)
    p.kill()
    raise SystemExit(f"llama-server not ready after {SERVER_LOAD_S} s; see {log_path}")


def main(llm=False):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", action="store_true", help="print what is done and left, run nothing")
    ap.add_argument("--plots-only", action="store_true", help="only rebuild the tables and figures")
    ap.add_argument("--smoke", action="store_true", help="tiny budgets, rig car C only, GWO and BO, no LLM")
    ap.add_argument("--force", action="store_true", help="run finished steps again")
    ap.add_argument("--no-seed-batch", action="store_true",
                    help="no lockstep over the draws and no drives side by side (slower; the same results to rounding)")
    ap.add_argument("--steps-at-once", type=int, default=int(os.environ.get("QRLIB_STEPS") or 1),
                    help="run this many of the steps side by side (the suites write to separate folders). Each needs "
                         "one free core per drive, or the online update's measured search time grows")
    a = ap.parse_args()

    plan = steps(a.smoke, llm)
    if a.plots_only:
        plan = [s for s in plan if s[0].startswith(REPORT)]
    if a.plan:
        total = 0
        for name, args, finished, minutes in plan:
            state = "done" if finished and not a.force else f"~{minutes} min"
            total += 0 if finished and not a.force else minutes
            print(f"  {'[x]' if finished else '[ ]'} {name:62s} {state}")
        print(f"rough time left: {total / 60:.1f} h (from the timed run of 2026-12-07; the i2Nav-Robot drives dominate)")
        return

    root = results_root(smoke=a.smoke)
    root.mkdir(parents=True, exist_ok=True)
    lock = root / ".main.lock"
    try:                                                # atomic: two runs started together cannot both pass
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise SystemExit(f"{lock} exists: a main.py run is in progress (delete the lock if none is).")
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)
    server = None
    log = Tee(root / "main.log")
    session = {"started": datetime.now().isoformat(timespec="seconds"), "argv": sys.argv[1:],
               "python": sys.version.split()[0], "platform": platform.platform(), "steps": []}
    t0 = time.time()

    def run_one(name, args, force):
        nonlocal server
        if args[1] == "qrlib":
            args = [*args, *(["--force"] if force else []), *(["--no-seed-batch"] if a.no_seed_batch else [])]
        if "llm" in args and server is None and not a.smoke:
            # started only now: the GWO/BO step before it uses the GPU for its batched searches
            sys.path.insert(0, str(ROOT))
            import LLM as llm
            server = start_server(llm, root / "llama_server.log")
        log(f"\n=== {name}\n    python {' '.join(args)}\n")
        s0 = time.time()
        code = run_step(args, log)
        status = "ok" if code == 0 else f"failed (exit {code})"
        log(f"=== {name}: {status} in {(time.time() - s0) / 60:.1f} min\n")
        session["steps"].append({"step": name, "status": status, "minutes": round((time.time() - s0) / 60, 1)})
        if "llm" in args and server is not None:        # free the GPU for the next step's batched GWO/BO searches
            server.terminate()
            server.wait(timeout=30)
            server = None
        return code == 0

    try:
        log(f"\n######## main.py {' '.join(sys.argv[1:])}  {session['started']}\n")
        report_ok = True
        todo = [s for s in plan if s[1][1] == "qrlib" and not s[2]]
        if a.steps_at_once > 1 and len(todo) > 1 and not a.force:   # side by side; the loop below finds them done
            n = min(a.steps_at_once, len(todo))
            if llm and not a.smoke:
                sys.path.insert(0, str(ROOT))
                import LLM
                server = start_server(LLM, root / "llama_server.log")
            cpus = {"QRLIB_CPUS": str(max(1, int(os.environ.get("QRLIB_CPUS") or os.cpu_count() or 1) // n))}
            log(f"\n=== {len(todo)} steps, {n} side by side\n")

            def side(step):
                name, args, s0 = step[0], [*step[1], *(["--no-seed-batch"] if a.no_seed_batch else [])], time.time()
                code = run_step(args, lambda line: log(f"[{name.split(': seeds')[0]}] {line}"), **cpus)
                status = "ok" if code == 0 else f"failed (exit {code})"
                log(f"=== {name}: {status} in {(time.time() - s0) / 60:.1f} min\n")
                session["steps"].append({"step": name, "status": status, "minutes": round((time.time() - s0) / 60, 1)})

            with ThreadPoolExecutor(n) as pool:
                list(pool.map(side, todo))
            if server is not None:
                server.terminate()
                server.wait(timeout=30)
                server = None
            plan = steps(a.smoke, llm)
        for name, args, finished, _ in plan:
            if finished and not a.force:
                log(f"\n=== {name}: done already\n")
                session["steps"].append({"step": name, "status": "skipped (done)"})
                continue
            ok = run_one(name, args, a.force)
            if name.startswith(REPORT):
                report_ok = report_ok and ok
        # Verification: every (draw, drive) of every step must be finished. A step that is not (a drive's process
        # crashed twice, or the step failed) is run once more, without --force, so only what is missing runs;
        # then the tables and figures are rebuilt.
        left = [] if a.plots_only else [p for p in steps(a.smoke, llm) if not p[2] and not p[0].startswith(REPORT)]
        log(f"\n=== verification: " + ("every step is complete\n" if not left else
            f"{len(left)} step(s) incomplete, running them again: {', '.join(p[0] for p in left)}\n"))
        for name, args, _, _ in left:
            run_one(name + " (again)", args, False)
        if left:
            report_ok = all([run_one(n, args, False) for n, args, _, _ in plan if n.startswith(REPORT)])
        failed = [] if a.plots_only else [p[0] for p in steps(a.smoke, llm) if not p[2] and not p[0].startswith(REPORT)]
        if not report_ok:
            failed.append(REPORT)
    finally:
        if server is not None:                          # free the GPU (shared machine)
            server.terminate()
            server.wait(timeout=30)
        lock.unlink(missing_ok=True)
        session["finished"] = datetime.now().isoformat(timespec="seconds")
        man = root / "main_manifest.json"
        hist = json.loads(man.read_text()) if man.exists() else []
        man.write_text(json.dumps(hist + [session], indent=1), encoding="utf-8")
    log(f"\nall steps in {(time.time() - t0) / 60:.1f} min" + (f"; STILL INCOMPLETE: {', '.join(failed)}" if failed else "")
        + f"; tables and figures in {root / 'paper'}\n")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
