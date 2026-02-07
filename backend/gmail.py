from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import base64

def get_gmail_service(token_json):
    creds = Credentials.from_authorized_user_info(token_json)
    return build("gmail", "v1", credentials=creds)

def fetch_emails(service, max_results=10):
    results = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    messages = []
    for msg in results.get("messages", []):
        data = service.users().messages().get(
            userId="me",
            id=msg["id"],
            format="full"
        ).execute()

        body = data["payload"]["body"].get("data", "")
        if body:
            body = base64.urlsafe_b64decode(body).decode("utf-8")

        messages.append({
            "subject": data["snippet"],
            "body": body,
            "sender": data["payload"]["headers"][0]["value"]
        })

    return messages
