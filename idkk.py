import streamlit as st
from groq import Groq

key = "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"

client = Groq(api_key=key)

st.title("AI Paragraph Generator")

user_input = st.text_input("Enter topic name:")

if st.button("Generate Paragraph"):
    if user_input:
        with st.spinner("Generating..."):
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": "Act as a professional writer who writes paragraphs on given topics."
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            )

            answer = response.choices[0].message.content

        st.subheader("Generated Paragraph")
        st.write(answer)
    else:
        st.warning("Please enter a topic name.")