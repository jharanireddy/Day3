import streamlit as st
from groq import Groq

c = Groq(api_key="YOUR_NEW_GROQ_API_KEY")

st.title("Invoice Extraction")

t = st.text_area("Paste your invoice")

if st.button("Extract Invoice"):
    r = c.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": "Extract invoice details and return only valid JSON:\n" + t
            }
        ]
    )

    st.write(r.choices[0].message.content)