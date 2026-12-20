"""The LLM half of the experiment; main.py runs the rest (raw GPS, THETA0, Sage-Husa, GWO and BO).

    python llm_main.py             # the LLM in the main run, the truth suite and the gm/ramp/t3 suites, then the
                                   # five LLM ablations, then the tables and figures (resumable)
    python llm_main.py --plan      # what is done and left; runs nothing

It takes the same options as main.py, starts and stops the llama-server itself, and adds its rows to the same
results folders. The two share results/main/.main.lock, so run them one after the other on one machine (in
either order), not side by side.
"""
import main

if __name__ == "__main__":
    main.main(llm=True)
