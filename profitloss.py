import streamlit as st
st.title("Profit and Loss Generator")
sp=st.number_input("Selling Price")
cp=st.number_input("Cost Price")

if st.button("Profit or loss",type="primary"):
        if cp>sp:
              st.write("loss is ",cp-sp)
              loss=cp-sp
              st.write("loss percentage  is", loss/cp*100)

        elif sp>cp:
              st.write("Profit",sp-cp)
              profit=sp-cp
              st.write("Proft Percentage is",profit/cp*100)
        else:
         st.write("No Profit No Loss")

