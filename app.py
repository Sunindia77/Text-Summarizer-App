import streamlit as st
from llm import get_summary
from prompts import zero_shot_prompt, few_shot_prompt

st.set_page_config(page_title="Text Summarizer", layout="wide")

st.title("📝 Text Summarizer App")

# Input
text = st.text_area("Enter your text:", height=250)

# Mode selection
mode = st.radio("Prompt Type:", ["Zero-Shot", "Few-Shot"])

# Button
if st.button("Summarize"):

    if not text:
        st.warning("Please enter some text!")
    else:
        with st.spinner("Generating..."):

            if mode == "Zero-Shot":
                messages = zero_shot_prompt(text)
            else:
                messages = few_shot_prompt(text)

            result = get_summary(messages)

        st.subheader("📄 Output")
        st.write(result)