import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

token_url = "https://" + "oauth2." + "googleapis.com" + "/token"

creds = Credentials(
    token=None,
    refresh_token=os.environ["YT_REFRESH_TOKEN"],
    token_uri=token_url,
    client_id=os.environ["YT_CLIENT_ID"],
    client_secret=os.environ["YT_CLIENT_SECRET"],
)

youtube = build("youtube", "v3", credentials=creds)

request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": os.environ["VIDEO_TITLE"],
            "description": os.environ.get("VIDEO_DESCRIPTION", ""),
            "categoryId": "22",
        },
        "status": {
            "privacyStatus": os.environ.get("PRIVACY_STATUS", "private"),
        },
    },
    media_body=MediaFileUpload(
        os.environ["VIDEO_PATH"], chunksize=-1, resumable=True
    ),
)

response = request.execute()
print(f"Upload complete! Video ID: {response['id']}")
