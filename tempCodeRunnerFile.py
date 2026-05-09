import tkinter as tk
from tkinter import messagebox
import csv
import os

FILE_NAME = "employees.csv"

# Create CSV file if it doesn't exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Department"])

# Add employees to CSV
def add_employee():
    emp_id = entry_id.get()
    name = entry_name.get()
    department = entry_department.get()

    if emp_id == "" or name == "" or department == "":
        messagebox.showwarning("Input Error", "Please fill all fields")
        return

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([emp_id, name, department])
    messagebox.showinfo("Success", "Employee added successfully!")

    clear_fields()
    display_employees()

# Display employees in the texbox
def display_employees():
    text_area.delete(1.0, tk.END)

    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)

        for row in reader:
            text_area.insert(tk.END, f"{row}\n")

# Search employee
def search_employee():
    search_id = entry_search.get()

    found = False

    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] == search_id:
                messagebox.showinfo("Employee Found", f"ID: {row[0]}\nName: {row[1]}\nDepartment: {row[2]}")
                found = True
                break
        
        if not found:
            messagebox.showerror("Not Found", "Employee not found")

# Clears input fields

def clear_fields():
    entry_id.delete(0,tk.END)
    entry_name.delete(0, tk.END)
    entry_department.delete(0, tk.END)



# Create CSV file
create_file()

# GUI Window
root = tk.Tk()
root.title("Employee Management System")
root.geometry("700x500")

# Labels
tk.Label(root, text= "Employee ID").pack()
entry_id = tk.Entry(root, width=40)
entry_id.pack()

tk.Label(root, text= "Employee Name").pack()
entry_name = tk.Entry(root, width=40)
entry_name.pack()

tk.Label(root, text="Department").pack()
entry_department = tk.Entry(root, width=40)
entry_department.pack()

#BUTTONS
tk.Button(root, text="Add Employee", command=add_employee).pack(pady=10)

tk.Label(root, text="Search by Employee ID").pack()
entry_search = tk.Entry(root, width = 40)
entry_search.pack()

tk.Button(root, text="Search Employee", command=search_employee).pack(pady=10)
tk.Button(root, text="Display Employees", command=display_employees).pack(pady=10)

#Text Area
text_area = tk.Text(root, height=15, width=80)
text_area.pack(pady=10)

# Start GUI
root.mainloop()