import streamlit as st
from huggingface_hub import InferenceClient

# Page Configuration
st.set_page_config(page_title="My AI Assistant", page_icon="🤖")
st.title("🤖 My AI Assistant")
st.caption("Welcome! Ask me anything, and I'll reply in the same language you use.")

# حطي الـ Token الجديد هنا
HF_TOKEN = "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"

# بدلي السطر بتاع client بالسطر ده:
client = InferenceClient(
    model="Qwen/Qwen2.5-72B-Instruct",
    token=HF_TOKEN
)


# System Prompt
SYSTEM_INSTRUCTION = (
    "You are a helpful and friendly AI assistant. "
    "Always reply in the exact same language the user uses to message you."
)

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Type your message here..."):
    # Display User Message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Prepare messages format for Llama
    formatted_messages = [{"role": "system", "content": SYSTEM_INSTRUCTION}]
    for msg in st.session_state.messages:
        formatted_messages.append({"role": "user" if msg["role"] == "user" else "assistant", "content": msg["content"]})

    # Get Response from Hugging Face
    try:
        response = client.chat_completion(
            messages=formatted_messages,
            max_tokens=500
        )
        bot_reply = response.choices[0].message.content
    except Exception as e:
        bot_reply = f"Error: {e}"

    # Display AI Response
    with st.chat_message("assistant"):
        st.markdown(bot_reply)
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
