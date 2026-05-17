import time
import pandas as pd
from datetime import datetime
import os

os.makedirs("logs", exist_ok=True)

def log_email(email, status, message):
    file = "logs/email_logs.csv"

    row = {
        "status": status,
        "email": email,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "message": message
    }

    if os.path.exists(file):
        df = pd.read_csv(file)
        df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    else:
        df = pd.DataFrame([row])

    df.to_csv(file, index=False)


def run_scheduler():
    contacts = pd.read_csv("data/contacts.csv")

    print("🚀 Scheduler running...")

    while True:
        for i, row in contacts.iterrows():
            # simulate email send
            status = "SENT"
            message = "Reminder delivered successfully"

            log_email(row["email"], status, message)
            print(f"Sent → {row['email']}")

        time.sleep(60)  # runs every 60 seconds