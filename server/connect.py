from supabase import Client, create_client

url = "https://ivtrzlqyncyfpskhbfoy.supabase.co"
token = "sb_publishable_WNb_c8lGgd9Q7whjDOQEzg_M8mSVDHW"

SUPABASE: Client = create_client(supabase_url=url, supabase_key=token)
