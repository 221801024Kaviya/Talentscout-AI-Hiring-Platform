from modules.database import insert_candidate


class ScreeningModule:

    def __init__(self):
        self.step = "greeting"
        self.candidate_data = {}
        self.candidate_id = None

    def handle(self, user_input):

        # Step 1: Greeting
        if self.step == "greeting":
            self.step = "ready_check"
            return (
                "Hello 👋 Welcome to TalentScout Hiring Assistant.\n\n"
                "Are you ready to begin the screening process? (Yes/No)"
            )

        # Step 2: Ready Confirmation
        elif self.step == "ready_check":
            if user_input.lower() in ["yes", "y"]:
                self.step = "ask_name"
                return "Great! Let's begin.\n\nWhat is your full name?"
            else:
                return "Please type 'Yes' when you are ready to start the screening process."

        # Step 3: Collect Name
        elif self.step == "ask_name":
            self.candidate_data["name"] = user_input
            self.step = "ask_email"
            return "Please provide your email address."

        # Step 4: Email
        elif self.step == "ask_email":
            self.candidate_data["email"] = user_input
            self.step = "ask_phone"
            return "Please provide your phone number."

        # Step 5: Phone
        elif self.step == "ask_phone":
            self.candidate_data["phone"] = user_input
            self.step = "ask_experience"
            return "How many years of experience do you have?"

        # Step 6: Experience
        elif self.step == "ask_experience":
            self.candidate_data["experience"] = user_input
            self.step = "ask_position"
            return "What position are you applying for?"

        # Step 7: Position
        elif self.step == "ask_position":
            self.candidate_data["position"] = user_input
            self.step = "ask_location"
            return "What is your current location?"

        # Step 8: Location
        elif self.step == "ask_location":
            self.candidate_data["location"] = user_input
            self.step = "ask_techstack"
            return "Please list your tech stack (comma separated)."

        # Step 9: Tech Stack
        elif self.step == "ask_techstack":
            self.candidate_data["tech_stack"] = user_input

            # Save to database
            self.candidate_id = insert_candidate(self.candidate_data)

            self.step = "completed"

            # return "Screening completed successfully."
        elif self.step == "completed":
            return "Screening completed. Moving to technical interview."

        else:
            return "Unexpected input. Please try again."
