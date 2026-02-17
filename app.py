import streamlit as st
from modules.database import init_db
from modules.screening import ScreeningModule
from modules.interview import InterviewModule
from modules.evaluation import EvaluationModule
import sqlite3
import pandas as pd

import os
from dotenv import load_dotenv

load_dotenv()

RECRUITER_USERNAME = os.getenv("RECRUITER_USERNAME")
RECRUITER_PASSWORD = os.getenv("RECRUITER_PASSWORD")


# Initialize database
init_db()

st.set_page_config(page_title="TalentScout Hiring Assistant", page_icon="🤖")
st.title("🤖 TalentScout Hiring Assistant")

menu = st.sidebar.selectbox(
    "Select View",
    ["Candidate Interview", "Recruiter Dashboard"]
)

if menu == "Candidate Interview":
    # Session state initialization
    if "stage" not in st.session_state:
        st.session_state.stage = "screening"

    if "screening" not in st.session_state:
        st.session_state.screening = ScreeningModule()

    if "interview" not in st.session_state:
        st.session_state.interview = None

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "candidate_id" not in st.session_state:
        st.session_state.candidate_id = None
    
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False


    # Auto start greeting
    if not st.session_state.messages:
        greeting = st.session_state.screening.handle("")
        st.session_state.messages.append({"role": "assistant", "content": greeting})


    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


    # Chat input
    user_input = st.chat_input("Type your response here...")

    if user_input:

        # Show user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        # STAGE 1: Screening
        if st.session_state.stage == "screening":

            response = st.session_state.screening.handle(user_input)

            # If screening completed → move to interview
            if st.session_state.screening.step == "completed":
        
                st.session_state.candidate_id = st.session_state.screening.candidate_id

                tech_stack = st.session_state.screening.candidate_data["tech_stack"]

                experience = st.session_state.screening.candidate_data["experience"]

                st.session_state.interview = InterviewModule(
                    st.session_state.candidate_id,
                    tech_stack,
                    experience
                )


                st.session_state.stage = "interview"
                transition_message = (
                    "Thank you for providing your details.\n\n"
                    "We will now begin the technical interview."
                )


                st.session_state.messages.append({
                    "role": "assistant",
                    "content": transition_message
                })
                
                with st.chat_message("assistant"):
                    st.markdown(transition_message)
                    
                    
                # 🔥 Immediately generate first question
                first_question = st.session_state.interview.handle()
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": first_question
                })
                with st.chat_message("assistant"):
                    st.markdown(first_question)



            st.session_state.messages.append({"role": "assistant", "content": response})
            with st.chat_message("assistant"):
                st.markdown(response)

        # STAGE 2: Interview
        elif st.session_state.stage == "interview":

            with st.spinner("Generating next question..."):
                response = st.session_state.interview.handle(user_input)

            st.session_state.messages.append({"role": "assistant", "content": response})
            with st.chat_message("assistant"):
                st.markdown(response)

            # If interview completed → move to evaluation
            if st.session_state.interview.completed:

                st.session_state.stage = "evaluation"

                eval_module = EvaluationModule(st.session_state.candidate_id)

                with st.spinner("Evaluating performance..."):
                    evaluation_text = eval_module.generate_evaluation()
                    decision = eval_module.save_evaluation(evaluation_text)

                # DO NOT show evaluation_text to candidate
                # Only final thank you already shown

        # STAGE 3: Evaluation completed
        elif st.session_state.stage == "evaluation":
            pass



elif menu == "Recruiter Dashboard":
    
    if not st.session_state.logged_in:

        st.header("🔐 Recruiter Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username == RECRUITER_USERNAME and password == RECRUITER_PASSWORD:
                st.session_state.logged_in = True
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid credentials")

    else:
        st.header("📊 Recruiter Dashboard")

        if st.button("Logout"):
            st.session_state.logged_in = False
            st.rerun()

        conn = sqlite3.connect("database/talentscout.db")

        candidates = pd.read_sql_query("SELECT * FROM candidates", conn)
        evaluations = pd.read_sql_query("SELECT * FROM evaluations", conn)

        st.subheader("Candidates")
        st.dataframe(candidates)

        st.subheader("Evaluations")
        st.dataframe(evaluations)

        conn.close()

