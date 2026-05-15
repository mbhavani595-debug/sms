import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- Database ----------------
conn = sqlite3.connect("ECE_students.db")
cursor = conn.cursor()

# ---------------- Students Table ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (

    reg_no INTEGER PRIMARY KEY,

    name TEXT,

    mobile INTEGER,

    father_name TEXT,

    father_mobile INTEGER,

    mother_name TEXT,

    mother_mobile INTEGER,

    address TEXT,

    pincode INTEGER,

    district TEXT,

    state TEXT,

    hosteller_dayscholar TEXT,

    blood_group TEXT,

    degree TEXT,

    branch TEXT,

    year INTEGER,

    sslc REAL,

    hsc REAL,

    dob TEXT,

    current_cgpa REAL,

    current_sem INTEGER,

    arrears INTEGER
)
""")

# ---------------- Audit Table ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS audit_log (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_email TEXT,

    action TEXT,

    target_reg_no TEXT,

    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

# ---------------- Helpers ----------------
def show_message(title, msg):

    messagebox.showinfo(title, msg)

# ---------------- Faculty Check ----------------
def is_faculty(email):

    """
    Faculty:
    Must contain both letters and digits before @

    Student:
    Contains only digits before @
    """

    local = email.split("@")[0]

    has_digit = any(c.isdigit() for c in local)

    has_alpha = any(c.isalpha() for c in local)

    return has_digit and has_alpha

# ---------------- Audit Log ----------------
def log_action(user_email, action, reg_no):

    cursor.execute(
        "INSERT INTO audit_log (user_email, action, target_reg_no) VALUES (?, ?, ?)",
        (user_email, action, reg_no)
    )

    conn.commit()

BUTTON_WIDTH = 20

# ---------------- Root Window ----------------
root = tk.Tk()

root.title("Student Database")

root.geometry("1400x800")

root.configure(bg="#1c1c1c")

# ---------------- Styling ----------------
style = ttk.Style()

style.theme_use("clam")

style.configure(
    "TButton",
    font=("Helvetica", 12),
    padding=6,
    foreground="#ffffff",
    background="#4a4a4a"
)

style.map(
    "TButton",
    background=[("active", "#6e6e6e")]
)

style.configure(
    "Treeview.Heading",
    font=("Helvetica", 11, "bold"),
    background="#4a4a4a",
    foreground="#ffffff"
)

style.configure(
    "Treeview",
    font=("Helvetica", 10),
    rowheight=25
)

# ---------------- Login ----------------
def login():

    login_win = tk.Toplevel(root)

    login_win.title("Login")

    login_win.configure(bg="#1c1c1c")

    tk.Label(
        login_win,
        text="Email:",
        bg="#1c1c1c",
        fg="white"
    ).grid(row=0, column=0, padx=10, pady=5)

    email_entry = tk.Entry(login_win, width=40)

    email_entry.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(
        login_win,
        text="Password:",
        bg="#1c1c1c",
        fg="white"
    ).grid(row=1, column=0, padx=10, pady=5)

    password_entry = tk.Entry(
        login_win,
        width=40,
        show="*"
    )

    password_entry.grid(row=1, column=1, padx=10, pady=5)

    def check_login():

        email = email_entry.get().strip()

        password = password_entry.get().strip()

        if not email.endswith("@klu.ac.in"):

            show_message(
                "Error",
                "Use KLU email only!"
            )

            return

        if password != "KLU@123":

            show_message(
                "Error",
                "Invalid password!"
            )

            return

        login_win.destroy()

        main_menu(email)

    ttk.Button(
        login_win,
        text="Login",
        width=BUTTON_WIDTH,
        command=check_login
    ).grid(row=2, column=0, columnspan=2, pady=10)

# ---------------- Main Menu ----------------
def main_menu(user_email):

    root.withdraw()

    menu_win = tk.Toplevel()

    menu_win.title("Dashboard")

    menu_win.geometry("400x650")

    menu_win.configure(bg="#1c1c1c")

    tk.Label(
        menu_win,
        text=f"Welcome, {user_email}",
        font=("Helvetica", 14),
        fg="white",
        bg="#1c1c1c"
    ).pack(pady=20)

    buttons = [

        ("Add Student", lambda: add_student(user_email)),

        ("Update Student", lambda: update_student(user_email)),

        ("Find Student", lambda: find_student(user_email)),

        ("Filter Students", lambda: filter_students(user_email)),

        ("List All Students", lambda: list_all_students(user_email)),

        ("Delete Student", lambda: delete_student(user_email)),

        ("Exit", menu_win.destroy)
    ]

    for text, command in buttons:

        ttk.Button(
            menu_win,
            text=text,
            width=BUTTON_WIDTH,
            command=command
        ).pack(pady=5)

# ---------------- Add Student ----------------
def add_student(user_email):

    add_win = tk.Toplevel()

    add_win.title("Add Student")

    add_win.configure(bg="#1c1c1c")

    entries = {}

    # ---------------- Personal Details ----------------
    tk.Label(
        add_win,
        text="Personal Details",
        font=("Arial", 12, "bold"),
        bg="#1c1c1c",
        fg="white"
    ).grid(row=0, column=0, columnspan=8, pady=10)

    labels1 = [
        "Reg No",
        "Name",
        "DOB (YYYY-MM-DD)",
        "Blood Group"
    ]

    for i, text in enumerate(labels1):

        tk.Label(
            add_win,
            text=text,
            bg="#1c1c1c",
            fg="white"
        ).grid(
            row=1,
            column=2*i,
            padx=5,
            pady=5,
            sticky="w"
        )

        e = tk.Entry(add_win, width=20)

        e.grid(
            row=1,
            column=2*i+1,
            padx=5,
            pady=5
        )

        entries[text] = e

    labels2 = [
        "Mobile",
        "Address",
        "Hosteller/Dayscholar"
    ]

    for i, text in enumerate(labels2):

        tk.Label(
            add_win,
            text=text,
            bg="#1c1c1c",
            fg="white"
        ).grid(
            row=2,
            column=2*i,
            padx=5,
            pady=5,
            sticky="w"
        )

        e = tk.Entry(add_win, width=20)

        e.grid(
            row=2,
            column=2*i+1,
            padx=5,
            pady=5
        )

        entries[text] = e

    labels3 = [
        "Father Name",
        "Father Mobile"
    ]

    for i, text in enumerate(labels3):

        tk.Label(
            add_win,
            text=text,
            bg="#1c1c1c",
            fg="white"
        ).grid(
            row=3,
            column=2*i,
            padx=5,
            pady=5,
            sticky="w"
        )

        e = tk.Entry(add_win, width=20)

        e.grid(
            row=3,
            column=2*i+1,
            padx=5,
            pady=5
        )

        entries[text] = e
    labels4 = [
        "Mother Name",
        "Mother Mobile"
    ]

    for i, text in enumerate(labels4):

        tk.Label(
            add_win,
            text=text,
            bg="#1c1c1c",
            fg="white"
        ).grid(
            row=4,
            column=2*i,
            padx=5,
            pady=5,
            sticky="w"
        )

        e = tk.Entry(add_win, width=20)

        e.grid(
            row=4,
            column=2*i+1,
            padx=5,
            pady=5
        )

        entries[text] = e

    labels5 = [
        "District",
        "Pincode",
        "State"
    ]

    for i, text in enumerate(labels5):

        tk.Label(
            add_win,
            text=text,
            bg="#1c1c1c",
            fg="white"
        ).grid(
            row=5,
            column=2*i,
            padx=5,
            pady=5,
            sticky="w"
        )

        e = tk.Entry(add_win, width=20)

        e.grid(
            row=5,
            column=2*i+1,
            padx=5,
            pady=5
        )

        entries[text] = e

    # ---------------- Education Details ----------------
    tk.Label(
        add_win,
        text="Education Details",
        font=("Arial", 12, "bold"),
        bg="#1c1c1c",
        fg="white"
    ).grid(row=6, column=0, columnspan=8, pady=10)

    labels6 = [
        "Year",
        "Degree",
        "Branch",
        "Current Semester"
    ]

    for i, text in enumerate(labels6):

        tk.Label(
            add_win,
            text=text,
            bg="#1c1c1c",
            fg="white"
        ).grid(
            row=7,
            column=2*i,
            padx=5,
            pady=5,
            sticky="w"
        )

        e = tk.Entry(add_win, width=20)

        e.grid(
            row=7,
            column=2*i+1,
            padx=5,
            pady=5
        )

        entries[text] = e

    labels7 = [
        "SSLC %",
        "HSC %",
        "Current CGPA",
        "Arrears"
    ]

    for i, text in enumerate(labels7):

        tk.Label(
            add_win,
            text=text,
            bg="#1c1c1c",
            fg="white"
        ).grid(
            row=8,
            column=2*i,
            padx=5,
            pady=5,
            sticky="w"
        )

        e = tk.Entry(add_win, width=20)

        e.grid(
            row=8,
            column=2*i+1,
            padx=5,
            pady=5
        )

        entries[text] = e

    # ---------------- Save Student ----------------
    def save_student():

        try:

            vals = []

            field_order = [

                "Reg No",

                "Name",

                "Mobile",

                "Father Name",

                "Father Mobile",

                "Mother Name",

                "Mother Mobile",

                "Address",

                "Pincode",

                "District",

                "State",

                "Hosteller/Dayscholar",

                "Blood Group",

                "Degree",

                "Branch",

                "Year",

                "SSLC %",

                "HSC %",

                "DOB (YYYY-MM-DD)",

                "Current CGPA",

                "Current Semester",

                "Arrears"
            ]

            for key in field_order:

                val = entries[key].get().strip()

                # INTEGER FIELDS
                if key in [
                    "Reg No",
                    "Mobile",
                    "Father Mobile",
                    "Mother Mobile",
                    "Pincode",
                    "Year",
                    "Current Semester",
                    "Arrears"
                ]:

                    try:
                        val = int(val)

                    except:
                        val = 0

                # FLOAT FIELDS
                elif key in [
                    "SSLC %",
                    "HSC %",
                    "Current CGPA"
                ]:

                    try:
                        val = float(val)

                    except:
                        val = 0.0

                # TEXT FIELDS
                else:

                    val = val.upper()

                vals.append(val)

            cursor.execute(
                """
                INSERT INTO students
                VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """,
                tuple(vals)
            )

            conn.commit()

            log_action(
                user_email,
                "Add",
                vals[0]
            )

            show_message(
                "Success",
                "Student added successfully!"
            )

            add_win.destroy()

        except Exception as e:

            show_message(
                "Error",
                str(e)
            )

    ttk.Button(
        add_win,
        text="Save",
        width=BUTTON_WIDTH,
        command=save_student
    ).grid(
        row=9,
        column=1,
        pady=15
    )

    ttk.Button(
        add_win,
        text="Back",
        width=BUTTON_WIDTH,
        command=add_win.destroy
    ).grid(
        row=9,
        column=2,
        pady=15
    )

# ---------------- Update Student ----------------
def update_student(user_email):

    # Faculty check
    if not is_faculty(user_email):

        show_message(
            "Access Denied",
            "Only faculty can update student details!"
        )

        return

    upd_win = tk.Toplevel()

    upd_win.title("Update Student")

    upd_win.configure(bg="#1c1c1c")

    entries = {}

    tk.Label(
        upd_win,
        text="Enter Register Number:",
        bg="#1c1c1c",
        fg="white"
    ).grid(
        row=0,
        column=0,
        padx=10,
        pady=5
    )

    reg_entry = tk.Entry(upd_win, width=30)

    reg_entry.grid(
        row=0,
        column=1,
        padx=10,
        pady=5
    )

    form_frame = tk.Frame(
        upd_win,
        bg="#1c1c1c"
    )

    form_frame.grid(
        row=1,
        column=0,
        columnspan=4,
        padx=10,
        pady=10
    )

    def load_student():

        reg_no = reg_entry.get().strip()

        try:

            reg_no_int = int(reg_no)

        except:

            show_message(
                "Error",
                "Register number must be integer!"
            )

            return

        cursor.execute(
            "SELECT * FROM students WHERE reg_no=?",
            (reg_no_int,)
        )

        student = cursor.fetchone()

        if not student:

            show_message(
                "Error",
                "Register number not found!"
            )

            return

        columns = [desc[0] for desc in cursor.description]

        student_dict = dict(zip(columns, student))

        for widget in form_frame.winfo_children():

            widget.destroy()

        entries.clear()
        row_num = 0

        for col, value in student_dict.items():

            tk.Label(
                form_frame,
                text=col.replace("_", " ").title(),
                bg="#1c1c1c",
                fg="white"
            ).grid(
                row=row_num,
                column=0,
                padx=10,
                pady=5,
                sticky="w"
            )

            e = tk.Entry(form_frame, width=40)

            e.grid(
                row=row_num,
                column=1,
                padx=10,
                pady=5
            )

            e.insert(0, str(value))

            # Disable reg_no editing
            if col == "reg_no":

                e.config(state="disabled")

            entries[col] = e

            row_num += 1

        def save_update():

            try:

                values = {}

                for col, widget in entries.items():

                    value = widget.get().strip()

                    # INTEGER FIELDS
                    if col in [
                        "mobile",
                        "father_mobile",
                        "mother_mobile",
                        "pincode",
                        "year",
                        "current_sem",
                        "arrears"
                    ]:

                        try:
                            value = int(value)

                        except:
                            value = 0

                    # FLOAT FIELDS
                    elif col in [
                        "sslc",
                        "hsc",
                        "current_cgpa"
                    ]:

                        try:
                            value = float(value)

                        except:
                            value = 0.0

                    else:

                        value = value.upper()

                    values[col] = value

                values["reg_no"] = reg_no_int

                cursor.execute(
                    """
                    UPDATE students
                    SET

                        name=:name,

                        mobile=:mobile,

                        father_name=:father_name,

                        father_mobile=:father_mobile,

                        mother_name=:mother_name,

                        mother_mobile=:mother_mobile,

                        address=:address,

                        pincode=:pincode,

                        district=:district,

                        state=:state,

                        hosteller_dayscholar=:hosteller_dayscholar,

                        blood_group=:blood_group,

                        degree=:degree,

                        branch=:branch,

                        year=:year,

                        sslc=:sslc,

                        hsc=:hsc,

                        dob=:dob,

                        current_cgpa=:current_cgpa,

                        current_sem=:current_sem,

                        arrears=:arrears

                    WHERE reg_no=:reg_no
                    """,
                    values
                )

                conn.commit()

                log_action(
                    user_email,
                    "Update",
                    reg_no_int
                )

                show_message(
                    "Success",
                    "Student updated successfully!"
                )

                upd_win.destroy()

            except Exception as e:

                show_message(
                    "Error",
                    str(e)
                )

        ttk.Button(
            form_frame,
            text="Update",
            width=BUTTON_WIDTH,
            command=save_update
        ).grid(
            row=row_num,
            column=0,
            pady=10
        )

        ttk.Button(
            form_frame,
            text="Back",
            width=BUTTON_WIDTH,
            command=upd_win.destroy
        ).grid(
            row=row_num,
            column=1,
            pady=10
        )

    ttk.Button(
        upd_win,
        text="Load",
        width=BUTTON_WIDTH,
        command=load_student
    ).grid(
        row=0,
        column=2,
        padx=5,
        pady=5
    )

# ---------------- Find Student ----------------
def find_student(user_email):

    f_win = tk.Toplevel()

    f_win.title("Find Student")

    f_win.geometry("1400x500")

    f_win.configure(bg="#1c1c1c")

    tk.Label(
        f_win,
        text="Enter Register Number:",
        bg="#1c1c1c",
        fg="white"
    ).pack(pady=5)

    reg_entry = tk.Entry(f_win, width=30)

    reg_entry.pack(pady=5)

    cols = [
        "Reg No",
        "Name",
        "Mobile",
        "Father Name",
        "Father Mobile",
        "Mother Name",
        "Mother Mobile",
        "Address",
        "Pincode",
        "District",
        "State",
        "Hosteller/Dayscholar",
        "Blood Group",
        "Degree",
        "Branch",
        "Year",
        "SSLC %",
        "HSC %",
        "DOB",
        "Current CGPA",
        "Current Sem",
        "Arrears"
    ]

    tree_frame = tk.Frame(f_win, bg="#1c1c1c")

    tree_frame.pack(fill="both", expand=True)

    tree_scroll_y = tk.Scrollbar(
        tree_frame,
        orient=tk.VERTICAL
    )

    tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

    tree_scroll_x = tk.Scrollbar(
        tree_frame,
        orient=tk.HORIZONTAL
    )

    tree_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

    tree = ttk.Treeview(
        tree_frame,
        columns=cols,
        yscrollcommand=tree_scroll_y.set,
        xscrollcommand=tree_scroll_x.set
    )

    tree.pack(fill="both", expand=True)

    tree_scroll_y.config(command=tree.yview)

    tree_scroll_x.config(command=tree.xview)

    tree.column("#0", width=0, stretch=tk.NO)

    for c in cols:

        tree.heading(c, text=c)

        tree.column(c, width=120)

    def search():

        try:

            reg_no = int(reg_entry.get().strip())

        except:

            show_message(
                "Error",
                "Register number must be integer!"
            )

            return

        cursor.execute(
            "SELECT * FROM students WHERE reg_no=?",
            (reg_no,)
        )

        row = cursor.fetchone()

        for item in tree.get_children():

            tree.delete(item)

        if not row:

            show_message(
                "Not Found",
                "No student found!"
            )

            return

        tree.insert("", tk.END, values=row)

    ttk.Button(
        f_win,
        text="Search",
        width=BUTTON_WIDTH,
        command=search
    ).pack(pady=5)

    ttk.Button(
        f_win,
        text="Back",
        width=BUTTON_WIDTH,
        command=f_win.destroy
    ).pack(pady=5)

# ---------------- Filter Students ----------------
def filter_students(user_email):

    f_win = tk.Toplevel()

    f_win.title("Filter Students")

    f_win.geometry("1400x500")

    f_win.configure(bg="#1c1c1c")

    cols_filter = [
        "pincode",
        "district",
        "state",
        "hosteller_dayscholar",
        "blood_group",
        "degree",
        "branch",
        "year",
        "sslc",
        "hsc",
        "dob",
        "current_cgpa",
        "current_sem",
        "arrears"
    ]

    tk.Label(
        f_win,
        text="Filter By",
        bg="#1c1c1c",
        fg="white"
    ).pack(pady=5)

    col_var = tk.StringVar()

    col_var.set(cols_filter[0])

    filter_box = ttk.Combobox(
        f_win,
        textvariable=col_var,
        values=cols_filter,
        width=30
    )

    filter_box.pack(pady=5)

    tk.Label(
        f_win,
        text="Enter Value or Range",
        bg="#1c1c1c",
        fg="white"
    ).pack(pady=5)

    val_entry = tk.Entry(f_win, width=30)

    val_entry.pack(pady=5)

    cols = [
        "Reg No",
        "Name",
        "Mobile",
        "Father Name",
        "Father Mobile",
        "Mother Name",
        "Mother Mobile",
        "Address",
        "Pincode",
        "District",
        "State",
        "Hosteller/Dayscholar",
        "Blood Group",
        "Degree",
        "Branch",
        "Year",
        "SSLC %",
        "HSC %",
        "DOB",
        "Current CGPA",
        "Current Sem",
        "Arrears"
    ]

    tree_frame = tk.Frame(f_win, bg="#1c1c1c")

    tree_frame.pack(fill="both", expand=True)

    tree_scroll_y = tk.Scrollbar(
        tree_frame,
        orient=tk.VERTICAL
    )

    tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

    tree_scroll_x = tk.Scrollbar(
        tree_frame,
        orient=tk.HORIZONTAL
    )

    tree_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

    tree = ttk.Treeview(
        tree_frame,
        columns=cols,
        yscrollcommand=tree_scroll_y.set,
        xscrollcommand=tree_scroll_x.set
    )

    tree.pack(fill="both", expand=True)

    tree_scroll_y.config(command=tree.yview)

    tree_scroll_x.config(command=tree.xview)

    tree.column("#0", width=0, stretch=tk.NO)

    for c in cols:

        tree.heading(c, text=c)

        tree.column(c, width=120)

    def load_all():

        for item in tree.get_children():

            tree.delete(item)

        cursor.execute(
            "SELECT * FROM students ORDER BY reg_no ASC"
        )

        rows = cursor.fetchall()

        for row in rows:

            tree.insert("", tk.END, values=row)

    load_all()

    def apply_filter():

        col = col_var.get()

        val = val_entry.get().strip()

        query = "SELECT * FROM students WHERE "

        params = ()

        try:

            if col in [
                "year",
                "current_sem",
                "arrears",
                "pincode"
            ]:

                if "-" in val:

                    f, t = map(int, val.split("-"))

                    query += f"{col} BETWEEN ? AND ?"

                    params = (f, t)

                else:

                    query += f"{col}=?"

                    params = (int(val),)

            elif col in [
                "sslc",
                "hsc",
                "current_cgpa"
            ]:

                if "-" in val:

                    f, t = map(float, val.split("-"))

                    query += f"{col} BETWEEN ? AND ?"

                    params = (f, t)

                else:

                    query += f"{col}=?"

                    params = (float(val),)

            else:

                query += f"{col} LIKE ?"

                params = (f"%{val.upper()}%",)

            cursor.execute(query, params)

            rows = cursor.fetchall()

            for item in tree.get_children():

                tree.delete(item)

            if not rows:

                show_message(
                    "No Records",
                    "No matching records found!"
                )

                return

            for row in rows:

                tree.insert("", tk.END, values=row)

        except Exception as e:

            show_message(
                "Error",
                str(e)
            )

    ttk.Button(
        f_win,
        text="Apply Filter",
        width=BUTTON_WIDTH,
        command=apply_filter
    ).pack(pady=5)

    ttk.Button(
        f_win,
        text="Show All",
        width=BUTTON_WIDTH,
        command=load_all
    ).pack(pady=5)

    ttk.Button(
        f_win,
        text="Back",
        width=BUTTON_WIDTH,
        command=f_win.destroy
    ).pack(pady=5)

# ---------------- Delete Student ----------------
def delete_student(user_email):

    # Faculty Check
    if not is_faculty(user_email):

        show_message(
            "Access Denied",
            "Only faculty can delete students!"
        )

        return

    del_win = tk.Toplevel()

    del_win.title("Delete Student")

    del_win.configure(bg="#1c1c1c")

    tk.Label(
        del_win,
        text="Enter Register Number:",
        bg="#1c1c1c",
        fg="white"
    ).pack(pady=5)

    reg_entry = tk.Entry(del_win, width=30)

    reg_entry.pack(pady=5)

    def delete():

        try:

            reg_no = int(reg_entry.get().strip())

        except:

            show_message(
                "Error",
                "Register number must be integer!"
            )

            return

        cursor.execute(
            "SELECT * FROM students WHERE reg_no=?",
            (reg_no,)
        )

        student = cursor.fetchone()

        if not student:

            show_message(
                "Error",
                "Student not found!"
            )

            return

        confirm = messagebox.askyesno(
            "Confirm",
            f"Delete student {student[1]}?"
        )

        if confirm:

            cursor.execute(
                "DELETE FROM students WHERE reg_no=?",
                (reg_no,)
            )

            conn.commit()

            log_action(
                user_email,
                "Delete",
                reg_no
            )

            show_message(
                "Deleted",
                "Student deleted successfully!"
            )

            del_win.destroy()

    ttk.Button(
        del_win,
        text="Delete",
        width=BUTTON_WIDTH,
        command=delete
    ).pack(pady=5)

    ttk.Button(
        del_win,
        text="Back",
        width=BUTTON_WIDTH,
        command=del_win.destroy
    ).pack(pady=5)

# ---------------- List All Students ----------------
def list_all_students(user_email):

    list_win = tk.Toplevel()

    list_win.title("All Students")

    list_win.geometry("1400x500")

    list_win.configure(bg="#1c1c1c")

    cols = [
        "Reg No",
        "Name",
        "Mobile",
        "Father Name",
        "Father Mobile",
        "Mother Name",
        "Mother Mobile",
        "Address",
        "Pincode",
        "District",
        "State",
        "Hosteller/Dayscholar",
        "Blood Group",
        "Degree",
        "Branch",
        "Year",
        "SSLC %",
        "HSC %",
        "DOB",
        "Current CGPA",
        "Current Sem",
        "Arrears"
    ]

    tree_frame = tk.Frame(list_win, bg="#1c1c1c")

    tree_frame.pack(fill="both", expand=True)

    tree_scroll_y = tk.Scrollbar(
        tree_frame,
        orient=tk.VERTICAL
    )

    tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

    tree_scroll_x = tk.Scrollbar(
        tree_frame,
        orient=tk.HORIZONTAL
    )

    tree_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

    tree = ttk.Treeview(
        tree_frame,
        columns=cols,
        yscrollcommand=tree_scroll_y.set,
        xscrollcommand=tree_scroll_x.set
    )

    tree.pack(fill="both", expand=True)

    tree_scroll_y.config(command=tree.yview)

    tree_scroll_x.config(command=tree.xview)

    tree.column("#0", width=0, stretch=tk.NO)

    for c in cols:

        tree.heading(c, text=c)

        tree.column(c, width=120)

    cursor.execute(
        "SELECT * FROM students ORDER BY reg_no ASC"
    )

    rows = cursor.fetchall()

    for row in rows:

        tree.insert("", tk.END, values=row)

    ttk.Button(
        list_win,
        text="Back",
        width=BUTTON_WIDTH,
        command=list_win.destroy
    ).pack(pady=10)

# ---------------- Run App ----------------
login()

root.mainloop()

conn.close()
