from tkinter import *
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("Add Customer")
root.geometry("350x250")

# Labels and Entries
Label(root, text="Customer ID").grid(row=0, column=0, pady=5)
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

# Insert Function
def insert_data():
    try:
        query = "INSERT INTO Customer VALUES (%s,%s,%s,%s)"
        values = (
            id_entry.get(),
            name_entry.get(),
            phone_entry.get(),
            address_entry.get()
        )
        cursor.execute(query, values)
        conn.commit()
        print("Customer Added Successfully")
    except Exception as e:
        print("Error:", e)

Button(root, text="Add Customer", command=insert_data).grid(row=4, column=1, pady=10)

root.mainloop()