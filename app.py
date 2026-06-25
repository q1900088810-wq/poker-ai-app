import streamlit as st

st.title("🧠 德州扑克AI教练")

winrate = st.slider("胜率", 0.0, 1.0, 0.5)
pot = st.number_input("底池", 10, 1000, 100)
risk = st.slider("风险", 0.0, 1.0, 0.3)

if st.button("分析"):
    st.success("CALL")
