from tkinter import *
from tkinter import ttk, messagebox
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("View Medicines")
root.geometry("950x400")
root.config(bg="#e8f5e9")

Label(root, text="Medicine Records", font=("Arial", 16, "bold"),
      bg="#e8f5e9", fg="#1b5e20").pack(pady=10)

style = ttk.Style()
style.configure("Treeview",
    background="#f1f8e9",
    foreground="black",
    rowheight=25,
    fieldbackground="#f1f8e9"
)
style.map("Treeview", background=[("selected", "#81c784")])

table = ttk.Treeview(root)

table['columns'] = ("ID", "Name", "Category", "Price", "Expiry", "Stock", "Supplier")

table.column("#0", width=0, stretch=NO)

for col in table['columns']:
    table.column(col, anchor=CENTER, width=120)
    table.heading(col, text=col)

query = """
SELECT 
    m.medicine_id,
    m.medicine_name,
    m.category,
    m.price,
    m.expiry_date,
    m.stock_quantity,
    s.supplier_name
FROM Medicine m
JOIN Supplier s ON m.supplier_id = s.supplier_id
"""

cursor.execute(query)

for row in cursor.fetchall():
    table.insert("", END, values=row)

table.pack(fill=BOTH, expand=1)
def delete_medicine():
    selected = table.focus()
    if not selected:
        messagebox.showwarning("Warning", "Select a row")
        return

    values = table.item(selected, 'values')
    med_id = values[0]

    cursor.execute("DELETE FROM Medicine WHERE medicine_id=%s", (med_id,))
    conn.commit()

    table.delete(selected)
    messagebox.showinfo("Success", "Medicine deleted")

Button(root, text="Delete Selected", bg="#e57373", fg="white",
       command=delete_medicine).pack(pady=10)

scroll = Scrollbar(root)
scroll.pack(side=RIGHT, fill=Y)
table.configure(yscrollcommand=scroll.set)
scroll.config(command=table.yview)

root.mainloop()