
import tkinter as tk
from tkinter import ttk, messagebox
from student import add_student, get_students
from database import get_connection


PINK = "#E8BFC8"
DARK = "#713D50"
CREAM = "#FFF7F3"
WHITE = "#FFFFFF"
GOLD = "#C58B78"
TEXT = "#382832"

root = tk.Tk()
root.title("Student Management System")
root.geometry("1350x780")
root.minsize(1100, 650)
root.configure(bg=CREAM)


# HEADER
header = tk.Frame(root, bg=DARK, height=75)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 21, "bold"),
    bg=DARK,
    fg=WHITE
).pack(side="left", padx=25)

tk.Label(
    header,
    text="PREMIUM EDITION",
    font=("Arial", 11, "bold"),
    bg=DARK,
    fg=PINK
).pack(side="right", padx=25)


# SIDEBAR
sidebar = tk.Frame(root, bg=PINK, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="MAIN MENU",
    font=("Arial", 17, "bold"),
    bg=PINK,
    fg=DARK
).pack(pady=(30, 25))


# MAIN CONTENT
content = tk.Frame(root, bg=CREAM)
content.pack(side="left", fill="both", expand=True)


def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


# DASHBOARD
def show_dashboard():
    clear_content()

    tk.Label(
        content,
        text="Dashboard",
        font=("Arial", 27, "bold"),
        bg=CREAM,
        fg=DARK
    ).pack(anchor="w", padx=30, pady=(25, 5))

    tk.Label(
        content,
        text="Welcome to your Student Management System",
        font=("Arial", 12),
        bg=CREAM,
        fg=TEXT
    ).pack(anchor="w", padx=33)

    try:
        records = get_students()
        total = len(records)
    except Exception as e:
        total = "Error"
        messagebox.showerror("Database Error", str(e))

    cards = tk.Frame(content, bg=CREAM)
    cards.pack(fill="x", padx=20, pady=35)

    card_data = [
        ("TOTAL STUDENTS", str(total), DARK),
        ("STUDENT RECORDS", str(total), GOLD),
        ("DATABASE", "ORACLE", "#A85D78")
    ]

    for heading, value, color in card_data:
        card = tk.Frame(
            cards,
            bg=WHITE,
            highlightbackground=PINK,
            highlightthickness=2
        )
        card.pack(side="left", expand=True, fill="both", padx=8)

        tk.Label(
            card,
            text=heading,
            font=("Arial", 10, "bold"),
            bg=WHITE,
            fg=color
        ).pack(pady=(18, 8))

        tk.Label(
            card,
            text=value,
            font=("Arial", 22, "bold"),
            bg=WHITE,
            fg=DARK
        ).pack(pady=(0, 18))

    tk.Label(
        content,
        text="Manage your student records using the menu.",
        font=("Arial", 15, "bold"),
        bg=CREAM,
        fg=DARK
    ).pack(pady=30)


# ADD STUDENT
def show_add_student():
    clear_content()

    tk.Label(
        content,
        text="ADD NEW STUDENT",
        font=("Arial", 24, "bold"),
        bg=CREAM,
        fg=DARK
    ).pack(anchor="w", padx=30, pady=25)

    form = tk.Frame(content, bg=WHITE)
    form.pack(fill="both", expand=True, padx=30, pady=10)

    fields = [
        "First Name",
        "Last Name",
        "Date of Birth (YYYY-MM-DD)",
        "Email",
        "Phone",
        "Address",
        "Department ID",
        "Admission Date (YYYY-MM-DD)"
    ]

    entries = {}

    for i, field in enumerate(fields):
        row = i // 2
        col = (i % 2) * 2

        tk.Label(
            form,
            text=field,
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=DARK
        ).grid(row=row, column=col, padx=20, pady=15, sticky="w")

        entry = tk.Entry(
            form,
            font=("Arial", 12),
            width=25,
            bd=1,
            relief="solid"
        )
        entry.grid(row=row, column=col + 1, padx=10, pady=15)

        entries[field] = entry

    tk.Label(
        form,
        text="Gender",
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=DARK
    ).grid(row=4, column=0, padx=20, pady=15, sticky="w")

    gender = ttk.Combobox(
        form,
        values=["Male", "Female", "Other"],
        font=("Arial", 12),
        width=23,
        state="readonly"
    )
    gender.grid(row=4, column=1, padx=10, pady=15)
    gender.set("Select Gender")

    def save_student():
        first = entries["First Name"].get().strip()
        last = entries["Last Name"].get().strip()
        dob = entries["Date of Birth (YYYY-MM-DD)"].get().strip()
        email = entries["Email"].get().strip()
        phone = entries["Phone"].get().strip()
        address = entries["Address"].get().strip()
        dept = entries["Department ID"].get().strip()
        admission = entries["Admission Date (YYYY-MM-DD)"].get().strip()

        if not first or not dob or not dept or not admission:
            messagebox.showwarning(
                "Missing Information",
                "Please fill First Name, DOB, Department ID and Admission Date."
            )
            return

        if gender.get() not in ["Male", "Female", "Other"]:
            messagebox.showwarning(
                "Gender",
                "Please select gender."
            )
            return

        try:
            dept_id = int(dept)

            if dept_id <= 0:
                raise ValueError

            add_student(
                first,
                last,
                gender.get(),
                dob,
                email,
                phone,
                address,
                dept_id,
                admission
            )

            messagebox.showinfo(
                "Success",
                "Student added successfully!"
            )

            show_view_students()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Department ID must be a positive number."
            )

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    tk.Button(
        form,
        text="SAVE STUDENT",
        font=("Arial", 12, "bold"),
        bg=DARK,
        fg=WHITE,
        activebackground=GOLD,
        relief="flat",
        cursor="hand2",
        padx=25,
        pady=12,
        command=save_student
    ).grid(row=5, column=1, pady=30)


