#create a class named question with an __init__method that with two attributes
class Questions:
    def __init__(self,q_text,q_answer):
        self.text = q_text
        self.answer = q_answer
new_q = Questions("Is Python a programming language?","True")  
print(f"Question: {new_q.text}, Answer: {new_q.answer}")
new_q2 = Questions("Is the sky green?","False")  
print(f"Question: {new_q2.text}, Answer: {new_q2.answer}")
new_q3 = Questions("Is 2+2=4?","True")  
print(f"Question: {new_q3.text}, Answer: {new_q3.answer}")      

        