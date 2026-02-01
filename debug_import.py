import sys
import os
import traceback

sys.path.append(os.getcwd())
print("Path added. Importing api.main...", flush=True)

try:
    from api import main
    print("Import api.main successful!", flush=True)
except Exception as e:
    print(f"Caught exception: {e}", flush=True)
    traceback.print_exc()
except SystemExit as e:
    print(f"Caught SystemExit: {e}", flush=True)
except:
    print("Caught something else!", flush=True)
    traceback.print_exc()
