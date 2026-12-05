import streamlit as st

# Initialize initial state
if "expression" not in st.session_state:
    st.session_state.expression = ""

# One border around the entire calculator
with st.container(border=True):

    st.title("Riyan's Simple Calculator")

    # Result display
    st.text_input(
        "",
        value=st.session_state.expression,
        disabled=True,
    )

    # Button style
    st.markdown("""
    <style>
   .stTextInput {
   width:92%;
   height:50px;
   
   }
   .stTextInput input { 
        background-color: white !important;
        color:black !important;
        -webkit-text-fill-color: black !important;
        text-align:center;
        font-size=20px !important;

    }
    .stButton > button {
        background-color: white;
        color: black;
        height: 65px;
        width: 600% !important;
        padding: 0px !important;
        font-size: 10px !important;
        border-radius: 10px;
    }
    
    </style>
    """, unsafe_allow_html=True)

    # All calculator buttons
    for row_index, row in enumerate([
        ["1", "2", "3", "C"],
        ["4", "5", "6", "*"],
        ["7", "8", "9", "%"],
        ["0", "+", "-", "="],
    ]):
        cols = st.columns(4)

        for i, button in enumerate(row):
            if cols[i].button(
                button,
                key=f"btn_{row_index}_{i}",
                type="primary"
            ):

                if button == "=":
                    try:
                        st.session_state.expression = str(
                            eval(st.session_state.expression)
                        )
                    except:
                        st.session_state.expression = "Error"

                elif button == "C":
                    st.session_state.expression = ""

                else:
                    st.session_state.expression += button

                st.rerun()
