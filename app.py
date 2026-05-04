import streamlit as st
import pandas as pd
from db.database import insert_data, get_all_data, init_db

# Initialize DB
init_db()

st.set_page_config(page_title="Data Monitor", layout="centered")

st.title("📊 Streamlit Data Monitor")

# Sidebar menu
menu = st.sidebar.selectbox("Menu", ["Add Data", "View Data"])

# -----------------------------
# ADD DATA
# -----------------------------
if menu == "Add Data":
    st.header("➕ Add New Data")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, max_value=100)
    salary = st.number_input("Salary", min_value=0.0)

    if st.button("Submit"):
        insert_data(name, age, salary)
        st.success("✅ Data inserted successfully!")

# -----------------------------
# VIEW DATA
# -----------------------------
elif menu == "View Data":
    st.header("📋 Stored Data")

    data = get_all_data()

    if data:
        df = pd.DataFrame([{
            "ID": d.id,
            "Name": d.name,
            "Age": d.age,
            "Salary": d.salary
        } for d in data])

        st.dataframe(df)

        st.subheader("📈 Salary Chart")
        st.bar_chart(df["Salary"])

    else:
        st.warning("No data found.")