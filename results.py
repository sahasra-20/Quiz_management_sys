import csv

class ResultsManager:
    def __init__(self):
        self.results_file = "results.csv"

    def save_result(self, username, quiz_title, score):
        with open(self.results_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([username, quiz_title, score])

    def get_user_results(self, username):
        results = []
        try:
            with open(self.results_file, mode='r', newline='') as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0] == username:
                        results.append({
                            'username': row[0],
                            'quiz_title': row[1],
                            'score': row[2]
                        })
        except FileNotFoundError:
            pass
        return results