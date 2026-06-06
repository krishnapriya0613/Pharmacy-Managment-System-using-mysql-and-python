from tkinter import *
from tkinter import messagebox
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

def add_sale():
    sale_id = entry_sale_id.get()
    date = entry_date.get()
    qty = int(entry_qty.get())
    total = float(entry_total.get())
    cust_id = entry_customer.get()
    emp_id = entry_employee.get()
    med_id = entry_medicine.get()

    # 🟢 STEP 1: CHECK STOCK
    cursor.execute("SELECT stock_quantity FROM Medicine WHERE medicine_id=%s", (med_id,))
    result = cursor.fetchone()

    if result is None:
        messagebox.showerror("Error", "Medicine not found")
        return

    stock = result[0]

    # 🛑 STEP 2: VALIDATION
    if stock == 0:
        messagebox.showerror("Error", "Sale cannot be placed. No stock available.")
        return

    if qty > stock:
        messagebox.showerror("Error", f"Only {stock} items available in stock")
        return

    # 🟢 STEP 3: INSERT SALE
    cursor.execute("""
        INSERT INTO Sale VALUES (%s,%s,%s,%s,%s,%s,%s)
    """, (sale_id, date, qty, total, cust_id, emp_id, med_id))

    # 🟢 STEP 4: UPDATE STOCK
    new_stock = stock - qty
    cursor.execute("""
        UPDATE Medicine SET stock_quantity=%s WHERE medicine_id=%s
    """, (new_stock, med_id))

    conn.commit()

    messagebox.showinfo("Success", "Sale added and stock updated")

# ================= UI =================

root = Tk()
root.title("Add Sale")
root.geometry("400x400")

Label(root, text="Sale ID").pack()
entry_sale_id = Entry(root)
entry_sale_id.pack()

Label(root, text="Date").pack()
entry_date = Entry(root)
entry_date.pack()

Label(root, text="Quantity").pack()
entry_qty = Entry(root)
entry_qty.pack()

Label(root, text="Total Amount").pack()
entry_total = Entry(root)
entry_total.pack()

Label(root, text="Customer ID").pack()
entry_customer = Entry(root)
entry_customer.pack()

Label(root, text="Employee ID").pack()
entry_employee = Entry(root)
entry_employee.pack()

Label(root, text="Medicine ID").pack()
entry_medicine = Entry(root)
entry_medicine.pack()

Button(root, text="Add Sale", command=add_sale).pack(pady=10)

root.mainloop()