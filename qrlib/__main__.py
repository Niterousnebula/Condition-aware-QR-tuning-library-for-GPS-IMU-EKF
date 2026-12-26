"""python -m qrlib [--seeds 0 1 2] [--datasets ...] [--builders llm gwo bo] [--smoke] [--init-mode] [--onestep]

Each drive builds its library offline on the training part (--init-mode: causally while driving, from the drive
start), then runs every method on its test part (normal GPS, the 15 m section, the outage). One folder per seed:
results/main/seed_<s>/<dataset>/. A finished (seed, dataset) is skipped unless --force, so an interrupted
run resumes. Ablations go to their own folders: --init-mode (library built causally while driving, from the
drive start, instead of offline on the training part) -> results/initmode/, --delta-score (the displacement
score instead of the innovation score) -> results/delta/, --no-close (no closest-to-THETA0 rule: the best
score wins) -> results/noclose/, --onestep (score without simulated dropouts) -> results/onestep/, --narrow-q
(Q over THETA0 +- 1 decade, not +- 3) -> results/narrowq/; --smoke
(tiny budgets) writes to results_smoke/ instead. python -m qrlib.report then writes the paper's tables and figures.
A run adds its builders to a folder that holds others (python -m qrlib --builders gwo bo, then --builders llm):
their rows stay. The offline searches of all of a drive's draws run in lockstep (BATCH_BUILD): GWO and BO batched
on the GPU, the LLM on the CPU with its requests sharing the server's slots. --jobs N (default PARALLEL_DRIVES)
runs N drives side by side, one process each, logging to run_<drive>.log.
"""
import argparse
import os
import subprocess
import sys
import time

import LLM_config

from . import config as C, runs


def out_root(smoke=False, init_mode=False, onestep=False, narrow_q=False, delta=False, no_close=False,
             noise="white", truth=False):
    """results[_smoke]/<scenario>/ as in paper 1: main, or the ablation's name (several joined by _)."""
    name = "_".join(k for k, on in (("initmode", init_mode), ("delta", delta), ("noclose", no_close),
                                    ("onestep", onestep), ("narrowq", narrow_q)) if on) or "main"
    name += "_truth" if truth else ""
    name += "" if noise == "white" else "_" + noise
    return C.ROOT / ("results_smoke" if smoke else "results") / name


