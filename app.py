import streamlit as st
from storage import load_tickets, new_ticket
from queue_report import build_queue

st.set_page_config(page_title="TicketTriage", page_icon="🎫", layout="wide")
st.title("🎫 TicketTriage")
st.write("Customer messages come in. Each one is labelled and the urgent ones go to the top.")

# Tickets added on the web page last until the page is refreshed
if "tickets" not in st.session_state:
    st.session_state.tickets = load_tickets("data/tickets.txt")

with st.form("new", clear_on_submit=True):
    message = st.text_input("Type a customer message")
    if st.form_submit_button("Submit") and message.strip():
        new_ticket(st.session_state.tickets, message)
        added = build_queue([st.session_state.tickets[-1]])[0]
        st.success(f"{added['id']} → {added['category']}, {added['priority']} priority")

queue = build_queue(st.session_state.tickets)
c1, c2, c3 = st.columns(3)
for column, level in [(c1, "High"), (c2, "Medium"), (c3, "Low")]:
    column.metric(level + " priority", len([t for t in queue if t["priority"] == level]))

choice = st.selectbox("Show category", ["All", "Security", "Billing", "Account", "Bug", "General"])
st.dataframe([t for t in queue if choice == "All" or t["category"] == choice])

st.subheader("Tickets per category")
counts = {}
for ticket in queue:
    counts[ticket["category"]] = counts.get(ticket["category"], 0) + 1
st.bar_chart({"Category": list(counts.keys()), "Tickets": list(counts.values())},
             x="Category", y="Tickets")
