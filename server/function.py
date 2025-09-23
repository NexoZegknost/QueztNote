from server.connect import *


def createTask(content):
    response = (
        SUPABASE.table("tasks")
        .insert(
            {
                "content": content,
                "state": False,
            }
        )
        .execute()
    )
    if response.data:
        return response.data[0]["id"]
    return None


def queryTask():
    response = SUPABASE.table("tasks").select("*").execute()
    if len(response.data) != 0:
        return True, response.data
    else:
        return False, []


def altarTask(id, content):
    response = (
        SUPABASE.table("tasks").update({"content": content}).eq("id", id).execute()
    )
    if len(response.data) != 0:
        return True
    else:
        return False


def doneTask(id):
    response = SUPABASE.table("tasks").update({"state": True}).eq("id", id).execute()
    if len(response.data) != 0:
        return True
    else:
        return False


def removeTask(id):
    response = SUPABASE.table("tasks").delete().eq("id", id).execute()
    if len(response.data) != 0:
        return True
    else:
        return False


def getLastTaskId():
    response = (
        SUPABASE.table("tasks").select("id").order("id", desc=True).limit(1).execute()
    )
    return response.data[0]["id"]
