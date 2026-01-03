from tkinter import *
from datetime import date

window = Tk()
window.title("Age Calculator")
window.geometry("300x250")

def calculate_age():
    day = int(day_entry.get())
    month = int(month_entry.get())
    year = int(year_entry.get())

    today = date.today()
    dob = date(year, month, day)

    age = today.year - dob.year

    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1

    result_label.config(text="Your age is: " + str(age) + " years")

Label(window, text="Age Calculator", font=("Arial", 14)).pack(pady=10)

Label(window, text="Day").pack()
day_entry = Entry(window)
day_entry.pack()

Label(window, text="Month").pack()
month_entry = Entry(window)
month_entry.pack()

Label(window, text="Year").pack()
year_entry = Entry(window)
year_entry.pack()

Button(window, text="Calculate Age", command=calculate_age).pack(pady=10)

result_label = Label(window, text="", font=("Arial", 12))
result_label.pack()

window.mainloop()