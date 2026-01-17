from question_model import Questions
from data import question_data
#create an empty list named question_bank
question_bank = []
#loop through each item in question_data
for question in question_data:
    #create a new question object using the Questions class
    question_text = question["text"]
    question_answer = question["answer"]
    new_question = Questions(question_text, question_answer)
    #append the new question object to question_bank
    question_bank.append(new_question)
print(question_bank)    


