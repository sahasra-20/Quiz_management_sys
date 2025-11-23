import csv
from quiz import Quiz


class QuizManager:
    def __init__(self):
        self.file_path = "quizzes.csv"

    def save_quiz(self, quiz):
        with open(self.file_path, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([quiz.title, quiz.description])  
            for question in quiz.questions:  
                writer.writerow([question['question'], question.get('question_type', ''), 
                                 ','.join(question.get('options', [])), question.get('correct_answer', '')])
    
    def load_quizzes(self):
        quizzes = []
        try:
            with open(self.file_path, mode='r', newline='') as file:
                reader = csv.reader(file)
                current_quiz = None
                for row in reader:
                    if len(row) == 2:  
                        if current_quiz:
                            quizzes.append(current_quiz)  
                        current_quiz = Quiz(row[0], row[1]) 
                    elif len(row) == 4:  
                        question = {
                            'question': row[0],
                            'question_type': row[1],
                            'options': row[2].split(',') if row[2] else [], 
                            'correct_answer': row[3]
                        }
            
                        current_quiz.add_question(question['question_type'], question['question'], question['options'], question['correct_answer'])
                if current_quiz:  
                    quizzes.append(current_quiz)
        except FileNotFoundError:
            pass  
        return quizzes


