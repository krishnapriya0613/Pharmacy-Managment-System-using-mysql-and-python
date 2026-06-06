from tkinter import *
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("Add Purchase")
root.geometry("400x350")

# Labels & Entries
Label(root, text="Purchase ID").grid(row=0, column=0, pady=5)
id_entry = Entry(root)
id_entry.grid(row=0, column=1)

Label(root, text="Date (YYYY-MM-DD)").grid(row=1, column=0, pady=5)
date_entry = Entry(root)
date_entry.grid(row=1, column=1)

Label(root, text="Quantity").grid(row=2, column=0, pady=5)
quantity_entry = Entry(root)
quantity_entry.grid(row=2, column=1)

Label(root, text="Purchase Price").grid(row=3, column=0, pady=5)
price_entry = Entry(root)
price_entry.grid(row=3, column=1)

Label(root, text="Supplier ID").grid(row=4, column=0, pady=5)
supplier_entry = Entry(root)
supplier_entry.grid(row=4, column=1)

Label(root, text="Medicine ID").grid(row=5, column=0, pady=5)
medicine_entry = Entry(root)
medicine_entry.grid(row=5, column=1)


def insert_purchase():
    try:
        purchase_id = id_entry.get()
        date = date_entry.get()
        quantity = int(quantity_entry.get())
        price = float(price_entry.get())
        supplier_id = supplier_entry.get()
        medicine_id = medicine_entry.get()

        # 🔹 Check if medicine exists
        cursor.execute("SELECT * FROM Medicine WHERE medicine_id=%s", (medicine_id,))
        if not cursor.fetchone():
            print("Invalid Medicine ID")
            return

        # 🔹 Insert purchase
        query = "INSERT INTO Purchase VALUES (%s,%s,%s,%s,%s,%s)"
        values = (purchase_id, date, quantity, price, supplier_id, medicine_id)

        cursor.execute(query, values)
        conn.commit()

        # 🔹 Update stock
        cursor.execute(
            "UPDATE Medicine SET stock_quantity = stock_quantity + %s WHERE medicine_id = %s",
            (quantity, medicine_id)
        )
        conn.commit()

        print("Purchase Added & Stock Updated")

    except Exception as e:
        print("Error:", e)


Button(root, text="Add Purchase", command=insert_purchase).grid(row=6, column=1, pady=10)

root.mainloop()