class Quiz:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.questions = []  

    def add_question(self, question_type, question, options=None, correct_answer=None):
        if question_type == "Mcq":
            if not options or len(options) < 2:
                raise ValueError("Multiple Choice questions must have at least two options.")
            if correct_answer not in options:
                raise ValueError("The correct answer must be one of the options.")
        elif question_type == "T/F":
            if not options or options != ["True", "False"]:
                raise ValueError("True/False questions must have options: ['True', 'False'].")
            if correct_answer not in ["True", "False"]:
                raise ValueError("Correct answer for True/False must be 'True' or 'False'.")
        elif question_type == "Shortans":
            if not correct_answer:
                raise ValueError("Short Answer questions must have a correct answer.")
            options = []  

        self.questions.append({
            "type": question_type,
            "question": question,
            "options": options,
            "correct_answer": correct_answer
        })

    def display_questions(self):
       
        for i, question in enumerate(self.questions, start=1):
            print(f"Q{i}: {question['question']}")
            if question['type'] == "Mcq" or question['type'] == "T/F":
                for j, option in enumerate(question["options"], start=1):
                    print(f"  {j}. {option}")
            print(f"Type: {question['type']}")
        print()



class MultipleChoiceQuiz(Quiz):
    def add_multiple_choice_question(self, question, options, correct_option_index):
        if correct_option_index < 1 or correct_option_index > len(options):
            raise ValueError("Correct option index is out of range.")
        correct_answer = options[correct_option_index - 1]
        self.add_question("Mcq", question, options, correct_answer)


class TrueFalseQuiz(Quiz):
    def add_true_false_question(self, question, correct_answer):
        if correct_answer not in ["True", "False"]:
            raise ValueError("Correct answer must be 'True' or 'False'.")
        options = ["True", "False"]
        self.add_question("T/F", question, options, correct_answer)


class ShortAnswerQuiz(Quiz):
    def add_short_answer_question(self, question, correct_answer):
        self.add_question("Shortans", question, correct_answer=correct_answer)


