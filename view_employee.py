from tkinter import *
from tkinter import ttk,messagebox
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("View Employees")
root.geometry("900x400")
root.config(bg="#e8f5e9")

Label(root, text="Employee Records", font=("Arial", 16, "bold"),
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

table['columns'] = ("ID", "Name", "Phone", "Role", "Salary")

table.column("#0", width=0, stretch=NO)

for col in table['columns']:
    table.column(col, anchor=CENTER, width=150)
    table.heading(col, text=col)

cursor.execute("SELECT * FROM Employee")

for row in cursor.fetchall():
    table.insert("", END, values=row)

table.pack(fill=BOTH, expand=1)
def delete_employee():
    selected = table.focus()
    values = table.item(selected, 'values')
    eid = values[0]

    cursor.execute("DELETE FROM Employee WHERE employee_id=%s", (eid,))
    conn.commit()
    table.delete(selected)
Button(root, text="Delete Selected", bg="#e57373", fg="white",
       command=delete_employee).pack(pady=10)

scroll = Scrollbar(root)
scroll.pack(side=RIGHT, fill=Y)
table.configure(yscrollcommand=scroll.set)
scroll.config(command=table.yview)

root.mainloop()