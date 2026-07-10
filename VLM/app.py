import streamlit as st
import requests, base64, os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("OPENROUTER_API_KEY")

st.title("VLM Chatbot")

img = st.file_uploader("Upload Image", ["jpg", "png", "jpeg"])
q = st.text_input("Ask a Question")

if st.button("Ask"):

    content = q

    if img:
        b64 = base64.b64encode(img.read()).decode()
        content = [
            {"type": "text", "text": q},
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/jpeg;base64,{b64}"
                }
            }
        ]

    r = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        json={
            "model": "qwen/qwen2.5-vl-72b-instruct",
            "max_tokens": 150,
            "messages": [{"role": "user", "content": content}]
        }
    )

    data = r.json()

    if "choices" in data:
        st.write(data["choices"][0]["message"]["content"])
    else:
        st.write(data)