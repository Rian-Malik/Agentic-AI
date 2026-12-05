import streamlit as st
st.title("Riyan Discount Generator App")
original_price=st.number_input("Origonal Price")
discount_rate=st.number_input("Discount Rate")
if st.button("Calculate Discount"):
    discount = original_price * discount_rate / 100
    final_price = original_price - discount
    st.write("Disscout price",discount)
    st.write("Final Price",final_price)
