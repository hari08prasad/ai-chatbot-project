This project is a simple AI chatbot web application built using FastAPI, Groq LLM, and Retrieval Augmented Generation (RAG).
The chatbot answers questions using both a large language model and information retrieved from documents.

Features
FastAPI backend server
Groq Llama 3 language model
Retrieval Augmented Generation (RAG)
FAISS vector database for document search
Document-based question answering
Simple web chat interface
HTML and CSS user interface

Running the Application
Start the FastAPI server
uvicorn main:app --reload
Open your browser and go to
http://127.0.0.1:8000

How the Chatbot Works
The user sends a message through the chat interface.
The FastAPI backend receives the message.
Relevant document chunks are retrieved using FAISS.
The retrieved context and user question are sent to the Groq language model.
The chatbot generates a response and sends it back to the user.
