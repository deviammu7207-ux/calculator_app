import streamlit as st

# Page Configuration
st.set_page_config(page_title="Devika's Calculator", page_icon="🧮")

# Title
st.title("🧮 Devika's Calculator")
st.write("### Welcome to Devika's Calculator! 💖")

# User Input
num1 = st.number_input("Enter First Number", value=0.0)
num2 = st.number_input("Enter Second Number", value=0.0)

# Operation Selection
operation = st.selectbox(
    "Choose an Operation",
    ["Addition", "Subtraction", "Multiplication", "Division"]
)

# Calculate Button
if st.button("Calculate"):

    if operation == "Addition":
        result = num1 + num2

    elif operation == "Subtraction":
        result = num1 - num2

    elif operation == "Multiplication":
        result = num1 * num2

    elif operation == "Division":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "❌ Error! Division by zero is not allowed."

    st.success(f"✅ Result: {result}")

# Footer
st.markdown("---")
st.markdown(
    "<center><h4>Created by ❤️ Devika</h4></center>",
    unsafe_allow_html=True
)