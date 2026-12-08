"""
Execute D:\Imarticus Learning- PGA 45\CP2 Project\cp2\cp2_smart_wealth_beginner.ipynb and save all outputs in place.
"""

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
import time
import sys

# Ensure UTF-8 output on Windows console
if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")

def run():
    nb_path = r"D:\Imarticus Learning- PGA 45\CP2 Project\cp2\cp2_smart_wealth_beginner.ipynb"
    print(f"[1] Loading notebook from: {nb_path}")
    with open(nb_path, "r", encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)

    ep = ExecutePreprocessor(timeout=300, kernel_name="python3")
    
    print("[2] Executing cells end-to-end in cp2 directory...")
    start = time.time()
    try:
        ep.preprocess(nb, {"metadata": {"path": r"D:\Imarticus Learning- PGA 45\CP2 Project\cp2"}})
        elapsed = time.time() - start
        print(f"[3] Execution complete in {elapsed:.1f} seconds! Saving notebook with all outputs...")
        with open(nb_path, "w", encoding="utf-8") as f:
            nbformat.write(nb, f)
        print("[OK] cp2_smart_wealth_beginner.ipynb successfully executed and saved.")
    except Exception as e:
        print(f"[ERROR] Failed during notebook execution: {e}")
        with open(nb_path, "w", encoding="utf-8") as f:
            nbformat.write(nb, f)
        raise

if __name__ == "__main__":
    run()
