# from main import new_question

class Quiz:

    def __init__(self, q_list):
        self.question_number = 0
        self.question_list = q_list
        self.user_score = 0

    def next_question(self):
        current_question = self.question_list[self.question_number]
        q_n = self.question_number + 1
        user_answer = input(f"Q{q_n}: {current_question.question} (True / False) ").lower()
        if user_answer == current_question.answer:
            print("Yayyy!!!! That's the correct answer")
            self.user_score += 1
            print(f"Your current score is {self.user_score}")
            return user_answer, current_question, q_n
        else:
            print(f"Whoops wrong answer! The correct answer is {current_question.answer}")
            print(f"Your current score is {self.user_score}")
            return user_answer, current_question, q_n

    def still_has_questions(self):
        user_ans, last_question, ques_no = self.next_question()
        quiz_on = True
        while quiz_on:
            if self.question_number == len(self.question_list) - 1:
                quiz_on = False
                print(f"Your final score is {self.user_score}")
                if self.user_score == len(self.question_list):
                    print("Wow!!! You answered all of them correctly!")
                elif 6 >= self.user_score < len(self.question_list):
                    print("That was great attempt!!")
                else:
                    print(f"Whoops! There were some wrong answers but it was still a good try")
            else:
                self.question_number += 1
                self.next_question()