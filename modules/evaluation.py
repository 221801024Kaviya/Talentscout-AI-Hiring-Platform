import sqlite3
from llm.ollama_client import call_llm
from modules.database import insert_evaluation

DB_PATH = "database/talentscout.db"


class EvaluationModule:

    def __init__(self, candidate_id):
        self.candidate_id = candidate_id

    def fetch_answers(self):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""
        SELECT technology, question, answer
        FROM answers
        WHERE candidate_id = ?
        """, (self.candidate_id,))

        rows = cursor.fetchall()
        conn.close()

        return rows

    def generate_evaluation(self):

        answers = self.fetch_answers()

        if not answers:
            return "No answers found for evaluation."

        compiled_text = ""
        for tech, question, answer in answers:
            compiled_text += f"""
Technology: {tech}
Question: {question}
Candidate Answer: {answer}

"""

        prompt = f"""
You are a senior technical hiring evaluator.

Below are all the answers provided by a candidate during a technical interview.

Evaluate overall performance.

Provide:
1. Total Score out of 100
2. Percentage
3. Strengths
4. Weaknesses
5. Final Decision (Hire / Not Hire)

Hiring rule:
If percentage >= 70% → Hire
Else → Not Hire

Interview Data:
{compiled_text}

Respond clearly in structured format.
"""

        evaluation_result = call_llm(prompt)

        return evaluation_result

    def save_evaluation(self, evaluation_text):

        # Extract percentage from LLM response (basic parsing)
        percentage = 0

        for line in evaluation_text.split("\n"):
            if "%" in line:
                try:
                    percentage = float(line.replace("%", "").strip().split()[-1])
                except:
                    percentage = 0

        decision = "Hire" if percentage >= 70 else "Not Hire"

        insert_evaluation(
            self.candidate_id,
            total_score=int(percentage),  # simplified
            percentage=percentage,
            decision=decision,
            report=evaluation_text
        )

        return decision