def run_parallel(a, root, drives, log):
    """One child process per drive (this command with --datasets <drive> --jobs 1), at most a.jobs at a time, each
    with an equal share of the CPU threads and its output in run_<drive>.log. A drive whose process fails (a crash)
    runs once more after the others, alone and without --force, so only its unfinished draws run. Returns the
    drives that failed twice."""
    args = ["--seeds", *map(str, a.seeds), "--builders", *a.builders, "--jobs", "1", "--child",
            "--llm-url", a.llm_url, "--llm-model", a.llm_model, "--device", a.device, "--noise", a.noise]
    for flag in ("smoke", "init_mode", "delta_score", "no_close", "onestep", "narrow_q", "truth"):
        if getattr(a, flag):
            args.append("--" + flag.replace("_", "-"))
    n = min(a.jobs, len(drives))
    # the cores this job may use: on a shared cluster node os.cpu_count() counts every job's cores
    cpus = int(os.environ.get("QRLIB_CPUS") or 0) or (
        len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count() or 2)
    waiting, running, retry, failed = [(ds, 1) for ds in drives], {}, [], []
    while waiting or running or retry:
        if not waiting and not running:                # the crashed drives, one at a time
            waiting, retry, n = retry, [], 1
        while waiting and len(running) < n:
            ds, attempt = waiting.pop(0)
            path = root / f"run_{runs.slug(ds)}.log"
            f = open(path, "a", encoding="utf-8")
            env = {**os.environ, "QRLIB_THREADS": str(max(1, cpus // n))}
            force = ["--force"] if a.force and attempt == 1 else []
            p = subprocess.Popen([sys.executable, "-m", "qrlib", *args, *force, "--datasets", ds], cwd=C.ROOT,
                                 env=env, stdout=f, stderr=subprocess.STDOUT)
            running[ds] = (p, f, path, time.time(), attempt)
            log(f"=== {ds}: started" + (" again, alone" if attempt > 1 else "") + f" (log {path.name})")
        time.sleep(2)
        for ds, (p, f, path, t, attempt) in list(running.items()):
            if p.poll() is None:
                continue
            f.close()
            del running[ds]
            if p.returncode:
                tail = path.read_text(encoding="utf-8", errors="replace").splitlines()[-15:]
                log(f"=== {ds}: FAILED (exit {p.returncode}) after {(time.time() - t) / 60:.1f} min"
                    + ("; will run again once the others finish" if attempt == 1 else "") + "; last lines:" + chr(10)
                    + chr(10).join("    " + line for line in tail))
                if attempt == 1:
                    retry.append((ds, 2))
                else:
                    failed.append(ds)
            else:
                log(f"=== {ds}: done in {(time.time() - t) / 60:.1f} min")
    return failed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seeds", nargs="+", type=int, default=list(C.SEEDS))
    ap.add_argument("--datasets", nargs="+", default=list(C.DATASETS))
    ap.add_argument("--builders", nargs="+", default=["llm", "gwo", "bo"], help="llm, gwo, bo")
    ap.add_argument("--smoke", action="store_true", help="tiny budgets")
    ap.add_argument("--init-mode", action="store_true",
                    help="ablation: build the library causally while driving (initialization mode), not offline")
    ap.add_argument("--delta-score", action="store_true",
                    help="ablation: displacement score (GPS vs predicted displacement) instead of the innovation score")
    ap.add_argument("--no-close", action="store_true",
                    help="ablation: the best innovation score wins (not the closest to THETA0 of the near-best)")
    ap.add_argument("--onestep", action="store_true", help="ablation: score without simulated GPS dropouts")
    ap.add_argument("--narrow-q", action="store_true", help="ablation: Q searched over THETA0 +- 1 decade (not +- 3)")
    ap.add_argument("--truth", action="store_true",
                    help="variant: every score is the position error against the ground truth -> results/main_truth/ "
                    "(what GPS-only tuning leaves on the table; not a deployable system)")
    ap.add_argument("--noise", choices=C.NOISE_MODELS, default=C.NOISE_MODEL,
                    help="GPS error model of the noise sections -> results/main_<model>/ (draws: make_noisy_gps.py --noise)")
    ap.add_argument("--force", action="store_true", help="rerun (seed, dataset) pairs that are already done")
    ap.add_argument("--no-seed-batch", action="store_true",
                    help="no lockstep: each draw's searches run alone, one drive at a time (paper 1's --no-seed-batch)")
    ap.add_argument("--jobs", type=int, default=C.PARALLEL_DRIVES, help="drives run side by side, one process each")
    ap.add_argument("--child", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--llm-url", default=LLM_config.URL, help="llama-server chat endpoint (default Qwen3.5-9B on 8070)")
    ap.add_argument("--llm-model", default=LLM_config.MODEL, help="the server's --alias")
    ap.add_argument("--device", default="cpu", help="for the filter's single runs (the CPU is 3-5x faster than the GPU at "
                    "their batch sizes); the GWO and BO offline searches are batched on the GPU (C.BATCH_BUILD); the LLM "
                    "always runs on the GPU")
    a = ap.parse_args(argv)
    for b in a.builders:
        if b not in ("llm", "gwo", "bo"):
            ap.error(f"unknown builder {b}")
    LLM_config.URL, LLM_config.MODEL = a.llm_url, a.llm_model
    C.INIT_MODE = a.init_mode
    C.NOISE_MODEL = a.noise
    if a.no_seed_batch:
        C.BATCH_BUILD, a.jobs = False, 1
    C.SCORE_KIND = "truth" if a.truth else "delta" if a.delta_score else "innovation"
    C.SCORE_DROPOUT = not a.onestep
    if a.no_close:
        C.CLOSEST = False
    if a.narrow_q:
        C.Q_SPAN = 1.0
    if "llm" in a.builders:
        import LLM
        LLM.check_server()
    if os.environ.get("QRLIB_THREADS"):                # a child: it runs drives, so torch is loaded anyway
        import torch
        torch.set_num_threads(int(os.environ["QRLIB_THREADS"]))
    root = out_root(a.smoke, a.init_mode, a.onestep, a.narrow_q, a.delta_score, a.no_close, a.noise, a.truth)
    root.mkdir(parents=True, exist_ok=True)
    # a child's output already goes to its run_<drive>.log
    logf = open(os.devnull if a.child else root / "run.log", "a", encoding="utf-8")
    logf.write(f"--- seeds {a.seeds}, builders {a.builders}; llm: {LLM_config.MODEL} at {LLM_config.URL}, "
               f"thinking {LLM_config.THINKING}; library: {'initialization mode' if C.INIT_MODE else 'offline build'}; "
               f"score {C.SCORE_KIND}, closest rule {C.CLOSEST}, dropouts {C.SCORE_DROPOUT}; Q span {C.Q_SPAN}" + "\n")

    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n")
        logf.flush()

    t0 = time.time()
    failed = []
    if a.jobs > 1:
        drives = [ds for ds in a.datasets if a.force or not all(
            runs.is_done(root / f"seed_{s}" / runs.slug(ds), a.builders) for s in a.seeds)]
        if len(drives) > 1:
            failed = run_parallel(a, root, drives, log)
            a.datasets = []                            # all run by the children
    if a.datasets:                                     # torch only where the drives run (see qrlib.runs)
        from . import evaluate
        batched = evaluate.batch_builders(a.builders)
    for ds in a.datasets:                              # drive by drive: its draws share the batched passes
        todo = []
        for seed in a.seeds:
            out_dir = root / f"seed_{seed}" / runs.slug(ds)
            if runs.is_done(out_dir, a.builders) and not a.force:
                log(f"=== seed {seed}, {ds}: done already (--force to rerun)")
            else:
                todo.append(seed)
        preps, built = {}, {}
        if batched and todo:
            for seed in todo:
                C.SEED = seed
                log(f"=== seed {seed}, {ds}: preparing")
                preps[seed] = evaluate.prepare(ds, a.smoke, a.device, log)
            built = evaluate.prebuild(ds, preps, batched, log)
        for seed in todo:
            C.SEED = seed
            log(f"=== seed {seed}")
            evaluate.run(ds, a.builders, smoke=a.smoke, device=a.device, log=log,
                         out_dir=root / f"seed_{seed}" / runs.slug(ds), prep=preps.pop(seed, None),
                         prebuilt=built.pop(seed, None), reuse=not a.force)
    if a.child:
        return
    log(f"all done in {(time.time() - t0) / 60:.1f} min, results in {root}")
    if failed:
        sys.exit(f"failed: {', '.join(failed)}")


if __name__ == "__main__":
    main()
