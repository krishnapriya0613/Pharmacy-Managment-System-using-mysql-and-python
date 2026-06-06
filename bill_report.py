from tkinter import *
from db import connect_db

conn = connect_db()
cursor = conn.cursor()

root = Tk()
root.title("Generate Bill")
root.geometry("500x400")

Label(root, text="Enter Sale ID", font=("Arial", 12)).pack(pady=10)

sale_entry = Entry(root)
sale_entry.pack(pady=5)

result_text = Text(root, height=15, width=60)
result_text.pack(pady=10)

def generate_bill():
    sale_id = sale_entry.get()

    query = """
    SELECT 
        s.sale_id,
        c.customer_name,
        m.medicine_name,
        m.price,
        s.quantity,
        s.total_amount
    FROM Sale s
    JOIN Customer c ON s.customer_id = c.customer_id
    JOIN Medicine m ON s.medicine_id = m.medicine_id
    WHERE s.sale_id = %s
    """

    cursor.execute(query, (sale_id,))
    result = cursor.fetchone()

    result_text.delete("1.0", END)

    if result:
        bill = f"""
        ----------- BILL -----------

        Sale ID      : {result[0]}
        Customer     : {result[1]}
        Medicine     : {result[2]}
        Price        : {result[3]}
        Quantity     : {result[4]}

        ----------------------------
        Total Amount : {result[5]}
        ----------------------------
        """

        result_text.insert(END, bill)
    else:
        result_text.insert(END, "No sale found!")

Button(root, text="Generate Bill", command=generate_bill).pack(pady=10)

root.mainloop()