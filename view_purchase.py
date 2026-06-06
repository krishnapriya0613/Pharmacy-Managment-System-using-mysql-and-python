from tkinter import *
from tkinter import ttk,messagebox
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("View Purchases")
root.geometry("900x400")
root.config(bg="#e8f5e9")

# Title
Label(root, text="Purchase Records", font=("Arial", 16, "bold"),
      bg="#e8f5e9", fg="#1b5e20").pack(pady=10)

# Style
style = ttk.Style()
style.configure("Treeview",
    background="#f1f8e9",
    foreground="black",
    rowheight=25,
    fieldbackground="#f1f8e9"
)
style.map("Treeview", background=[("selected", "#81c784")])

# Table
table = ttk.Treeview(root)

table['columns'] = ("Purchase ID", "Supplier", "Medicine", "Qty", "Price", "Date")

table.column("#0", width=0, stretch=NO)

for col in table['columns']:
    table.column(col, anchor=CENTER, width=130)
    table.heading(col, text=col)

# Fetch data using JOIN
query = """
SELECT 
    p.purchase_id,
    s.supplier_name,
    m.medicine_name,
    p.quantity,
    p.purchase_price,
    p.purchase_date
FROM Purchase p
JOIN Supplier s ON p.supplier_id = s.supplier_id
JOIN Medicine m ON p.medicine_id = m.medicine_id
"""

cursor.execute(query)

for row in cursor.fetchall():
    table.insert("", END, values=row)

table.pack(fill=BOTH, expand=1)

# Scrollbar
scroll = Scrollbar(root)
scroll.pack(side=RIGHT, fill=Y)
table.configure(yscrollcommand=scroll.set)
scroll.config(command=table.yview)

root.mainloop()