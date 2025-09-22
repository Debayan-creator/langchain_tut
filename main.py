import os
from constant import openai_key
from langchain.llms import OpenAI
import streamlit as st

st.title("LangChain with OpenAI")
input_text = st.text_input("Enter your text here:")

## OPENAI FRAMEWORK

os.environ["OPENAI_API_KEY"] = openai_key
llm = OpenAI(temperature=0.7)

if input_text:
    st.write(llm(input_text))