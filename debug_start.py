import sys
import os
sys.path.append(os.getcwd())
try:
    print("Attempting to import api.main...")
    from api import main
    print("Import successful")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
