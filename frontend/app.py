import streamlit as st
from runner import run_all_digits_odd

st.title("Headless Engine UI")
st.caption("Fortran engine wrapped with a Python frontend")

num = st.number_input(
    "Enter an integer",
    step=1,
    format="%d"
)

if st.button("Check digits"):
    output = run_all_digits_odd(int(num))
    st.subheader("Result")
    st.code(output)
