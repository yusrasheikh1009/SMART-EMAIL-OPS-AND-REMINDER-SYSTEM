import time
import pandas as pd
from datetime import datetime
import os
import random

# =========================
# FILE PATHS
# =========================
REMINDER_FILE = "data/reminders.csv"
LOG_FILE = "logs/email_logs.csv"

os.makedirs("logs", exist_ok=True)

# =========================
# LOAD REMINDERS (ONCE ONLY)
# =========================
def load_reminders():
    if os.path.exists(REMINDER_FILE):
        df = pd.read_csv(REMINDER_FILE)
        return df
    return pd.DataFrame(columns=["email", "name", "message", "remind_time"])

# =========================
# LOGGING FUNCTION
# =========================
def log_event(email, name, status, message):
    row = {
        "status": status,
        "email": email,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "message": message
    }

    if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > 0:
        df = pd.read_csv(LOG_FILE)
        df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    else:
        df = pd.DataFrame([row])

    df.to_csv(LOG_FILE, index=False)

# =========================
# EMAIL SIMULATION
# =========================
def send_email_sim(email, name, message):
    status = random.choices(
        ["SENT", "FAILED", "BOUNCED"],
        weights=[85, 10, 5]
    )[0]

    log_event(email, name, status, message)
    print(f"[{status}] → {email} | {message}")

# =========================
# REMINDER ENGINE (OPTIMIZED)
# =========================
def run_reminder_engine():
    print("🚀 Reminder Engine Started (FAST MODE)...")

    # Load ONCE
    reminders = load_reminders()

    # Clean datetime ONCE
    reminders["remind_time"] = pd.to_datetime(
        reminders["remind_time"],
        errors="coerce"
    )

    # Track already executed reminders
    executed = set()

    while True:
        now = datetime.now().strftime("%Y-%m-%d %H:%M")

        for idx, row in reminders.iterrows():

            # skip invalid rows
            if pd.isna(row["remind_time"]):
                continue

            # avoid duplicate execution
            if idx in executed:
                continue

            reminder_time = row["remind_time"].strftime("%Y-%m-%d %H:%M")

            if reminder_time == now:
                send_email_sim(
                    row["email"],
                    row["name"],
                    row["message"]
                )
                executed.add(idx)

        time.sleep(5)  # fast check interval

# =========================
# RUN
# =========================
if __name__ == "__main__":
    run_reminder_engine()