from tkinter import *
from tkinter import ttk, messagebox
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("View Customers")
root.geometry("800x400")
root.config(bg="#e8f5e9")

Label(root, text="Customer Records", font=("Arial", 16, "bold"),
      bg="#e8f5e9", fg="#1b5e20").pack(pady=10)

style = ttk.Style()
style.configure("Treeview", background="#f1f8e9", rowheight=25)

table = ttk.Treeview(root)
table['columns'] = ("ID", "Name", "Phone", "Address")
table.column("#0", width=0)

for col in table['columns']:
    table.column(col, anchor=CENTER, width=150)
    table.heading(col, text=col)

cursor.execute("SELECT * FROM Customer")
for row in cursor.fetchall():
    table.insert("", END, values=row)

table.pack(fill=BOTH, expand=1)

def delete_customer():
    selected = table.focus()
    if not selected:
        messagebox.showwarning("Warning", "Select a row")
        return

    values = table.item(selected, 'values')
    customer_id = values[0]

    cursor.execute("DELETE FROM Customer WHERE customer_id=%s", (customer_id,))
    conn.commit()

    table.delete(selected)
    messagebox.showinfo("Success", "Customer deleted")

Button(root, text="Delete Selected", bg="#e57373", fg="white",
       command=delete_customer).pack(pady=10)

root.mainloop()