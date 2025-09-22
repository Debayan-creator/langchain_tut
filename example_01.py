import os
from constant import openai_key
from langchain_community.llms import OpenAI
from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain
import streamlit as st

## UI
st.title("Celebrity Search with LangChain")
input_text = st.text_input("Enter your text here:")

## PROMPT TEMPLATE

first_template = PromptTemplate(

    input_variables=["name"],
    template="Tell me about {name}",
)


## OPENAI FRAMEWORK

os.environ["OPENAI_API_KEY"] = openai_key
llm = OpenAI(temperature=0.7)

chain = LLMChain(llm=llm, prompt=first_template, verbose=True)

if input_text:
    st.write(chain.run(input_text))