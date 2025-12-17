import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import sqlite3, os, sys, shutil
from datetime import date

# ================= CONFIG =================

DB = "portal.db"
UPLOAD = "uploads"
os.makedirs(UPLOAD, exist_ok=True)

GRADE_POINTS = {"O":10,"A+":9,"A":8,"B+":7,"B":6,"C":5,"U":0}

# ================= DATABASE =================

def connect():
    return sqlite3.connect(DB)

con = connect()
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS users(
    email TEXT PRIMARY KEY,
    password TEXT,
    role TEXT)""")

cur.execute("""CREATE TABLE IF NOT EXISTS subject(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    semester INTEGER)""")

cur.execute("""CREATE TABLE IF NOT EXISTS notes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    type TEXT,
    filename TEXT,
    subject_id INTEGER)""")

cur.execute("""CREATE TABLE IF NOT EXISTS notice(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    description TEXT,
    date TEXT)""")

cur.execute(
    "INSERT OR IGNORE INTO users VALUES(?,?,?)",
    ("admin@srm.edu","admin123","admin")
)

con.commit()
con.close()

# ================= APP =================

root = tk.Tk()
root.title("SRM Study Portal")
root.geometry("1000x600")
root.configure(bg="#0b0617")

style = ttk.Style()
style.theme_use("clam")

style.configure("TFrame", background="#0b0617")
style.configure("Card.TFrame", background="#1a132b")
style.configure("Title.TLabel", font=("Segoe UI",22,"bold"), foreground="#ff4fd8", background="#0b0617")
style.configure("CardTitle.TLabel", font=("Segoe UI",16,"bold"), foreground="#ff4fd8", background="#1a132b")
style.configure("TLabel", foreground="white", background="#0b0617")
style.configure("Accent.TButton", font=("Segoe UI",11,"bold"), padding=10)

# ================= UTIL =================

def clear():
    for w in root.winfo_children():
        w.destroy()

def open_file(path):
    try:
        if sys.platform.startswith("win"):
            os.startfile(path)
        elif sys.platform == "darwin":
            os.system(f"open '{path}'")
        else:
            os.system(f"xdg-open '{path}'")
    except:
        messagebox.showerror("Error","Cannot open file")

def gradient_button(parent, text, command, width=32):
    btn = tk.Button(
        parent, text=text, command=command,
        bg="#ff00cc", fg="white",
        font=("Segoe UI",11,"bold"),
        activebackground="#6a00ff",
        bd=0, relief="flat", cursor="hand2", width=width
    )
    btn.bind("<Enter>", lambda e: btn.config(bg="#6a00ff"))
    btn.bind("<Leave>", lambda e: btn.config(bg="#ff00cc"))
    return btn

# ================= HOME =================

def home():
    clear()
    card = ttk.Frame(root, style="Card.TFrame", padding=40)
    card.place(relx=0.5, rely=0.5, anchor="center")

    ttk.Label(card, text="SRM Study Portal", style="Title.TLabel").pack(pady=20)

    gradient_button(card,"📘  Study Resources",study_resources).pack(pady=8)
    gradient_button(card,"📊  SGPA / CGPA",calculator).pack(pady=8)
    gradient_button(card,"📢  Notice Board",notice_board).pack(pady=8)
    gradient_button(card,"🔐  Admin Login",login).pack(pady=8)

# ================= STUDY RESOURCES =================

def study_resources():
    clear()
    card = ttk.Frame(root, style="Card.TFrame", padding=30)
    card.place(relx=0.5, rely=0.5, anchor="center")

    ttk.Label(card, text="Select Semester", style="Title.TLabel").pack(pady=15)

    for i in range(1,9):
        gradient_button(card,f"Semester {i}",lambda s=i: subjects(s)).pack(pady=5)

    gradient_button(card,"⬅ Home",home).pack(pady=15)

def subjects(semester):
    clear()
    card = ttk.Frame(root, style="Card.TFrame", padding=30)
    card.place(relx=0.5, rely=0.5, anchor="center")

    ttk.Label(card,text=f"Subjects - Semester {semester}",style="Title.TLabel").pack(pady=10)

    con = connect()
    subs = con.execute(
        "SELECT DISTINCT id,name FROM subject WHERE semester=?",
        (semester,)
    ).fetchall()
    con.close()

    if not subs:
        ttk.Label(card,text="No subjects available").pack(pady=10)

    for s in subs:
        gradient_button(card,s[1],lambda sid=s[0]: view_notes(sid)).pack(pady=4)

    gradient_button(card,"⬅ Back",study_resources).pack(pady=15)

def view_notes(sub_id):
    clear()
    card = ttk.Frame(root, style="Card.TFrame", padding=30)
    card.place(relx=0.5, rely=0.5, anchor="center")

    ttk.Label(card,text="Notes",style="Title.TLabel").pack(pady=10)

    lb = tk.Listbox(card,width=60,height=10)
    lb.pack(pady=10)

    files = {}
    con = connect()
    rows = con.execute(
        "SELECT title,filename FROM notes WHERE subject_id=?",
        (sub_id,)
    ).fetchall()
    con.close()

    for r in rows:
        text = f"📄 {r[0]}"
        lb.insert(tk.END,text)
        files[text] = r[1]

    lb.bind("<Double-1>", lambda e: open_file(os.path.join(UPLOAD,files[lb.get(lb.curselection())])))

    gradient_button(card,"⬅ Back",study_resources).pack(pady=15)

# ================= NOTICE BOARD =================

def notice_board():
    clear()
    card = ttk.Frame(root, style="Card.TFrame", padding=30)
    card.place(relx=0.5, rely=0.5, anchor="center")

    ttk.Label(card,text="Notice Board",style="Title.TLabel").pack(pady=10)

    lb = tk.Listbox(card,width=70,height=12)
    lb.pack(pady=10)

    con = connect()
    for n in con.execute("SELECT title,description,date FROM notice"):
        lb.insert(tk.END,f"{n[0]} ({n[2]}) - {n[1]}")
    con.close()

    gradient_button(card,"⬅ Home",home).pack(pady=15)

# ================= LOGIN =================

def login():
    clear()
    card = ttk.Frame(root, style="Card.TFrame", padding=30)
    card.place(relx=0.5, rely=0.5, anchor="center")

    ttk.Label(card,text="Admin Login",style="Title.TLabel").pack(pady=15)

    email = ttk.Entry(card,width=30)
    email.insert(0,"admin@srm.edu")
    email.pack(pady=5)

    pwd = ttk.Entry(card,show="*",width=30)
    pwd.insert(0,"admin123")
    pwd.pack(pady=5)

    def auth():
        con = connect()
        u = con.execute(
            "SELECT role FROM users WHERE email=? AND password=?",
            (email.get(),pwd.get())
        ).fetchone()
        con.close()
        if u:
            admin_dashboard()
        else:
            messagebox.showerror("Error","Invalid Login")

    gradient_button(card,"Login",auth).pack(pady=10)
    gradient_button(card,"⬅ Home",home).pack()

# ================= ADMIN DASHBOARD =================

def admin_dashboard():
    clear()
    ttk.Label(root,text="Admin Dashboard",style="Title.TLabel").pack(pady=10)

    tabs = ttk.Notebook(root)
    tabs.pack(expand=True,fill="both",padx=40,pady=20)

    notes_tab = ttk.Frame(tabs)
    notice_tab = ttk.Frame(tabs)

    tabs.add(notes_tab,text="Add Notes")
    tabs.add(notice_tab,text="Add Notice")

    # ---- ADD NOTES ----
    title = ttk.Entry(notes_tab); title.pack(pady=5)
    ntype = ttk.Combobox(notes_tab,values=["PYQ","UNIT","STRATEGY"],state="readonly"); ntype.current(0); ntype.pack(pady=5)
    subject = ttk.Entry(notes_tab); subject.pack(pady=5)
    sem = ttk.Combobox(notes_tab,values=[f"Semester {i}" for i in range(1,9)],state="readonly"); sem.current(0); sem.pack(pady=5)

    file_lbl = ttk.Label(notes_tab,text="No file selected"); file_lbl.pack()

    def pick():
        p = filedialog.askopenfilename()
        if p:
            notes_tab.file = p
            file_lbl.config(text=os.path.basename(p))

    def add_note():
        if not hasattr(notes_tab,"file"):
            messagebox.showerror("Error","Choose file")
            return
        fname = os.path.basename(notes_tab.file)
        shutil.copy(notes_tab.file, os.path.join(UPLOAD,fname))

        semester = int(sem.get().split()[-1])
        con = connect(); cur = con.cursor()

        s = cur.execute(
            "SELECT id FROM subject WHERE name=? AND semester=?",
            (subject.get(),semester)
        ).fetchone()

        if not s:
            cur.execute("INSERT INTO subject(name,semester) VALUES(?,?)",(subject.get(),semester))
            con.commit()
            s = cur.execute("SELECT id FROM subject WHERE name=? AND semester=?",(subject.get(),semester)).fetchone()

        cur.execute("INSERT INTO notes(title,type,filename,subject_id) VALUES(?,?,?,?)",
                    (title.get(),ntype.get(),fname,s[0]))
        con.commit(); con.close()

        messagebox.showinfo("Success","Note Uploaded")

    ttk.Button(notes_tab,text="Choose File",command=pick).pack(pady=3)
    ttk.Button(notes_tab,text="Upload Note",command=add_note).pack(pady=8)

    # ---- NOTICE ----
    nt = ttk.Entry(notice_tab); nt.pack(pady=5)
    nd = ttk.Entry(notice_tab); nd.pack(pady=5)

    def add_notice():
        con = connect()
        con.execute("INSERT INTO notice VALUES(NULL,?,?,?)",(nt.get(),nd.get(),str(date.today())))
        con.commit(); con.close()
        messagebox.showinfo("Success","Notice Added")

    ttk.Button(notice_tab,text="Add Notice",command=add_notice).pack(pady=10)

    ttk.Button(root,text="Logout",command=home).pack(pady=10)

# ================= SGPA / CGPA =================

def calculator():
    clear()
    tabs = ttk.Notebook(root)
    tabs.pack(expand=True,fill="both",padx=40,pady=20)

    sg_tab = ttk.Frame(tabs)
    cg_tab = ttk.Frame(tabs)

    tabs.add(sg_tab,text="SGPA")
    tabs.add(cg_tab,text="CGPA")

    sg_rows = []
    def add_sg():
        row = ttk.Frame(sg_tab); row.pack(pady=3)
        c = ttk.Entry(row,width=10); c.pack(side="left",padx=5)
        g = ttk.Combobox(row,values=list(GRADE_POINTS.keys()),state="readonly",width=8); g.current(0); g.pack(side="left",padx=5)
        ttk.Button(row,text="X",command=lambda:(sg_rows.remove((c,g)),row.destroy())).pack(side="left")
        sg_rows.append((c,g))

    def calc_sg():
        t=s=0
        for c,g in sg_rows:
            t+=float(c.get())*GRADE_POINTS[g.get()]
            s+=float(c.get())
        messagebox.showinfo("SGPA",round(t/s,2))

    ttk.Button(sg_tab,text="+ Add Course",command=add_sg).pack(pady=5)
    ttk.Button(sg_tab,text="Calculate SGPA",command=calc_sg).pack(pady=5)
    add_sg()

    cg_rows = []
    def add_cg():
        row = ttk.Frame(cg_tab); row.pack(pady=3)
        g = ttk.Entry(row,width=10); g.pack(side="left",padx=5)
        c = ttk.Entry(row,width=10); c.pack(side="left",padx=5)
        ttk.Button(row,text="X",command=lambda:(cg_rows.remove((g,c)),row.destroy())).pack(side="left")
        cg_rows.append((g,c))

    def calc_cg():
        t=s=0
        for g,c in cg_rows:
            t+=float(c.get())*float(g.get())
            s+=float(c.get())
        messagebox.showinfo("CGPA",round(t/s,2))

    ttk.Button(cg_tab,text="+ Add Semester",command=add_cg).pack(pady=5)
    ttk.Button(cg_tab,text="Calculate CGPA",command=calc_cg).pack(pady=5)
    add_cg()

    ttk.Button(root,text="⬅ Home",command=home).pack(pady=10)

# ================= START =================

home()
root.mainloop()
