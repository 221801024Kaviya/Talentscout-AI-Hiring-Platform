from llm.ollama_client import call_llm
from modules.database import insert_answer


class InterviewModule:

    def __init__(self, candidate_id, tech_stack,experience):
        self.candidate_id = candidate_id
        self.tech_list = [tech.strip() for tech in tech_stack.split(",")]
        self.current_tech_index = 0
        self.question_count = 0
        self.max_questions_per_tech = 3  # 5 per tech (adjust if needed)
        self.current_question = None
        self.completed = False
        self.experience=float(experience)

    def generate_question(self, technology):
        if self.experience == 0:
            difficulty = "basic"
        elif 1 <= self.experience <= 4:
            difficulty = "moderate"
        else:
            difficulty = "hard"

        prompt = f"""
    You are a senior technical interviewer.

    Generate ONE {difficulty} level interview question for {technology}.

    Rules:
    - Question must match {difficulty} difficulty.
    - Be clear and professional.
    - Do NOT include the answer.
    - Avoid repeating common textbook questions.
    - Focus on real-world understanding.
    """

        return call_llm(prompt)


    def handle(self, user_input=None):

        # If interview completed
        if self.completed:
            return "Interview already completed."

        current_tech = self.tech_list[self.current_tech_index]

        # If this is the first question
        if self.current_question is None:
            self.current_question = self.generate_question(current_tech)
            return f"Technology: {current_tech}\n\nQuestion 1:\n{self.current_question}"

        # Store previous answer
        insert_answer(
            self.candidate_id,
            current_tech,
            self.current_question,
            user_input
        )

        self.question_count += 1

        # Check if more questions for same tech
        if self.question_count < self.max_questions_per_tech:
            self.current_question = self.generate_question(current_tech)
            return f"Question {self.question_count + 1}:\n{self.current_question}"

        # Move to next technology
        else:
            self.current_tech_index += 1
            self.question_count = 0

            # If more technologies left
            if self.current_tech_index < len(self.tech_list):
                current_tech = self.tech_list[self.current_tech_index]
                self.current_question = self.generate_question(current_tech)
                return f"\nNow moving to {current_tech}.\n\nQuestion 1:\n{self.current_question}"

            # If all technologies completed
            else:
                self.completed = True
                return (
                    "Thank you for answering the technical questions.\n\n"
                    "Our recruitment team will review your responses and contact you soon."
                )
