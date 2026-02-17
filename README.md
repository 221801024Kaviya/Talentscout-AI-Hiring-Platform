# TalentScout
TalentScout - AI Hiring Assistant
TalentScout is an intelligent AI-powered hiring assistant chatbot built using Python, Streamlit, SQLite, and a locally hosted LLM via Ollama.It simulates a real-world technical recruitment screening process by dynamically generating adaptive interview questions based on the candidate's experience and tech stack.
### Features
## 1. Candidate Interview Module
Greeting & readiness confirmation
Structured data collection (Name, Email, Phone, Experience, Position, Location)
Tech stack input (comma-separated)
Adaptive technical interview (difficulty based on experience)
One-by-one dynamic question generation using LLM
Automated interview flow
## 2. Adaptive Question Difficulty
0 Years → Basic questions
1–4 Years → Moderate questions
4+ Years → Hard questions
## 3. Evaluation Module
Holistic LLM-based interview evaluation
Score out of 100
Percentage calculation
Strengths & weaknesses report
Automated hiring decision (>= 70% → Hire)
## 4.Recruiter Dashboard
Secure recruiter login
View candidate details
View interview evaluation
Hiring decision visibility
Candidate performance tracking
## 5.Database
SQLite-based storage
Candidate details
Interview responses
Evaluation reports

### Techstack
Streamlit - Frontend
Python - Backend
SQLite - DataBase
Ollama - Local LLM → phi3

