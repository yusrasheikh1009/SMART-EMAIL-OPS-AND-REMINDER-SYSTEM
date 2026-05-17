import streamlit as st
import pandas as pd
import random
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Smart Email Ops Center", layout="wide")

# -------------------------
# 🎨 BEAUTIFUL GRADIENT HEADER
# -------------------------
st.markdown(
    """
    <h1 style="
        text-align:center;
        margin-bottom:10px;
        font-size:42px;
        font-weight:700;
        background: linear-gradient(90deg,#ff6a00,#ee0979,#00c6ff,#7b2ff7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    ">
        📩 Smart Email Ops & Reminder System
    </h1>

    <p style="
        text-align:center;
        font-size:16px;
        color:#e6e6e6;
        margin-top:-10px;
    ">
        Real-time Email Tracking • Insights • Smart Reminder Engine
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")

# -------------------------
# SESSION STATE
# -------------------------
if "logs" not in st.session_state:
    st.session_state.logs = []

# -------------------------
# USERS (EMAIL SYSTEM)
# -------------------------
users = {
    "aarav.sharma@example.com": "Aarav Sharma",
    "neha.verma@example.com": "Neha Verma",
    "rohan.mehta@example.com": "Rohan Mehta",
    "priya.iyer@example.com": "Priya Iyer",
    "karan.singh@example.com": "Karan Singh",
    "ananya.rao@example.com": "Ananya Rao",
    "vikram.joshi@example.com": "Vikram Joshi",
    "sneha.iyer@example.com": "Sneha Iyer"
}

emails = list(users.keys())

# -------------------------
# AUTO GENERATE DATA (20+ PER USER)
# -------------------------
if len(st.session_state.logs) < 160:
    subjects = [
        "Meeting Update", "Project Review", "Invoice Sent", "Deadline Reminder",
        "Weekly Report", "HR Notice", "Client Feedback"
    ]

    for email in emails:
        for _ in range(20):
            st.session_state.logs.append({
                "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Sender": email,
                "Receiver": random.choice(emails),
                "Subject": random.choice(subjects),
                "Priority": random.choice(["Normal", "Important", "Urgent"]),
                "Status": random.choices(
                    ["Sent", "Failed", "Bounced"],
                    weights=[0.75, 0.15, 0.10]
                )[0]
            })

# -------------------------
# 📤 EMAIL INPUT PANEL
# -------------------------
st.subheader("📤 Email Input Panel")

col1, col2, col3 = st.columns(3)

with col1:
    sender = st.selectbox("Sender Email", emails)

with col2:
    receiver = st.selectbox("Receiver Email", emails)

with col3:
    priority = st.selectbox("Priority", ["Normal", "Important", "Urgent"])

subject = st.text_input("Subject", "Project Update / Meeting Reminder")

if st.button("Send Email 🚀"):

    status = random.choices(
        ["Sent", "Failed", "Bounced"],
        weights=[0.75, 0.15, 0.10]
    )[0]

    st.session_state.logs.append({
        "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Sender": sender,
        "Receiver": receiver,
        "Subject": subject,
        "Priority": priority,
        "Status": status
    })

    st.success(f"Email processed → {status}")

# -------------------------
# DATAFRAME
# -------------------------
df = pd.DataFrame(st.session_state.logs)

# -------------------------
# 📊 GLOBAL STATS
# -------------------------
st.subheader("📊 Global Email Statistics")

sent = len(df[df["Status"] == "Sent"])
failed = len(df[df["Status"] == "Failed"])
bounced = len(df[df["Status"] == "Bounced"])

c1, c2, c3 = st.columns(3)
c1.metric("✅ Sent", sent)
c2.metric("❌ Failed", failed)
c3.metric("⚠️ Bounced", bounced)

# -------------------------
# 🎯 DONUT CHART
# -------------------------
st.subheader("📊 Delivery Insights")

chart_df = pd.DataFrame({
    "Status": ["Sent", "Failed", "Bounced"],
    "Count": [sent, failed, bounced]
})

fig1 = px.pie(
    chart_df,
    names="Status",
    values="Count",
    hole=0.55,
    color="Status",
    color_discrete_map={
        "Sent": "#00C853",
        "Failed": "#FF1744",
        "Bounced": "#FF9100"
    }
)

st.plotly_chart(fig1, use_container_width=True)

# -------------------------
# 📈 USER-WISE STACKED BAR CHART
# -------------------------
st.subheader("📈 User-wise Email Performance")

user_stats = df.groupby("Sender")["Status"].value_counts().unstack().fillna(0)

for col in ["Sent", "Failed", "Bounced"]:
    if col not in user_stats.columns:
        user_stats[col] = 0

user_stats = user_stats[["Sent", "Failed", "Bounced"]]

fig2 = go.Figure()

fig2.add_trace(go.Bar(
    y=user_stats.index,
    x=user_stats["Sent"],
    name="Sent",
    orientation="h",
    marker_color="#00C853"
))

fig2.add_trace(go.Bar(
    y=user_stats.index,
    x=user_stats["Failed"],
    name="Failed",
    orientation="h",
    marker_color="#FF1744"
))

fig2.add_trace(go.Bar(
    y=user_stats.index,
    x=user_stats["Bounced"],
    name="Bounced",
    orientation="h",
    marker_color="#FF9100"
))

fig2.update_layout(
    barmode="stack",
    height=500,
    title="User Email Performance Breakdown"
)

st.plotly_chart(fig2, use_container_width=True)

# -------------------------
# 📁 LOGS TABLE
# -------------------------
st.subheader("📁 Email Logs")

st.dataframe(df, use_container_width=True)

# -------------------------
# 📜 ACTIVITY FEED
# -------------------------
st.subheader("📜 Activity Feed (User Specific)")

activity_user = st.selectbox("Select User for Activity Feed", emails)

user_activity = df[
    (df["Sender"] == activity_user) |
    (df["Receiver"] == activity_user)
]

if not user_activity.empty:

    for _, row in user_activity.tail(15).iterrows():

        icon = "✅" if row["Status"] == "Sent" else "❌" if row["Status"] == "Failed" else "⚠️"

        sender_name = users.get(row["Sender"], row["Sender"])
        receiver_name = users.get(row["Receiver"], row["Receiver"])

        st.markdown(f"""
        **{icon} {row['Status']} Email**
        - 📤 From: {sender_name} ({row['Sender']})
        - 📥 To: {receiver_name} ({row['Receiver']})
        - 📝 Subject: {row['Subject']}
        - 🚨 Priority: {row['Priority']}
        - ⏱️ Time: {row['Time']}
        ---
        """)
else:
    st.write(f"No activity found for {activity_user} 🚀")
# -------------------------
# 🔔 SMART REMINDERS (USER-SPECIFIC FIXED)
# -------------------------
st.subheader("🔔 Smart Reminders (User Specific)")

selected_user = st.selectbox("Select User for Reminders", emails)

filtered = df[
    (df["Sender"] == selected_user) &
    (df["Priority"].isin(["Important", "Urgent"]))
]

if not filtered.empty:
    for _, row in filtered.tail(5).iterrows():
        st.info(
            f"📩 ALERT: {row['Priority']} email from {row['Sender']} → {row['Receiver']} | {row['Subject']}"
        )
else:
    st.write(f"No important reminders for {selected_user} 🚀")