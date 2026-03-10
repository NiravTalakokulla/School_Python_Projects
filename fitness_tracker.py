import tkinter as tk
import random
#main window
root = tk.Tk()
root.title("Fitness Tracker")
display_name = tk.Label(root, text="Fitness Tracker", font=("Arial", 16))
display_name.pack(pady=10)
root.geometry("400x520")
#background
root.configure(bg="#00AC37")
#Lists
activity_name_list = []
minutes_list = []
day_list = []
#File
file = open("fitness_data.txt", "a")
#Labels
activity = tk.Entry(root, text="Enter Activity: ", font=("Arial", 14))
activity_label = tk.Label(root, text=" Enter Activity Name:", font=("Arial", 12), bg="#00AC37")
minutes_entry = tk.Entry(root, text="Enter Minutes: ", font=("Arial", 14))
minutes_label = tk.Label(root, text=" Enter Minutes Spent:", font=("Arial", 12), bg="#00AC37")
day_entry = tk.Entry(root, text="Enter Day: ", font=("Arial", 14))
day_label = tk.Label(root, text=" Enter Day of the Week(DD/MM/YY):", font=("Arial", 12), bg="#00AC37")
confirmation_label = tk.Label(root, text="", font=("Arial", 12), bg="#00AC37")
add_entry_button = tk.Button(root, text="Add Entry", font=("Arial", 14), command=lambda: add_entry())
motivation_label = tk.Label(root,text="Keep Going!", font=("Arial", 12), bg="#00AC37")
summary_button = tk.Button(root, text="Summary", font=("Arial", 14), command=lambda: summary())
summary_label = tk.Label(root, text="", font=("Arial", 12), bg="#00AC37")
summary_close_button = tk.Button(root, text="Close Summary", font=("Arial", 14), command=lambda: summary_close())
#add_entry function
def add_entry():
    activity_name = activity.get()
    minutes = minutes_entry.get()
    day = day_entry.get()
    activity_name_list.append(activity_name)
    minutes_list.append(minutes)
    day_list.append(day)
    file.write("Activity: " + activity_name + "\n")
    file.write("Minutes: " + minutes + "\n")
    file.write("Day: " + day + "\n")
    file.write("------------------------" + "\n")
    file.flush()
    activity.delete(0, tk.END)
    minutes_entry.delete(0, tk.END)
    day_entry.delete(0, tk.END)
    confirmation_label.config(text="Entry Added!, Add more!")
def summary():
    file.flush()   
    read_file = open("fitness_data.txt", "r")
    contents = read_file.read()
    read_file.close()
    summary_label.config(text=contents)
def summary_close():
    summary_label.config(text="")




motivation_label.pack(pady=10)

activity_label.pack(pady=6)
activity.pack(pady=5)

minutes_label.pack(pady=6)
minutes_entry.pack(pady=5)

day_label.pack(pady=6)
day_entry.pack(pady=5)

add_entry_button.pack(pady=10)
confirmation_label.pack(pady=5)

summary_close_button.pack(pady=2,);  summary_button.pack(pady=2)

summary_label.pack(pady=2)

root.mainloop()