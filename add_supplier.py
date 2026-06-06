from tkinter import *
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("Add Supplier")
root.geometry("400x300")

# Labels & Entries
Label(root, text="Supplier ID").grid(row=0, column=0, pady=5)
id_entry = Entry(root)
id_entry.grid(row=0, column=1)

Label(root, text="Name").grid(row=1, column=0, pady=5)
name_entry = Entry(root)
name_entry.grid(row=1, column=1)

Label(root, text="Phone").grid(row=2, column=0, pady=5)
phone_entry = Entry(root)
phone_entry.grid(row=2, column=1)

Label(root, text="Address").grid(row=3, column=0, pady=5)
address_entry = Entry(root)
address_entry.grid(row=3, column=1)

Label(root, text="Email").grid(row=4, column=0, pady=5)
email_entry = Entry(root)
email_entry.grid(row=4, column=1)

def insert_supplier():
    try:
        query = "INSERT INTO Supplier VALUES (%s,%s,%s,%s,%s)"
        values = (
            id_entry.get(),
            name_entry.get(),
            phone_entry.get(),
            address_entry.get(),
            email_entry.get()
        )
        cursor.execute(query, values)
        conn.commit()
        print("Supplier Added Successfully")

    except Exception as e:
        print("Error:", e)

Button(root, text="Add Supplier", command=insert_supplier).grid(row=5, column=1, pady=10)

root.mainloop()