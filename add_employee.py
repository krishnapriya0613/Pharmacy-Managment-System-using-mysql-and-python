from tkinter import *
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("Add Employee")
root.geometry("400x300")

# Labels & Entries
Label(root, text="Employee ID").grid(row=0, column=0, pady=5)
id_entry = Entry(root)
id_entry.grid(row=0, column=1)

Label(root, text="Name").grid(row=1, column=0, pady=5)
name_entry = Entry(root)
name_entry.grid(row=1, column=1)

Label(root, text="Phone").grid(row=2, column=0, pady=5)
phone_entry = Entry(root)
phone_entry.grid(row=2, column=1)

Label(root, text="Role").grid(row=3, column=0, pady=5)
role_entry = Entry(root)
role_entry.grid(row=3, column=1)

Label(root, text="Salary").grid(row=4, column=0, pady=5)
salary_entry = Entry(root)
salary_entry.grid(row=4, column=1)

def insert_employee():
    try:
        query = "INSERT INTO Employee VALUES (%s,%s,%s,%s,%s)"
        values = (
            id_entry.get(),
            name_entry.get(),
            phone_entry.get(),
            role_entry.get(),
            salary_entry.get()
        )
        cursor.execute(query, values)
        conn.commit()
        print("Employee Added Successfully")

    except Exception as e:
        print("Error:", e)

Button(root, text="Add Employee", command=insert_employee).grid(row=5, column=1, pady=10)

root.mainloop()