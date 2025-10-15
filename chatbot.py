from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# load env variables
load_dotenv()

# streamlit setup
st.set_page_config(
    page_title="Chatbot with Groq",
    page_icon="🤖",
    layout="centered",
)
st.title("🔥 GenAI Chatbot with Groq")

# intiate chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# show chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# initiate Groq chat model
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0,
)

# input text box
user_input = st.chat_input("Ask Chatbot ...!")

if user_input:
    st.chat_message("user").markdown(user_input)
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    response=llm.invoke(
        input=[{"role": "system", "content": "You're a helpful AI assistant."},*st.session_state.chat_history],
    )

    assisstant_reponse=response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assisstant_reponse})
    st.chat_message("assistant").markdown(assisstant_reponse)

    

