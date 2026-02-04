import streamlit as st

st.title("Basic calculator")

num1= st.number_input("Enter first number: ")
num2 = st.number_input("Enter second number: ")

operation = st.selectbox("Select operation: ",["Add" , "Substract", "Multiply", "Divide"])

if st.button("calculate"):
    if operation == "Add":
        st.write(num1 + num2)
    elif operation == "Substract":
        st.write(num1 - num2)
    elif operation == "Multiply":
        st.write(num1 * num2)
    elif operation == "Divide":
        if num2 == 0:
            st.error("Division by zero is not allowed")
        else:
            st.write(num1/num2)
        
        
    
