import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("College Student Registration Form")
root.geometry("400x500")

# Function to submit form
def submit_form():
    name = name_entry.get()
    age = age_entry.get()
    gender = gender_var.get()
    course = course_var.get()

    messagebox.showinfo("Registration Successful",
                        f"Name: {name}\nAge: {age}\nGender: {gender}\nCourse: {course}")

# Title Label
title = tk.Label(root, text="Student Registration Form", font=("Arial", 16))
title.pack(pady=10)

# Name
name_label = tk.Label(root, text="Name")
name_label.pack()
name_entry = tk.Entry(root)
name_entry.pack()

# Age
age_label = tk.Label(root, text="Age")
age_label.pack()
age_entry = tk.Entry(root)
age_entry.pack()

# Gender
gender_label = tk.Label(root, text="Gender")
gender_label.pack()

gender_var = tk.StringVar()

male = tk.Radiobutton(root, text="Male", variable=gender_var, value="Male")
male.pack()

female = tk.Radiobutton(root, text="Female", variable=gender_var, value="Female")
female.pack()

# Course selection
course_label = tk.Label(root, text="Select Course")
course_label.pack()

course_var = tk.StringVar()
course_var.set("BSc")

course_menu = tk.OptionMenu(root, course_var, "BSc", "BCA", "BCom", "BA")
course_menu.pack()

# Skills
skills_label = tk.Label(root, text="Skills")
skills_label.pack()

python_skill = tk.IntVar()
java_skill = tk.IntVar()

python_check = tk.Checkbutton(root, text="Python", variable=python_skill)
python_check.pack()

java_check = tk.Checkbutton(root, text="Java", variable=java_skill)
java_check.pack()

# Submit button
submit_btn = tk.Button(root, text="Submit", command=submit_form)
submit_btn.pack(pady=20)

# Run the program
root.mainloop()