import tkinter as tk
from tkinter import messagebox,simpledialog
from quiz_manager import QuizManager
from file_handling import UserManager
from results import ResultsManager
from quiz import Quiz


quiz_manager = QuizManager()
user_manager = UserManager()
results_manager = ResultsManager()


def main():
    root = tk.Tk()
    root.title("Quiz Management System")
    root.geometry("900x700")
    root.configure(bg="black")

    current_user = None 

    def clear_screen():
        for widget in root.winfo_children():
            widget.destroy()

    def show_login():

        clear_screen()
        tk.Label(root,text="Quiz Management System",bg="black",fg="white",font=("Arial Bold", 35)).grid(row=0, column=1, pady=20)
        tk.Label(root, text="Login/Register", bg="black", fg="white", font=("Arial Bold", 35)).grid(row=1, column=1, pady=20)
    

        username_label = tk.Label(root, text="Username:", bg="black", fg="white", font=("Arial", 22))
        username_label.grid(row=2, column=0, padx=20, pady=10)
        username_entry = tk.Entry(root, font=("Arial", 22))
        username_entry.grid(row=2, column=1,pady=20)
        
        password_label = tk.Label(root, text="Password:", bg="black", fg="white", font=("Arial", 22))
        password_label.grid(row=3, column=0, padx=20, pady=10)
        password_entry = tk.Entry(root, font=("Arial", 22), show="*")
        password_entry.grid(row=3, column=1)

        def login():
            nonlocal current_user
            username = username_entry.get()
            password = password_entry.get()
            if user_manager.check_user(username, password):
                messagebox.showinfo("Login Successful", f"Welcome {username}")
                current_user = username
                show_dashboard()
            else:
                messagebox.showerror("Login Failed", "Invalid username or password")

        def signup():
            username = username_entry.get()
            password = password_entry.get()
            if user_manager.add_user(username, password):
                messagebox.showinfo("Signup Successful", "Account created successfully")
            else:
                messagebox.showerror("Signup Failed", "Username already exists")

        tk.Button(root, text="Login", bg="turquoise", fg="black", font=("Arial", 18), command=login).grid(row=5, column=0, pady=20)
        tk.Button(root, text="Sign Up", bg="turquoise", fg="black", font=("Arial", 18), command=signup).grid(row=5, column=1, pady=20)

    def show_dashboard():
        clear_screen()
        tk.Label(root, text=f"Welcome {current_user}", bg="black", fg="white", font=("Arial", 28)).grid(row=0, column=2, pady=20)

        tk.Button(root, text="Create Quiz", bg="turquoise", fg="black", font=("Arial", 20), command=show_create_quiz).grid(row=1, column=2, pady=20)
        tk.Button(root, text="Take Quiz", bg="turquoise", fg="black", font=("Arial", 20), command=show_take_quiz).grid(row=2, column=2, pady=20)
        tk.Button(root, text="See Results", bg="turquoise", fg="black", font=("Arial", 20), command=show_results).grid(row=3, column=2, pady=20)
        tk.Button(root, text="Logout", bg="red", fg="white", font=("Arial", 18), command=show_login).grid(row=4, column=2, pady=20)

    def show_create_quiz():
        clear_screen()
        tk.Label(root, text="Create Quiz", bg="black", fg="white", font=("Arial", 28)).grid(row=0, column=1, pady=20)

        quiz_title = simpledialog.askstring("Quiz Title", "Enter the quiz title:")
        quiz_desc = simpledialog.askstring("Quiz Description", "Enter the quiz description:")
        if not quiz_title or not quiz_desc:
            messagebox.showerror("Error", "Quiz title and description cannot be empty!")
            return

        quiz = Quiz(quiz_title, quiz_desc)
        questions_frame = tk.Frame(root, bg="black")
        questions_frame.grid(row=1, column=1, pady=20)

        def add_question():
            question_type = simpledialog.askstring("Question Type", "Enter type (Mcq/T/F/Shortans):")
            question_text = simpledialog.askstring("Question Text", "Enter the question:")
            if question_type == "Mcq":
                options = [simpledialog.askstring("Option", f"Enter option {i+1}:") for i in range(4)]
                correct_option = simpledialog.askstring("Correct Option", "Enter the correct option:")
                quiz.add_question(question_type, question_text, options, correct_option)
            elif question_type == "T/F":
                correct_option = simpledialog.askstring("Correct Answer", "Enter True or False:")
                quiz.add_question(question_type, question_text, ["True", "False"], correct_option)
            elif question_type == "Shortans":
                correct_option = simpledialog.askstring("Correct Answer", "Enter the correct answer:")
                quiz.add_question(question_type, question_text, correct_answer=correct_option)
            else:
                messagebox.showerror("Error", "Invalid question type!")

            tk.Label(questions_frame, text=f"Question: {question_text}", bg="black", fg="white", font=("Arial", 14)).grid()

        def save_quiz():
            quiz_manager.save_quiz(quiz)
            messagebox.showinfo("Success", "Quiz saved successfully!")
            show_dashboard()
        def go_back_to_dashboard():
            show_dashboard()

        tk.Button(root, text="Add Question", bg="turquoise", fg="black", font=("Arial", 18), command=add_question).grid(row=2, column=1, pady=20)
        tk.Button(root, text="Save Quiz", bg="turquoise", fg="black", font=("Arial", 18), command=save_quiz).grid(row=3, column=1, pady=20)
        tk.Button(root, text="Back", bg="turquoise", fg="black", font=("Arial", 18), command=go_back_to_dashboard).grid(row=4, column=1, pady=20)

    def show_take_quiz():
        clear_screen()
        tk.Label(root, text="Take Quiz", bg="black", fg="white", font=("Arial", 28)).grid(row=0, column=1, pady=20)

        quizzes =quiz_manager.load_quizzes()
        if not quizzes:
            messagebox.showinfo("No Quizzes", "No quizzes are available.")
            show_dashboard()
            return

        def start_quiz(quiz):
            score = 0
            for question in quiz.questions:
                answer = simpledialog.askstring("Answer", f"{question['question']}\nOptions: {', '.join(question['options'])}")
                if answer == question['correct_answer']:
                    score += 1
            results_manager.save_result(current_user, quiz.title, score)
            messagebox.showinfo("Quiz Completed", f"You scored {score}/{len(quiz.questions)}")
            show_dashboard()

        for i, quiz in enumerate(quizzes, start=1):
            tk.Button(root, text=f"{quiz.title} - {quiz.description}", bg="turquoise", fg="black", font=("Arial", 14),
                      command=lambda q=quiz: start_quiz(q)).grid(row=i, column=1, pady=10)

        tk.Button(root, text="Back", bg="turquoise", fg="black", font=("Arial", 18), command=show_dashboard).grid(row=len(quizzes) + 1, column=1, pady=20)

    def show_results():
        clear_screen()
        tk.Label(root, text="Results", bg="black", fg="white", font=("Arial", 28)).grid(row=0, column=1, pady=20)

        results = results_manager.get_user_results(current_user)
        if not results:
            messagebox.showinfo("No Results", "No results are available.")
            show_dashboard()
            return

        def view_result(result):
            questions = quiz_manager.load_quizzes_by_title(result['quiz_title']).questions
            result_text = "\n".join(
                f"Q: {q['question']}\nYour Answer: {q.get('your_answer', 'N/A')}\nCorrect Answer: {q['correct_answer']}\n"
                for q in questions
            )
            messagebox.showinfo(f"Results for {result['quiz_title']}", result_text)

        for i, result in enumerate(results, start=1):
            tk.Button(root, text=f"{result['quiz_title']}: {result['score']}", bg="turquoise", fg="black", font=("Arial", 16),
                      command=lambda r=result: view_result(r)).grid(row=i, column=1, pady=10)

        tk.Button(root, text="Back", bg="turquoise", fg="black", font=("Arial", 18), command=show_dashboard).grid(row=len(results) + 1, column=1, pady=20)

    show_login()
    root.mainloop()


if __name__ == "__main__":
    main()


