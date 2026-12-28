from question_model import QuestionModel
from data2 import question_data
from quiz_brain import Quiz

question_bank = []

for question in question_data:
    question_text = question["question"]
    question_answer = question["correct_answer"].lower()
    new_question = QuestionModel(question_text, question_answer)
    question_bank.append(new_question)

print(len(question_bank))
quiz = Quiz(question_bank)
quiz.still_has_questions()
