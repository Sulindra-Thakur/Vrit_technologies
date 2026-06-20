import os
import re
import time
import base64
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def get_gmail_service():
    creds = None

    # token.json already exists?
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    # If no valid creds, login once
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)
    return service


def extract_otp_from_text(text):
    """
    Find 4-8 digit OTP from text.
    Adjust regex if your OTP always 6 digits.
    """
    match = re.search(r"\b(\d{4,8})\b", text)
    return match.group(1) if match else None


def decode_base64url(data):
    if not data:
        return ""
    # Gmail returns URL-safe base64 without proper padding sometimes
    missing_padding = len(data) % 4
    if missing_padding:
        data += "=" * (4 - missing_padding)

    return base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")


def get_email_body(payload):
    body_text = ""

    if "parts" in payload:
        for part in payload["parts"]:
            mime_type = part.get("mimeType", "")
            data = part.get("body", {}).get("data")

            if data and mime_type in ["text/plain", "text/html"]:
                body_text += "\n" + decode_base64url(data)

            # nested multipart support
            if "parts" in part:
                for subpart in part["parts"]:
                    sub_mime = subpart.get("mimeType", "")
                    sub_data = subpart.get("body", {}).get("data")
                    if sub_data and sub_mime in ["text/plain", "text/html"]:
                        body_text += "\n" + decode_base64url(sub_data)
    else:
        data = payload.get("body", {}).get("data")
        if data:
            body_text += decode_base64url(data)

    return body_text


def get_latest_otp_from_gmail(target_email, sender_email=None, retries=12, delay=5):
    """
    Poll Gmail and fetch OTP for the target email.
    retries=12, delay=5 means wait up to 60 sec.
    """
    service = get_gmail_service()

    # Gmail search query
    query_parts = [f"to:{target_email}", "newer_than:1d"]
    if sender_email:
        query_parts.insert(0, f"from:{sender_email}")

    query = " ".join(query_parts)

    for attempt in range(retries):
        print(f"[OTP] Checking Gmail... attempt {attempt + 1}/{retries}")
        results = (
            service.users()
            .messages()
            .list(userId="me", q=query, maxResults=10)
            .execute()
        )

        messages = results.get("messages", [])

        if messages:
            for msg in messages:
                full_msg = (
                    service.users()
                    .messages()
                    .get(userId="me", id=msg["id"], format="full")
                    .execute()
                )

                snippet = full_msg.get("snippet", "")
                payload = full_msg.get("payload", {})
                body = get_email_body(payload)

                combined_text = f"{snippet}\n{body}"
                otp = extract_otp_from_text(combined_text)

                if otp:
                    print("[OTP] OTP found:", otp)
                    return otp

        time.sleep(delay)

    raise Exception("OTP not found in Gmail inbox within timeout")