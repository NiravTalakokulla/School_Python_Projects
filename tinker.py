import tkinter as tk

#main window
window = tk.Tk()
window.title("Quiz App")
window.geometry("400x300")
#background color extension
window.configure(bg="#FF0000")

#quiz data

questions = ["What is the output of 2 + 3?","Which keyword is used to define a function?","Which library is used for GUI in Python?"]
options = [["4","5","6"], ["func","def","function"], ["pygame","tkinter","random"]]

correct_answers =["5","def","tkinter"]

#variables
current_question = 0
score = 0

# Labels
question_label = tk.Label(window,text = questions[current_question],font = ("Arial",14))
question_label.pack(pady=20)

button1 = tk.Button(window,text=options[current_question][0],width=20)
button1.pack(pady=5)

button2 = tk.Button(window,text=options[current_question][1],width=20)
button2.pack(pady=5)

button3 = tk.Button(window,text=options[current_question][2],width=20)
button3.pack(pady=5)
# correct/wrong display
correct_wrong_label = tk.Label(window,text="",font = ("Arial",12))
correct_wrong_label.pack(pady=10)

# Check the answer
def check_answer(selected):
    global current_question,score

    if selected == correct_answers[current_question]:
        score += 1
        correct_wrong_label.config(text="Correct!")
        window.after(250,correct_wrong_label.forget)
        correct_wrong_label.pack()
    else:
        correct_wrong_label.config(text="Wrong!")
        window.after(250,correct_wrong_label.forget)
        correct_wrong_label.pack()
        
    current_question += 1

    if current_question < len(questions):
        question_label.config(text=questions[current_question])
        button1.config(text = options[current_question][0])
        button2.config(text = options[current_question][1])
        button3.config(text = options[current_question][2])
    else:
        show_score()

def show_score():
    question_label.config(text=f"Quiz Over! Your score is {score}/{len(questions)}")
    button1.pack_forget()
    button2.pack_forget()
    button3.pack_forget()

button1.config(command=lambda: check_answer(button1.cget("text")))
button2.config(command=lambda: check_answer(button2.cget("text")))
button3.config(command=lambda: check_answer(button3.cget("text")))

    
window.mainloop()
