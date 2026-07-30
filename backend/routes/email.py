from fastapi import APIRouter, UploadFile, File, Form
from database import emails_collection
from bson import ObjectId
from utils.encryption import encrypt_message, decrypt_message
from utils.spam_detector import detect_spam


import os
import shutil

router = APIRouter()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==========================
# Compose Email
# ==========================
@router.post("/compose")
async def compose_email(
    sender: str = Form(...),
    receiver: str = Form(...),
    subject: str = Form(...),
    message: str = Form(...),
    attachment: UploadFile = File(None)
):

    print("\n==============================")
    print("🔥 COMPOSE API CALLED")
    print("==============================")

    # Spam / Phishing Detection
    print("🛡️ Checking email security...")

    ai_report = detect_spam(subject, message)

    print("✅ Security Report:")
    print(ai_report)

    # Block suspicious email
    if ai_report.get("is_spam") == True:
        return {
            "status": "Blocked ❌",
            "ai_report": ai_report
        }

    # Save attachment
    filename = None

    if attachment:
        filename = attachment.filename

        filepath = os.path.join(
            UPLOAD_FOLDER,
            filename
        )

        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(
                attachment.file,
                buffer
            )

    # Encrypt message before storing
    email_data = {
        "sender": sender,
        "receiver": receiver,
        "subject": subject,
        "message": encrypt_message(message),
        "attachment": filename
    }

    emails_collection.insert_one(email_data)

    print("📧 Email saved successfully!")

    return {
        "status": "Email Sent Successfully ✅",
        "ai_report": ai_report
    }


# ==========================
# Inbox
# ==========================
@router.get("/inbox/{email}")
def inbox(email: str):

    emails = []

    for mail in emails_collection.find(
        {"receiver": email}
    ):

        mail["_id"] = str(mail["_id"])

        mail["message"] = decrypt_message(
            mail["message"]
        )

        emails.append(mail)

    return emails


# ==========================
# Sent Emails
# ==========================
@router.get("/sent/{email}")
def sent(email: str):

    emails = []

    for mail in emails_collection.find(
        {"sender": email}
    ):

        mail["_id"] = str(mail["_id"])

        mail["message"] = decrypt_message(
            mail["message"]
        )

        emails.append(mail)

    return emails


# ==========================
# Delete Email
# ==========================
@router.delete("/delete/{id}")
def delete_email(id: str):

    result = emails_collection.delete_one(
        {"_id": ObjectId(id)}
    )

    if result.deleted_count == 1:

        return {
            "status": "Email Deleted Successfully ✅"
        }

    return {
        "status": "Email Not Found ❌"
    }


# ==========================
# Search Email
# ==========================
@router.get("/search/{email}/{text}")
def search_email(
    email: str,
    text: str
):

    emails = []

    for mail in emails_collection.find(
        {"receiver": email}
    ):

        mail["_id"] = str(mail["_id"])

        mail["message"] = decrypt_message(
            mail["message"]
        )

        search_text = text.lower()

        if (
            search_text in mail["subject"].lower()
            or search_text in mail["message"].lower()
            or search_text in mail["sender"].lower()
        ):

            emails.append(mail)

    return emails