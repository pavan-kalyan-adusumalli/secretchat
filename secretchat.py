import streamlit as st

if "user" not in st.session_state:
    st.session_state.user = None

# Fake login button (you'll replace with OAuth flow)
if st.button("Login with Google"):
    # After OAuth success:
    st.session_state.user = {
        "name": "Pavan",
        "email": "example@gmail.com"
    }

if st.session_state.user:
    st.write(f"Welcome {st.session_state.user['name']}")

    # Chat UI
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        st.write(msg)

    user_input = st.chat_input("Type message")

    if user_input:
        st.session_state.messages.append(user_input)
        st.rerun()
else:
    st.write("Please login")