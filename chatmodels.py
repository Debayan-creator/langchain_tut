## COnversational q&a chatbot

import streamlit as st

from langchain.schema import HumanMessage, SystemMessage, AIMessage
from langchain.chat_models import ChatOpenAI

st.set_page_config(page_title= "Chatbot")
st.header("hey, lets start")

import os
from dotenv import load_dotenv

os.environ["OPENAI_API_KEY"] = ''
chat = ChatOpenAI(temperature = 0.5)

if 'flowmessages' not in st.session_state:
    st.session_state['flowmessages'] = [
        SystemMessage(content="You are a comedian AI assistant")
    ]

def get_openai_response(question):
    st.session_state['flowmessages'].append(HumanMessage(content=question))
    answer= chat(st.session_state['flowmessages'])
    st.session_state['flowmessages'].append(HumanMessage(content=answer.content))

    #response= llm(question)
    return answer.content

input = st.text_input("Input: ",key="input")
response = get_openai_response(input)

submit = st.button("Ask the question")

if submit:
    st.subheader("The response is")
    st.write(response)