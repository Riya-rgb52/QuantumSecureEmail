from pymongo import MongoClient

MONGO_URI = "mongodb+srv://RIYA:12%40atlas@cluster0.fx4ikoa.mongodb.net/QuantumSecureEmailDB?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(
    MONGO_URI,
    tls=True,
    tlsAllowInvalidCertificates=True
)

db = client["QuantumSecureEmailDB"]

users_collection = db["users"]
emails_collection = db["emails"]