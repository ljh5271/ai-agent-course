import streamlit as st

st.title("고객문의 챗봇 (테스트)")
if prompt := st.chat_input("메시지를 입력하세요"):
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        st.write(f"에코: {prompt}")
