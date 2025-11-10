import streamlit as st
from openai import OpenAI

# --- Groq API Setup ---
client = OpenAI(
    api_key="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",  # 🔹 Replace with your actual Groq API key
    base_url="https://api.groq.com/openai/v1"
)

# --- Streamlit Page Setup ---
st.set_page_config(page_title="GEN AI Chatbot", page_icon="💬", layout="centered")
st.title("🤖 GEN AI Chatbot (Groq API)")

# --- Initialize Chat History ---
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# --- Display Chat History ---
for msg in st.session_state["messages"]:
    role = "🧠 Assistant" if msg["role"] == "assistant" else "👩‍💻 You"
    st.markdown(f"**{role}:** {msg['content']}")

# --- User Input ---
user_input = st.chat_input("Type your message here...")

if user_input:
    # Save user message
    st.session_state["messages"].append({"role": "user", "content": user_input})
    st.markdown(f"**👩‍💻 You:** {user_input}")

    # Generate Response
    with st.spinner("Thinking..."):
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=st.session_state["messages"]
        )

    bot_reply = response.choices[0].message.content
    st.session_state["messages"].append({"role": "assistant", "content": bot_reply})
    st.markdown(f"**🧠 Assistant:** {bot_reply}")
