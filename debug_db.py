import os
import sys
from dotenv import load_dotenv

# Add parent directory to path
sys.path.append(os.getcwd())

print("Loading .env file...")
load_dotenv()

supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_SERVICE_KEY") or os.getenv("SUPABASE_KEY")

print(f"SUPABASE_URL exists: {bool(supabase_url)}")
print(f"SUPABASE_KEY exists: {bool(supabase_key)}")

if not supabase_url or not supabase_key:
    print("Missing environment variables!")
    sys.exit(1)

try:
    print("Importing supabase...")
    from supabase import create_client
    
    print("Creating client...")
    supabase = create_client(supabase_url, supabase_key)
    print("Client created successfully.")
    
    print("Testing connection (creating/checking table)...")
    # Trying the SQL execution from run_migration
    migration_sql = "SELECT NOW();"
    try:
        response = supabase.rpc('exec_sql', {'sql': migration_sql}).execute()
        print("RPC exec_sql success:", response)
    except Exception as e:
        print(f"RPC exec_sql failed (might be permissions or function missing): {e}")
        print("Trying simple select from perfumes...")
        try:
           response = supabase.table("perfumes").select("count", count="exact").execute()
           print("Table select success:", response)
        except Exception as e2:
           print(f"Table select failed: {e2}")

except Exception as e:
    print(f"General Error: {e}")
    import traceback
    traceback.print_exc()