# VIEW STUDENTS
def show_view_students():
    clear_content()

    tk.Label(
        content,
        text="STUDENT RECORDS",
        font=("Arial", 24, "bold"),
        bg=CREAM,
        fg=DARK
    ).pack(anchor="w", padx=30, pady=20)

    search_frame = tk.Frame(content, bg=CREAM)
    search_frame.pack(fill="x", padx=30, pady=10)

    tk.Label(
        search_frame,
        text="Search Student:",
        font=("Arial", 11, "bold"),
        bg=CREAM,
        fg=DARK
    ).pack(side="left")

    search_entry = tk.Entry(
        search_frame,
        font=("Arial", 12),
        width=30
    )
    search_entry.pack(side="left", padx=10, ipady=5)

    table_frame = tk.Frame(content, bg=WHITE)
    table_frame.pack(fill="both", expand=True, padx=25, pady=15)

    columns = (
        "ID", "First Name", "Last Name", "Gender",
        "DOB", "Email", "Phone", "Address",
        "Dept ID", "Admission Date"
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Treeview",
        rowheight=32,
        font=("Arial", 9),
        background=WHITE,
        foreground=TEXT,
        fieldbackground=WHITE
    )

    style.configure(
        "Treeview.Heading",
        background=DARK,
        foreground=WHITE,
        font=("Arial", 9, "bold")
    )

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=115, anchor="center")

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    table.configure(yscrollcommand=scrollbar.set)

    table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    try:
        records = get_students()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        records = []

    def fill_table(data):
        for item in table.get_children():
            table.delete(item)

        for record in data:
            values = list(record)

            for i, value in enumerate(values):
                if hasattr(value, "strftime"):
                    values[i] = value.strftime("%Y-%m-%d")

            table.insert("", "end", values=values)

    fill_table(records)

    def search_student():
        keyword = search_entry.get().strip().lower()

        filtered = [
            record for record in records
            if keyword in " ".join(
                str(value) for value in record if value is not None
            ).lower()
        ]

        fill_table(filtered)

    tk.Button(
        search_frame,
        text="SEARCH",
        bg=DARK,
        fg=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat",
        command=search_student,
        padx=15
    ).pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="REFRESH",
        bg=GOLD,
        fg=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat",
        command=show_view_students,
        padx=15
    ).pack(side="left", padx=5)


