from tkinter import *
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("Add Medicine")
root.geometry("400x300")

Label(root, text="Medicine ID").grid(row=0, column=0)
id_entry = Entry(root)
id_entry.grid(row=0, column=1)

Label(root, text="Name").grid(row=1, column=0)
name_entry = Entry(root)
name_entry.grid(row=1, column=1)

Label(root, text="Category").grid(row=2, column=0)
category_entry = Entry(root)
category_entry.grid(row=2, column=1)

Label(root, text="Price").grid(row=3, column=0)
price_entry = Entry(root)
price_entry.grid(row=3, column=1)

Label(root, text="Expiry Date (YYYY-MM-DD)").grid(row=4, column=0)
expiry_entry = Entry(root)
expiry_entry.grid(row=4, column=1)

Label(root, text="Stock Quantity").grid(row=5, column=0)
stock_entry = Entry(root)
stock_entry.grid(row=5, column=1)

Label(root, text="Supplier ID").grid(row=6, column=0)
supplier_entry = Entry(root)
supplier_entry.grid(row=6, column=1)

def insert_data():
    query = "INSERT INTO Medicine VALUES (%s,%s,%s,%s,%s,%s,%s)"
    values = (
        id_entry.get(),
        name_entry.get(),
        category_entry.get(),
        price_entry.get(),
        expiry_entry.get(),
        stock_entry.get(),
        supplier_entry.get()
    )
    cursor.execute(query, values)
    conn.commit()
    print("Medicine Added")

Button(root, text="Add Medicine", command=insert_data).grid(row=7, column=1)

root.mainloop()