from cryptography.fernet import Fernet, InvalidToken

KEY = b"qb1IeCsY7etrSynXOTZyXp8ebwWFvIMYgibW93STBlg="

cipher = Fernet(KEY)


def encrypt_message(message: str):
    return cipher.encrypt(message.encode()).decode()


def decrypt_message(message: str):
    try:
        return cipher.decrypt(message.encode()).decode()
    except InvalidToken:
        # Agar message pehle se plain text hai
        return message