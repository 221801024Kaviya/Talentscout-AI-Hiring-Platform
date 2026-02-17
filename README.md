# TalentScout
TalentScout - AI Hiring Assistant
TalentScout is an intelligent AI-powered hiring assistant chatbot built using Python, Streamlit, SQLite, and a locally hosted LLM via Ollama.It simulates a real-world technical recruitment screening process by dynamically generating adaptive interview questions based on the candidate's experience and tech stack.
### Features
## 1. Candidate Interview Module
1.Greeting & readiness confirmation
2.Structured data collection (Name, Email, Phone, Experience, Position, Location)
3.Tech stack input (comma-separated)
4.Adaptive technical interview (difficulty based on experience)
5.One-by-one dynamic question generation using LLM
6.Automated interview flow
## 2. Adaptive Question Difficulty
0 Years → Basic questions
1–4 Years → Moderate questions
4+ Years → Hard questions
## 3. Evaluation Module
1.Holistic LLM-based interview evaluation
2.Score out of 100
3.Percentage calculation
4.Automated hiring decision (>= 70% → Hire)
## 4.Recruiter Dashboard
1.Secure recruiter login
2.View candidate details
3.View interview evaluation
4.Hiring decision visibility
## 5.Database
SQLite-based storage,
Candidate details,
Interview responses,
Evaluation reports.

### Techstack
Streamlit - Frontend,
Python - Backend,
SQLite - DataBase,
Ollama - Local LLM → phi3

