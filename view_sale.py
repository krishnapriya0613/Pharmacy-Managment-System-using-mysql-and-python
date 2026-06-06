from tkinter import *
from tkinter import ttk,messagebox
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("View Sales")
root.geometry("900x400")
root.config(bg="#e8f5e9")

# Title
Label(root, text="Sales Records", font=("Arial", 16, "bold"),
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

table['columns'] = ("Sale ID", "Customer", "Medicine", "Qty", "Total", "Date")

table.column("#0", width=0, stretch=NO)

for col in table['columns']:
    table.column(col, anchor=CENTER, width=130)
    table.heading(col, text=col)

# Fetch data using JOIN (better view)
query = """
SELECT 
    s.sale_id,
    c.customer_name,
    m.medicine_name,
    s.quantity,
    s.total_amount,
    s.sale_date
FROM Sale s
JOIN Customer c ON s.customer_id = c.customer_id
JOIN Medicine m ON s.medicine_id = m.medicine_id
"""

cursor.execute(query)

for row in cursor.fetchall():
    table.insert("", END, values=row)

table.pack(fill=BOTH, expand=1)
def delete_sale():
    selected = table.focus()
    values = table.item(selected, 'values')
    sid = values[0]

    cursor.execute("DELETE FROM Sale WHERE sale_id=%s", (sid,))
    conn.commit()
    table.delete(selected)
Button(root, text="Delete Selected", bg="#e57373", fg="white",
       command=delete_sale).pack(pady=10)

# Scrollbar
scroll = Scrollbar(root)
scroll.pack(side=RIGHT, fill=Y)
table.configure(yscrollcommand=scroll.set)
scroll.config(command=table.yview)

root.mainloop()