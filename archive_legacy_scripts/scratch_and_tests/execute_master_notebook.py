"""
Execute Smart_Wealth_Management_Master_Analytics.ipynb and save all outputs in place.
"""

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
import time
import sys

# Ensure UTF-8 output on Windows console
if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")

def run():
    print("[1] Loading notebook...")
    with open("Smart_Wealth_Management_Master_Analytics.ipynb", "r", encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    
    print("[2] Executing cells end-to-end (this may take ~30-60 seconds)...")
    start = time.time()
    try:
        ep.preprocess(nb, {"metadata": {"path": "."}})
        elapsed = time.time() - start
        print(f"[3] Execution complete in {elapsed:.1f} seconds! Saving notebook with all outputs...")
        with open("Smart_Wealth_Management_Master_Analytics.ipynb", "w", encoding="utf-8") as f:
            nbformat.write(nb, f)
        print("[OK] Smart_Wealth_Management_Master_Analytics.ipynb successfully executed and saved.")
    except Exception as e:
        print(f"[ERROR] Failed during notebook execution: {e}")
        # Save whatever ran up to the error
        with open("Smart_Wealth_Management_Master_Analytics.ipynb", "w", encoding="utf-8") as f:
            nbformat.write(nb, f)
        raise

if __name__ == "__main__":
    run()
