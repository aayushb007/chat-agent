from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import os

# --- 1. ENVIRONMENT SETUP ---
# Load environment variables from .env file
load_dotenv()

# The Google SDK and LangChain integration primarily look for GOOGLE_API_KEY.
# We check if the user set GEMINI_API_KEY and map it to GOOGLE_API_KEY.
gemini_key = os.getenv("GEMINI_API_KEY")

if gemini_key:
    # **THIS IS THE FIX** - setting the expected variable name
    os.environ["GOOGLE_API_KEY"] = gemini_key
else:
    st.error("Error: GEMINI_API_KEY not found in environment or .env file.")

# Set LangChain tracing variables (optional but good for tracking)
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ['LANGCHAIN_TRACING_V2'] = 'true'

# --- 2. LLM and Chain Setup ---
try:
    # Initialize the Gemini chat model (it now finds the key in GOOGLE_API_KEY)
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)

    # Define the prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that provides concise answers."),
        ("user", "{question}")
    ])

    output_parser = StrOutputParser()

    # Create the chain using LangChain Expression Language (LCEL)
    chain = prompt | llm | output_parser

except Exception as e:
    # This block handles any errors during LLM initialization
    st.error(f"Failed to initialize LLM: {e}")
    llm = None

# --- 3. Streamlit Application ---

st.title("Gemini Chatbot with LangChain and Streamlit")

if llm:
    # Input field
    input_text = st.text_input("Ask a question:")

    if input_text:
        # Show a loading spinner while generating the response
        with st.spinner("Thinking..."):
            try:
                # Invoke the chain
                response = chain.invoke({"question": input_text})
                st.markdown(f"**Response:** {response}")
            except Exception as e:
                st.error(f"An error occurred during chain execution: {e}")


# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate
# from dotenv import load_dotenv
# from langchain_core.output_parsers import StrOutputParser
# import streamlit as st
# import os

# load_dotenv()


# #env calls
# os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")
# os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
# os.environ['LANGCHAIN_TRACING_V2'] = 'true'

# # Initialize the Gemini chat model
# #creating chatbot

# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a helpful assistant that provides concise answers."),
#     ("user", "{question}")
# ])

# #streamlit app
# st.title("Gemini Chatbot with LangChain and Streamlit")
# input_text = st.text_input("Ask a question:")

# llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)

# output_parser = StrOutputParser()

# chain= prompt | llm | output_parser

# if input_text:
#     response = chain.run(question=input_text)
#     st.write("Response:", response)


