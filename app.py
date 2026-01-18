import streamlit as st


# ---------- Page Configuration ----------
st.set_page_config(
    page_title="Simple Calculator",
    page_icon="🧮",
    layout="centered"
)

# ---------- Title ----------
st.title("🧮 Simple Calculator")
st.write("A clean and simple calculator built using **Streamlit**")

st.divider()

# ---------- Calculator Functions ----------
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "❌ Cannot divide by zero"
    return a / b

def avg(a, b):
    return (a + b) / 2

# ---------- User Inputs ----------
st.subheader("Enter Numbers")

col1, col2 = st.columns(2)
with col1:
    num1 = st.number_input("First Number", value=0.0)
with col2:
    num2 = st.number_input("Second Number", value=0.0)

# ---------- Operation Selection ----------
st.subheader("Select Operation")

operation = st.selectbox(
    "Choose an operation",
    ("Addition", "Subtraction", "Multiplication", "Division", "Average")
)

# ---------- Calculate Button ----------
if st.button("Calculate", type="primary"):
    if operation == "Addition":
        result = add(num1, num2)
        symbol = "+"

    elif operation == "Subtraction":
        result = sub(num1, num2)
        symbol = "-"

    elif operation == "Multiplication":
        result = multiply(num1, num2)
        symbol = "×"

    elif operation == "Division":
        result = divide(num1, num2)
        symbol = "÷"

    elif operation == "Average":
        result = avg(num1, num2)
        symbol = "avg"

    st.success(f"**Result:** {num1} {symbol} {num2} = **{result}**")

# ---------- Footer ----------
st.divider()
st.caption("🚀 Built with Python & Streamlit")
