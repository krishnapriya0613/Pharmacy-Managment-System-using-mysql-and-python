from tkinter import *
import os

root = Tk()
root.title("Pharmacy Management System")
root.geometry("1000x550")
root.config(bg="#e8f5e9")

# ================= HEADER =================
header = Frame(root, bg="#2e7d32", height=50)
header.pack(fill=X)

Label(
    header,
    text=" Pharmacy Management System",
    bg="#2e7d32",
    fg="white",
    font=("Helvetica", 16, "bold")
).pack(pady=10)

# ================= MAIN FRAME =================
main_frame = Frame(root, bg="#e8f5e9")
main_frame.pack(fill=BOTH, expand=True)

# ================= SIDEBAR (ADD SECTION) =================
sidebar = Frame(main_frame, bg="#388e3c", width=200)
sidebar.pack(side=LEFT, fill=Y)

Label(
    sidebar,
    text="➕ Add Data",
    bg="#388e3c",
    fg="white",
    font=("Arial", 14, "bold")
).pack(pady=15)

def add_button(text, command):
    return Button(
        sidebar,
        text=text,
        command=command,
        width=20,
        height=2,
        bg="#66bb6a",
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat"
    )

# Functions
def open_add_medicine():
    os.system("python add_medicine.py")

def open_add_customer():
    os.system("python add_customer.py")

def open_add_supplier():
    os.system("python add_supplier.py")

def open_add_employee():
    os.system("python add_employee.py")

def open_add_purchase():
    os.system("python add_purchase.py")

def open_add_sale():
    os.system("python add_sale.py")

def open_bill():
    os.system("python bill_report.py")

# Sidebar Buttons
add_button("Add Medicine", open_add_medicine).pack(pady=5)
add_button("Add Customer", open_add_customer).pack(pady=5)
add_button("Add Supplier", open_add_supplier).pack(pady=5)
add_button("Add Employee", open_add_employee).pack(pady=5)
add_button("Add Purchase", open_add_purchase).pack(pady=5)
add_button("Add Sale", open_add_sale).pack(pady=5)

add_button("Generate Bill", open_bill).pack(pady=15)

# ================= CENTER (VIEW DASHBOARD) =================
content = Frame(main_frame, bg="#e8f5e9")
content.pack(fill=BOTH, expand=True)

Label(
    content,
    text="📋 View Dashboard",
    font=("Arial", 18, "bold"),
    bg="#e8f5e9",
    fg="#1b5e20"
).pack(pady=20)

# Card Container
card_frame = Frame(content, bg="#e8f5e9")
card_frame.pack()

def create_card(text, command):
    frame = Frame(card_frame, bg="white", width=180, height=100, bd=1, relief="solid")
    frame.pack_propagate(False)

    Button(
        frame,
        text=text,
        command=command,
        bg="white",
        fg="#2e7d32",
        font=("Arial", 11, "bold"),
        relief="flat"
    ).pack(expand=True)

    return frame

# View Functions
def open_view_medicine():
    os.system("python view_medicine.py")

def open_view_customer():
    os.system("python view_customer.py")

def open_view_supplier():
    os.system("python view_supplier.py")

def open_view_employee():
    os.system("python view_employee.py")

def open_view_sale():
    os.system("python view_sale.py")

def open_view_purchase():
    os.system("python view_purchase.py")

# Cards Layout (Clickable)
create_card("💊 Medicines", open_view_medicine).grid(row=0, column=0, padx=15, pady=10)
create_card("👤 Customers", open_view_customer).grid(row=0, column=1, padx=15)
create_card("🏢 Suppliers", open_view_supplier).grid(row=0, column=2, padx=15)

create_card("👨‍⚕ Employees", open_view_employee).grid(row=1, column=0, padx=15, pady=10)
create_card("🧾 Sales", open_view_sale).grid(row=1, column=1, padx=15)
create_card("📦 Purchases", open_view_purchase).grid(row=1, column=2, padx=15)

# Footer
Label(
    root,
    text="Manage pharmacy operations efficiently",
    bg="#e8f5e9",
    fg="gray",
    font=("Arial", 10)
).pack(pady=5)

root.mainloop()