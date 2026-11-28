
import streamlit as st
st.header("hi chatbot")
##Code for basic components on streamlit

import streamlit as st

st.header("chatbot")

prompt= st.chat_input("enter your prompt")

if prompt:
    st.write(prompt)


with st.sidebar:
    st.header("this is header")
    st.write("this is write")
    st.button("this is button ")
    
st.markdown(
    "<p style='color:green;'>Application is running!</p>",
    unsafe_allow_html=True
)


import streamlit as st
from groq import Groq

# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
    color: white;
}
[data-testid="stChatMessage"] {
    border-radius: 12px;
    padding: 10px;
}
h1 {
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 AI Chatbot")
st.caption("Powered by Streamlit and Groq")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("⚙️ Settings")

    api_key = st.text_input(
        "Enter your Groq API Key",
        type="password",
        placeholder="gsk_...",
        help="Get your API key from console.groq.com"
    )

    st.caption("🔒 Your key is used for API requests.")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.markdown("**About**")
    st.write("Ask questions, learn concepts, or generate ideas.")
    st.caption("Model: Llama 3.3 70B Versatile")

# ---------------- CHAT HISTORY ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- CHAT INPUT ----------------
prompt = st.chat_input("Type your message here...")

if prompt:
    if not api_key.strip():
        st.warning(
            "Please enter your Groq API key in the sidebar first."
        )
    else:
        # Display and save the user's message
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate the AI response
        with st.chat_message("assistant"):
            try:
                with st.spinner("AI is thinking..."):
                    client = Groq(api_key=api_key)

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "You are a helpful, friendly AI assistant. "
                                    "Give accurate, clear, and useful answers. "
                                    "Explain technical topics in simple language."
                                )
                            },
                            *st.session_state.messages
                        ],
                        temperature=0.7,
                        max_tokens=2048
                    )

                    answer = response.choices[0].message.content

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
                st.info(
                    "Check your API key, internet connection, "
                    "model availability, and Groq API quota."
                )
