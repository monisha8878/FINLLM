from auth import get_drive_service

service = get_drive_service()
res = service.files().list(pageSize=5).execute()

for f in res.get("files", []):
    print(f["name"], f["id"])