# UPDATE STUDENT
def show_update_student():
    clear_content()

    tk.Label(
        content,
        text="UPDATE STUDENT",
        font=("Arial", 24, "bold"),
        bg=CREAM,
        fg=DARK
    ).pack(anchor="w", padx=30, pady=20)

    form = tk.Frame(content, bg=WHITE)
    form.pack(fill="both", expand=True, padx=30, pady=10)

    tk.Label(
        form,
        text="Enter Student ID",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=DARK
    ).grid(row=0, column=0, padx=15, pady=12, sticky="w")

    id_entry = tk.Entry(form, font=("Arial", 11), width=25)
    id_entry.grid(row=0, column=1, padx=10, pady=12)

    fields = [
        "First Name",
        "Last Name",
        "Gender",
        "Date of Birth (YYYY-MM-DD)",
        "Email",
        "Phone",
        "Address",
        "Department ID",
        "Admission Date (YYYY-MM-DD)"
    ]

    entries = {}

    for i, field in enumerate(fields):
        row = (i // 2) + 1
        col = (i % 2) * 2

        tk.Label(
            form,
            text=field,
            font=("Arial", 10, "bold"),
            bg=WHITE,
            fg=DARK
        ).grid(row=row, column=col, padx=12, pady=10, sticky="w")

        if field == "Gender":
            entry = ttk.Combobox(
                form,
                values=["Male", "Female", "Other"],
                state="readonly",
                width=23
            )
        else:
            entry = tk.Entry(form, font=("Arial", 11), width=25)

        entry.grid(row=row, column=col + 1, padx=10, pady=10)
        entries[field] = entry

    def load_student():
        connection = None
        cursor = None

        try:
            student_id = int(id_entry.get())

            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute("""
                SELECT first_name, last_name, gender,
                       dob, email, phone, address,
                       dept_id, admission_date
                FROM students
                WHERE student_id = :1
            """, (student_id,))

            record = cursor.fetchone()

            if not record:
                messagebox.showerror("Error", "Student not found!")
                return

            for field, value in zip(fields, record):
                entry = entries[field]

                if field == "Gender":
                    entry.set(value if value else "")
                else:
                    entry.delete(0, tk.END)

                    if hasattr(value, "strftime"):
                        value = value.strftime("%Y-%m-%d")

                    if value is not None:
                        entry.insert(0, str(value))

        except ValueError:
            messagebox.showerror("Error", "Enter a valid Student ID.")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def update_record():
        connection = None
        cursor = None

        try:
            student_id = int(id_entry.get())

            values = [
                entries[field].get().strip()
                for field in fields
            ]

            if not values[0] or not values[3] or not values[7] or not values[8]:
                messagebox.showwarning(
                    "Warning",
                    "Please fill all required fields."
                )
                return

            if values[2] not in ["Male", "Female", "Other"]:
                messagebox.showwarning(
                    "Warning",
                    "Please select a valid gender."
                )
                return

            dept_id = int(values[7])

            if dept_id <= 0:
                raise ValueError

            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE students
                SET first_name = :1,
                    last_name = :2,
                    gender = :3,
                    dob = TO_DATE(:4, 'YYYY-MM-DD'),
                    email = :5,
                    phone = :6,
                    address = :7,
                    dept_id = :8,
                    admission_date = TO_DATE(:9, 'YYYY-MM-DD')
                WHERE student_id = :10
            """, (
                values[0], values[1], values[2],
                values[3], values[4], values[5],
                values[6], dept_id, values[8],
                student_id
            ))

            if cursor.rowcount == 0:
                connection.rollback()
                messagebox.showerror("Error", "Student not found!")
            else:
                connection.commit()
                messagebox.showinfo(
                    "Success",
                    "Student updated successfully!"
                )

        except ValueError:
            if connection:
                connection.rollback()

            messagebox.showerror(
                "Invalid Input",
                "Student ID and Department ID must be valid numbers."
            )

        except Exception as e:
            if connection:
                connection.rollback()

            messagebox.showerror("Database Error", str(e))

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    tk.Button(
        form,
        text="LOAD STUDENT",
        bg=GOLD,
        fg=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat",
        command=load_student,
        padx=20,
        pady=8
    ).grid(row=6, column=1, pady=15)

    tk.Button(
        form,
        text="UPDATE RECORD",
        bg=DARK,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        relief="flat",
        command=update_record,
        padx=25,
        pady=10
    ).grid(row=6, column=3, pady=15)


# DELETE STUDENT
def show_delete_student():
    clear_content()

    tk.Label(
        content,
        text="DELETE STUDENT",
        font=("Arial", 24, "bold"),
        bg=CREAM,
        fg=DARK
    ).pack(pady=35)

    form = tk.Frame(content, bg=WHITE)
    form.pack(padx=40, pady=30)

    tk.Label(
        form,
        text="Enter Student ID",
        font=("Arial", 13, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(padx=50, pady=20)

    id_entry = tk.Entry(form, font=("Arial", 13), width=25)
    id_entry.pack(pady=10)

    def delete_record():
        connection = None
        cursor = None

        student_id = id_entry.get().strip()

        if not student_id:
            messagebox.showwarning(
                "Warning",
                "Please enter Student ID."
            )
            return

        try:
            student_id = int(student_id)

            confirm = messagebox.askyesno(
                "Confirm Delete",
                "Are you sure you want to delete this student and their enrollment records?"
            )

            if not confirm:
                return

            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute(
                "SELECT student_id FROM students WHERE student_id = :1",
                (student_id,)
            )

            if cursor.fetchone() is None:
                messagebox.showerror("Error", "Student not found!")
                return

            cursor.execute(
                "DELETE FROM enrollments WHERE student_id = :1",
                (student_id,)
            )

            cursor.execute(
                "DELETE FROM students WHERE student_id = :1",
                (student_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Student and enrollment records deleted successfully!"
            )

            id_entry.delete(0, tk.END)

        except ValueError:
            messagebox.showerror(
                "Error",
                "Student ID must be a number."
            )

        except Exception as e:
            if connection:
                connection.rollback()

            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connection:
                connection.close()

    tk.Button(
        form,
        text="DELETE STUDENT",
        bg=DARK,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        relief="flat",
        command=delete_record,
        padx=25,
        pady=12
    ).pack(pady=25)


# SIDEBAR MENU
menu_items = [
    ("Dashboard", show_dashboard),
    ("Add Student", show_add_student),
    ("View Students", show_view_students),
    ("Update Student", show_update_student),
    ("Delete Student", show_delete_student),
    ("Search Student", show_view_students)
]

for item, action in menu_items:
    tk.Button(
        sidebar,
        text=item,
        font=("Arial", 11, "bold"),
        bg=DARK,
        fg=WHITE,
        activebackground=GOLD,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        pady=12,
        width=21,
        command=action
    ).pack(pady=7, padx=12)


tk.Label(
    sidebar,
    text="STUDENT PORTAL",
    font=("Arial", 10, "bold"),
    bg=PINK,
    fg=DARK
).pack(side="bottom", pady=25)


# RUN APPLICATION
show_dashboard()
root.mainloop()
