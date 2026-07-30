import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def analyze_email(subject, message):

    prompt = f"""
You are an AI Cyber Security Expert.

Analyze the email below.

Subject:
{subject}

Message:
{message}

Detect:
1. Spam
2. Phishing
3. Scam
4. Malware Links
5. Urgency Tricks

Return ONLY valid JSON.

Example:

{{
    "risk":"LOW",
    "is_spam":false,
    "reason":"Safe email"
}}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        print("\n========== GEMINI RESPONSE ==========")
        print(response.text)
        print("=====================================\n")

        return json.loads(response.text)

    except Exception as e:

        print("\n========== GEMINI ERROR ==========")
        print(e)
        print("==================================\n")

        return {
            "risk": "UNKNOWN",
            "is_spam": False,
            "reason": str(e)
        }