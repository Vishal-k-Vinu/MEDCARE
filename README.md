MEDCARE – Mental Health Conversational AI Agent

A powerful AI-driven conversational therapist built using FastAPI, LangGraph, Groq LLaMA 3.3 models, and custom tools to provide supportive, empathetic mental-health guidance.

-> Features

Conversational AI Therapist
Uses Groq’s ultra-fast LLaMA 3.3 models
Provides empathetic, supportive mental-health responses

-> Tool-Augmented Reasoning (LangGraph ReAct Agent)

The agent has access to custom tools:
ask_specialist → MedGemma powered therapeutic advice
find_nearby_therapists_by_location → Suggests nearby therapists

-> FastAPI Backend

Clean API endpoint for chatbot interaction
Supports streaming + tool calling
Easy to integrate with frontend (React / Streamlit)

-> Modular Code Structure

main.py → API Server
ai_agent.py → LangGraph agent + tools
config.py → Environment variables
tools.py → External LLM queries (MedGemma)

-> Project Structure

MEDCARE/
│
├── backend/
│   ├── main.py
│   ├── ai_agent.py
│   ├── tools.py
│   ├── config.py
│   
│
└── README.md