import streamlit as st

st.title("💰 SmartSpend AI")
st.subheader("Budget Companion for Students")

# Initialize session state
if "expenses" not in st.session_state:
    st.session_state.expenses = []

budget = st.number_input(
    "Enter your monthly budget (₹)",
    min_value=0,
    key="budget_input"
)

expense = st.number_input(
    "Enter expense amount (₹)",
    min_value=0,
    key="expense_input"
)

category = st.selectbox(
    "Select Category",
    ["Food", "Travel", "Rent", "Shopping", "Other"],
    key="category_select"
)

if st.button("Add Expense", key="add_button"):
    st.session_state.expenses.append(
        {"amount": expense, "category": category}
    )
    st.success(f"Added ₹{expense} for {category}")

# Display summary
if st.session_state.expenses:
    st.subheader("📊 Expense Summary")

    total_spent = sum(item["amount"] for item in st.session_state.expenses)
    remaining = budget - total_spent

    st.write(f"Total Spent: ₹{total_spent}")
    st.write(f"Remaining Budget: ₹{remaining}")

    if remaining < 0:
        st.error("⚠️ You have exceeded your budget!")
import pandas as pd
import matplotlib.pyplot as plt

if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)

    st.subheader("📋 Expense Table")
    st.dataframe(df)

    st.subheader("📊 Category-wise Spending")

    category_totals = df.groupby("category")["amount"].sum()

    fig, ax = plt.subplots()
    ax.pie(category_totals, labels=category_totals.index, autopct="%1.1f%%")
    ax.set_title("Spending Distribution")
    st.pyplot(fig)

    highest_category = category_totals.idxmax()

    st.subheader("🤖 Smart Suggestion")
    st.warning(
        f"You are spending most on {highest_category}. "
        f"Consider reducing it by 10-15% to save more."
    )