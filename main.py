import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from langchain_groq import ChatGroq
from rag import load_vectorstore

# Set Groq API key
os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"

app = FastAPI()

# Setup template folder
templates = Jinja2Templates(directory="templates")

# Initialize Groq model
model = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.environ["GROQ_API_KEY"]
)

# Load RAG vector database
vectorstore = load_vectorstore()
retriever = vectorstore.as_retriever()

SYSTEM_PROMPT = """
You are a helpful AI assistant for students.
Answer clearly and simply.
Use the provided knowledge when relevant.
"""

# Request format
class ChatRequest(BaseModel):
    message: str


# Homepage (loads chat UI)
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# Chat API
@app.post("/chat")
def chat(req: ChatRequest):

    try:
        docs = retriever.invoke(req.message)

        context = "\n".join([doc.page_content for doc in docs])

        prompt = f"""
{SYSTEM_PROMPT}

Context:
{context}

User Question:
{req.message}
"""

        response = model.invoke(prompt)

        return {"reply": response.content}

    except Exception as e:
        return {"error": str(e)}