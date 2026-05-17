import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta
import os

fake = Faker()

os.makedirs("data", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# ----------------------------
# 1. CONTACTS (500 USERS)
# ----------------------------
contacts = []

for i in range(500):
    contacts.append({
        "id": i + 1,
        "name": fake.name(),
        "email": fake.email(),
        "timezone": "Asia/Kolkata"
    })

df_contacts = pd.DataFrame(contacts)
df_contacts.to_csv("data/contacts.csv", index=False)

# ----------------------------
# 2. TEMPLATES (REALISTIC)
# ----------------------------
templates = [
    {
        "id": 1,
        "subject": "Reminder: {{name}}, Action Required",
        "body": "Hi {{name}},\n\nThis is a reminder regarding your pending task.\nPlease complete it before deadline.\n\nRegards,\nTeam"
    },
    {
        "id": 2,
        "subject": "Meeting Alert for {{name}}",
        "body": "Hello {{name}},\n\nYour meeting is scheduled soon.\nBe prepared.\n\nThanks"
    }
]

pd.DataFrame(templates).to_csv("data/templates.csv", index=False)

# ----------------------------
# 3. REMINDERS (200+ EVENTS)
# ----------------------------
reminders = []

for i in range(200):
    reminders.append({
        "id": i + 1,
        "title": fake.sentence(nb_words=4),
        "contact_id": random.randint(1, 500),
        "time": (datetime.now() + timedelta(minutes=random.randint(1, 1440))).strftime("%Y-%m-%d %H:%M"),
        "repeat": random.choice(["once", "daily", "weekly"])
    })

pd.DataFrame(reminders).to_csv("data/reminders.csv", index=False)

# ----------------------------
# 4. EMAIL LOGS (REALISTIC HISTORY)
# ----------------------------
logs = []

statuses = ["SENT", "FAILED", "BOUNCED"]

for i in range(300):
    logs.append({
        "status": random.choices(statuses, weights=[80, 15, 5])[0],
        "email": fake.email(),
        "time": (datetime.now() - timedelta(minutes=random.randint(1, 5000))).strftime("%Y-%m-%d %H:%M"),
        "message": fake.sentence()
    })

pd.DataFrame(logs).to_csv("logs/email_logs.csv", index=False)

print("PREMIUM DATASET GENERATED (500+ contacts, 200+ reminders, 300 logs)")