import tkinter as tk
from tkinter import ttk, messagebox
import os
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

# ─────────────────────────────────────────
#  Data Store
# ─────────────────────────────────────────
students = {}

# ─────────────────────────────────────────
#  Helper Functions (original logic)
# ─────────────────────────────────────────
def calc_grade(score):
    if score >= 90: return "A"
    elif score >= 75: return "B"
    elif score >= 60: return "C"
    elif score >= 40: return "D"
    else: return "F"

GRADE_COLORS = {"A": "#27500A", "B": "#0C447C", "C": "#633806", "D": "#712B13", "F": "#791F1F"}
GRADE_BG     = {"A": "#EAF3DE", "B": "#E6F1FB", "C": "#FAEEDA", "D": "#FAECE7", "F": "#FCEBEB"}

# ─────────────────────────────────────────
#  Main Application
# ─────────────────────────────────────────
class SmartCampusApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Smart Campus Management System")
        self.geometry("950x620")
        self.resizable(True, True)
        self.configure(bg="#F4F4F0")
        self.style = ttk.Style(self)
        self._setup_styles()
        self._build_ui()
        self.switch_tab("register")

    # ── Styles ──────────────────────────────
    def _setup_styles(self):
        self.style.theme_use("clam")
        self.style.configure("Sidebar.TFrame",    background="#F0F0EC")
        self.style.configure("Main.TFrame",       background="#FFFFFF")
        self.style.configure("Card.TFrame",       background="#FFFFFF", relief="flat")
        self.style.configure("SideBtn.TButton",
            background="#F0F0EC", foreground="#555555",
            font=("Helvetica", 11), anchor="w", padding=(14, 9),
            borderwidth=0, relief="flat")
        self.style.map("SideBtn.TButton",
            background=[("active", "#FFFFFF"), ("pressed", "#FFFFFF")],
            foreground=[("active", "#111111")])
        self.style.configure("Active.TButton",
            background="#FFFFFF", foreground="#111111",
            font=("Helvetica", 11, "bold"), anchor="w", padding=(14, 9),
            borderwidth=0, relief="flat")
        self.style.configure("Primary.TButton",
            background="#185FA5", foreground="#E6F1FB",
            font=("Helvetica", 10, "bold"), padding=(12, 7),
            borderwidth=0, relief="flat")
        self.style.map("Primary.TButton",
            background=[("active", "#0C447C"), ("pressed", "#0A3A6B")])
        self.style.configure("TEntry",
            fieldbackground="#FFFFFF", background="#FFFFFF",
            font=("Helvetica", 11), padding=6)
        self.style.configure("TCombobox",
            fieldbackground="#FFFFFF", font=("Helvetica", 11))
        self.style.configure("Heading.TLabel",
            background="#FFFFFF", foreground="#111111",
            font=("Helvetica", 14, "bold"))
        self.style.configure("Label.TLabel",
            background="#FFFFFF", foreground="#555555",
            font=("Helvetica", 10))
        self.style.configure("Value.TLabel",
            background="#FFFFFF", foreground="#111111",
            font=("Helvetica", 11))
        self.style.configure("Stat.TLabel",
            background="#FFFFFF", foreground="#111111",
            font=("Helvetica", 16, "bold"))
        self.style.configure("StatSub.TLabel",
            background="#FFFFFF", foreground="#888888",
            font=("Helvetica", 9))
        self.style.configure("Treeview",
            font=("Helvetica", 10), rowheight=30,
            background="#FFFFFF", fieldbackground="#FFFFFF")
        self.style.configure("Treeview.Heading",
            font=("Helvetica", 10, "bold"), background="#F4F4F0", foreground="#555555")
        self.style.map("Treeview", background=[("selected", "#E6F1FB")])

    # ── UI Layout ───────────────────────────
    def _build_ui(self):
        # Root container
        root_frame = tk.Frame(self, bg="#F4F4F0")
        root_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Sidebar
        self.sidebar = tk.Frame(root_frame, bg="#F0F0EC", width=200)
        self.sidebar.pack(side="left", fill="y", padx=(0, 8))
        self.sidebar.pack_propagate(False)

        # Logo area
        logo_frame = tk.Frame(self.sidebar, bg="#F0F0EC")
        logo_frame.pack(fill="x", padx=12, pady=(14, 8))
        tk.Label(logo_frame, text="🏛  Smart Campus",
                 bg="#F0F0EC", fg="#111111",
                 font=("Helvetica", 12, "bold")).pack(anchor="w")
        tk.Label(logo_frame, text="Management System",
                 bg="#F0F0EC", fg="#888888",
                 font=("Helvetica", 9)).pack(anchor="w")
        tk.Frame(self.sidebar, bg="#E0E0DC", height=1).pack(fill="x", pady=(4, 4))

        # Nav buttons
        tabs = [
            ("register",  "👤  Registration"),
            ("enroll",    "📚  Course Enrollment"),
            ("records",   "📋  Student Records"),
            ("search",    "🔍  Sort & Search"),
            ("fee",       "💳  Fee Calculation"),
            ("file",      "📄  File Export"),
            ("dir",       "📁  Directory Scan"),
            ("charts",    "📊  Comparison Charts"),
        ]
        self.nav_buttons = {}
        for key, label in tabs:
            btn = tk.Button(self.sidebar, text=label,
                            bg="#E0E02E", fg="#555555",
                            font=("Helvetica", 10), anchor="w",
                            relief="flat", bd=0, padx=14, pady=8,
                            cursor="hand2",
                            command=lambda k=key: self.switch_tab(k))
            btn.pack(fill="x")
            self.nav_buttons[key] = btn

        # Stats bar
        tk.Frame(self.sidebar, bg="#E0E0DC", height=1).pack(fill="x", pady=(8, 0))
        stats_frame = tk.Frame(self.sidebar, bg="#F0F0EC")
        stats_frame.pack(fill="x", padx=10, pady=8)

        p1 = tk.Frame(stats_frame, bg="#FFFFFF", bd=0, relief="flat")
        p1.pack(side="left", expand=True, fill="both", padx=(0, 4), pady=2)
        self.lbl_total = tk.Label(p1, text="0", bg="#FFFFFF", fg="#111111",
                                  font=("Helvetica", 16, "bold"))
        self.lbl_total.pack()
        tk.Label(p1, text="Students", bg="#FFFFFF", fg="#888888",
                 font=("Helvetica", 8)).pack()

        p2 = tk.Frame(stats_frame, bg="#FFFFFF", bd=0, relief="flat")
        p2.pack(side="left", expand=True, fill="both", padx=(4, 0), pady=2)
        self.lbl_avg = tk.Label(p2, text="—", bg="#FFFFFF", fg="#111111",
                                font=("Helvetica", 16, "bold"))
        self.lbl_avg.pack()
        tk.Label(p2, text="Avg Score", bg="#FFFFFF", fg="#888888",
                 font=("Helvetica", 8)).pack()

        # Main panel area
        main_frame = tk.Frame(root_frame, bg="#FFFFFF",
                              highlightbackground="#E0E0DC", highlightthickness=1)
        main_frame.pack(side="left", fill="both", expand=True)

        # Top bar
        self.topbar = tk.Frame(main_frame, bg="#FFFFFF", height=44)
        self.topbar.pack(fill="x")
        self.topbar.pack_propagate(False)
        tk.Frame(self.topbar, bg="#E0E0DC", height=1).place(relx=0, rely=1.0, relwidth=1.0, anchor="sw")
        self.page_title_lbl = tk.Label(self.topbar, text="", bg="#FFFFFF", fg="#111111",
                                       font=("Helvetica", 13, "bold"))
        self.page_title_lbl.pack(side="left", padx=16, pady=10)

        # Panel container
        self.panel_frame = tk.Frame(main_frame, bg="#FFFFFF")
        self.panel_frame.pack(fill="both", expand=True, padx=16, pady=12)

        # Build all panels
        self.panels = {}
        self.panels["register"] = self._panel_register()
        self.panels["enroll"]   = self._panel_enroll()
        self.panels["records"]  = self._panel_records()
        self.panels["search"]   = self._panel_search()
        self.panels["fee"]      = self._panel_fee()
        self.panels["file"]     = self._panel_file()
        self.panels["dir"]      = self._panel_dir()
        self.panels["charts"]   = self._panel_charts()

    # ── Tab Switching ────────────────────────
    def switch_tab(self, key):
        titles = {
            "register": "Student Registration",
            "enroll":   "Course Enrollment",
            "records":  "Student Records",
            "search":   "Sort & Search",
            "fee":      "Fee Calculation",
            "file":     "File Export",
            "dir":      "Directory Scan",
            "charts":   "Comparison Charts",
        }
        for k, btn in self.nav_buttons.items():
            if k == key:
                btn.config(bg="#FFFFFF", fg="#111111", font=("Helvetica", 10, "bold"))
            else:
                btn.config(bg="#F0F0EC", fg="#555555", font=("Helvetica", 10))

        for k, panel in self.panels.items():
            panel.pack_forget()

        self.page_title_lbl.config(text=titles.get(key, ""))
        self.panels[key].pack(fill="both", expand=True)

        if key == "records": self._refresh_records()
        if key == "search":  self._refresh_sorted()
        if key in ("enroll", "fee"): self._refresh_selects()
        if key == "charts":  self._refresh_charts()

    # ── Update Stats ─────────────────────────
    def _update_stats(self):
        n = len(students)
        self.lbl_total.config(text=str(n))
        if n == 0:
            self.lbl_avg.config(text="—")
        else:
            avg = sum(s["score"] for s in students.values()) / n
            self.lbl_avg.config(text=str(round(avg)))

    # ─────────────────────────────────────────
    #  Panel: Registration
    # ─────────────────────────────────────────
    def _panel_register(self):
        f = tk.Frame(self.panel_frame, bg="#FFFFFF")

        self._label(f, "Student ID").grid(row=0, column=0, sticky="w", pady=(0, 2))
        self.reg_id = self._entry(f)
        self.reg_id.grid(row=1, column=0, sticky="ew", padx=(0, 12))

        self._label(f, "Full Name").grid(row=0, column=1, sticky="w", pady=(0, 2))
        self.reg_name = self._entry(f)
        self.reg_name.grid(row=1, column=1, sticky="ew")

        self._label(f, "Score (0–100)").grid(row=2, column=0, sticky="w", pady=(12, 2))
        self.reg_score = self._entry(f)
        self.reg_score.grid(row=3, column=0, sticky="ew", padx=(0, 12))
        self.reg_score.bind("<KeyRelease>", self._preview_grade)

        self._label(f, "Grade Preview").grid(row=2, column=1, sticky="w", pady=(12, 2))
        self.grade_preview_lbl = tk.Label(f, text="—", bg="#FFFFFF", fg="#888888",
                                          font=("Helvetica", 20, "bold"))
        self.grade_preview_lbl.grid(row=3, column=1, sticky="w")

        btn = tk.Button(f, text="  ＋  Register Student",
                        bg="#185FA5", fg="#E6F1FB",
                        font=("Helvetica", 10, "bold"), relief="flat",
                        padx=14, pady=8, cursor="hand2",
                        command=self._register_student)
        btn.grid(row=4, column=0, columnspan=2, sticky="w", pady=(20, 0))

        f.columnconfigure(0, weight=1)
        f.columnconfigure(1, weight=1)
        return f

    def _preview_grade(self, event=None):
        try:
            v = float(self.reg_score.get())
            if 0 <= v <= 100:
                g = calc_grade(v)
                self.grade_preview_lbl.config(
                    text=g, fg=GRADE_COLORS[g],
                    bg=GRADE_BG[g], padx=10)
                return
        except ValueError:
            pass
        self.grade_preview_lbl.config(text="—", fg="#888888", bg="#FFFFFF", padx=0)

    def _register_student(self):
        sid   = self.reg_id.get().strip()
        name  = self.reg_name.get().strip()
        score_str = self.reg_score.get().strip()
        if not sid:   messagebox.showerror("Error", "Enter a student ID"); return
        if sid in students: messagebox.showerror("Error", "Student ID already exists"); return
        if not name:  messagebox.showerror("Error", "Enter student name"); return
        try:
            score = float(score_str)
            assert 0 <= score <= 100
        except:
            messagebox.showerror("Error", "Score must be a number between 0 and 100"); return
        students[sid] = {"name": name, "score": score,
                         "grade": calc_grade(score), "courses": [], "fee": 0}
        messagebox.showinfo("Success", f"Student '{name}' registered successfully!")
        self.reg_id.delete(0, "end")
        self.reg_name.delete(0, "end")
        self.reg_score.delete(0, "end")
        self.grade_preview_lbl.config(text="—", fg="#888888", bg="#FFFFFF", padx=0)
        self._update_stats()

    # ─────────────────────────────────────────
    #  Panel: Course Enrollment
    # ─────────────────────────────────────────
    def _panel_enroll(self):
        f = tk.Frame(self.panel_frame, bg="#FFFFFF")

        self._label(f, "Select Student").grid(row=0, column=0, sticky="w", pady=(0, 2))
        self.enroll_combo = ttk.Combobox(f, state="readonly", font=("Helvetica", 11), width=36)
        self.enroll_combo.grid(row=1, column=0, sticky="ew", pady=(0, 12))

        self._label(f, "Courses (comma-separated)").grid(row=2, column=0, sticky="w", pady=(0, 2))
        self.enroll_courses = self._entry(f, width=40)
        self.enroll_courses.grid(row=3, column=0, sticky="ew")
        self._hint(f, "e.g.  Math, Physics, CS101").grid(row=4, column=0, sticky="w")

        btn = tk.Button(f, text="  ＋  Add Courses",
                        bg="#185FA5", fg="#E6F1FB",
                        font=("Helvetica", 10, "bold"), relief="flat",
                        padx=14, pady=8, cursor="hand2",
                        command=self._enroll_courses)
        btn.grid(row=5, column=0, sticky="w", pady=(16, 0))

        f.columnconfigure(0, weight=1)
        return f

    def _refresh_selects(self):
        opts = [f"{k} — {students[k]['name']}" for k in sorted(students)]
        self.enroll_combo["values"] = opts
        self.fee_combo["values"]    = opts

    def _enroll_courses(self):
        sel = self.enroll_combo.get()
        raw = self.enroll_courses.get().strip()
        if not sel:  messagebox.showerror("Error", "Select a student"); return
        if not raw:  messagebox.showerror("Error", "Enter at least one course"); return
        sid = sel.split(" — ")[0]
        courses = [c.strip() for c in raw.split(",") if c.strip()]
        students[sid]["courses"].extend(courses)
        messagebox.showinfo("Success", f"Added {len(courses)} course(s) to {students[sid]['name']}")
        self.enroll_courses.delete(0, "end")

    # ─────────────────────────────────────────
    #  Panel: Student Records
    # ─────────────────────────────────────────
    def _panel_records(self):
        f = tk.Frame(self.panel_frame, bg="#FFFFFF")

        cols = ("ID", "Name", "Score", "Grade", "Courses", "Fee")
        self.rec_tree = ttk.Treeview(f, columns=cols, show="headings", height=14)
        widths = [80, 160, 70, 60, 260, 90]
        for col, w in zip(cols, widths):
            self.rec_tree.heading(col, text=col)
            self.rec_tree.column(col, width=w, anchor="w")

        vsb = ttk.Scrollbar(f, orient="vertical", command=self.rec_tree.yview)
        self.rec_tree.configure(yscrollcommand=vsb.set)
        self.rec_tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        f.columnconfigure(0, weight=1)
        return f

    def _refresh_records(self):
        for row in self.rec_tree.get_children():
            self.rec_tree.delete(row)
        for sid, d in students.items():
            courses_str = ", ".join(d["courses"]) if d["courses"] else "—"
            fee_str = f"₹{d['fee']:,}" if d["fee"] else "—"
            self.rec_tree.insert("", "end",
                values=(sid, d["name"], d["score"], d["grade"], courses_str, fee_str))

    # ─────────────────────────────────────────
    #  Panel: Sort & Search
    # ─────────────────────────────────────────
    def _panel_search(self):
        f = tk.Frame(self.panel_frame, bg="#FFFFFF")

        search_row = tk.Frame(f, bg="#FFFFFF")
        search_row.pack(fill="x", pady=(0, 12))

        self._label(search_row, "Search by Student ID").pack(anchor="w", pady=(0, 2))
        row2 = tk.Frame(search_row, bg="#FFFFFF")
        row2.pack(fill="x")
        self.search_entry = self._entry(row2, width=24)
        self.search_entry.pack(side="left", padx=(0, 8))
        tk.Button(row2, text="Search", bg="#185FA5", fg="#E6F1FB",
                  font=("Helvetica", 10, "bold"), relief="flat",
                  padx=12, pady=6, cursor="hand2",
                  command=self._search_student).pack(side="left")

        self.search_result_lbl = tk.Label(f, text="", bg="#FFFFFF",
                                          font=("Helvetica", 11), justify="left")
        self.search_result_lbl.pack(anchor="w", pady=(0, 10))

        tk.Frame(f, bg="#E0E0DC", height=1).pack(fill="x", pady=(0, 10))

        hdr = tk.Frame(f, bg="#FFFFFF")
        hdr.pack(fill="x")
        tk.Label(hdr, text="All students — sorted by ID",
                 bg="#FFFFFF", fg="#111111",
                 font=("Helvetica", 11, "bold")).pack(side="left")
        tk.Button(hdr, text="↺ Refresh", bg="#185FA5", fg="#E6F1FB",
                  font=("Helvetica", 9, "bold"), relief="flat",
                  padx=10, pady=4, cursor="hand2",
                  command=self._refresh_sorted).pack(side="right")

        cols = ("ID", "Name", "Score", "Grade", "Courses")
        self.sort_tree = ttk.Treeview(f, columns=cols, show="headings", height=9)
        for col, w in zip(cols, [80, 160, 70, 60, 280]):
            self.sort_tree.heading(col, text=col)
            self.sort_tree.column(col, width=w, anchor="w")
        vsb = ttk.Scrollbar(f, orient="vertical", command=self.sort_tree.yview)
        self.sort_tree.configure(yscrollcommand=vsb.set)

        tree_frame = tk.Frame(f, bg="#FFFFFF")
        tree_frame.pack(fill="both", expand=True, pady=(6, 0))
        self.sort_tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        return f

    def _refresh_sorted(self):
        for row in self.sort_tree.get_children():
            self.sort_tree.delete(row)
        for sid in sorted(students):
            d = students[sid]
            self.sort_tree.insert("", "end",
                values=(sid, d["name"], d["score"], d["grade"],
                        ", ".join(d["courses"]) if d["courses"] else "—"))

    def _search_student(self):
        sid = self.search_entry.get().strip()
        if not sid:
            self.search_result_lbl.config(text="")
            return
        if sid not in students:
            self.search_result_lbl.config(text=f"✗  No student found with ID '{sid}'",
                                          fg="#A32D2D")
        else:
            d = students[sid]
            courses = ", ".join(d["courses"]) if d["courses"] else "None"
            self.search_result_lbl.config(
                text=f"✓  Found: {d['name']}  |  Score: {d['score']}  |  Grade: {d['grade']}  |  Courses: {courses}",
                fg="#27500A")
        self._refresh_sorted()

    # ─────────────────────────────────────────
    #  Panel: Fee Calculation
    # ─────────────────────────────────────────
    def _panel_fee(self):
        f = tk.Frame(self.panel_frame, bg="#FFFFFF")

        self._label(f, "Select Student").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 2))
        self.fee_combo = ttk.Combobox(f, state="readonly", font=("Helvetica", 11), width=36)
        self.fee_combo.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 14))

        self._label(f, "Tuition Fee (₹)").grid(row=2, column=0, sticky="w", pady=(0, 2))
        self.fee_tuition = self._entry(f)
        self.fee_tuition.grid(row=3, column=0, sticky="ew", padx=(0, 12))

        self._label(f, "Hostel Fee (₹)").grid(row=2, column=1, sticky="w", pady=(0, 2))
        self.fee_hostel = self._entry(f)
        self.fee_hostel.grid(row=3, column=1, sticky="ew")

        self._label(f, "Transport Fee (₹)").grid(row=4, column=0, sticky="w", pady=(12, 2))
        self.fee_transport = self._entry(f)
        self.fee_transport.grid(row=5, column=0, sticky="ew", padx=(0, 12))

        tk.Button(f, text="  💳  Calculate & Save",
                  bg="#185FA5", fg="#E6F1FB",
                  font=("Helvetica", 10, "bold"), relief="flat",
                  padx=14, pady=8, cursor="hand2",
                  command=self._calc_fee).grid(row=6, column=0, columnspan=2, sticky="w", pady=(20, 0))

        self.fee_result_lbl = tk.Label(f, text="", bg="#FFFFFF", fg="#111111",
                                       font=("Helvetica", 12, "bold"))
        self.fee_result_lbl.grid(row=7, column=0, columnspan=2, sticky="w", pady=(14, 0))

        f.columnconfigure(0, weight=1)
        f.columnconfigure(1, weight=1)
        return f

    def _calc_fee(self):
        sel = self.fee_combo.get()
        if not sel: messagebox.showerror("Error", "Select a student"); return
        try:
            t  = int(self.fee_tuition.get()   or 0)
            h  = int(self.fee_hostel.get()    or 0)
            tr = int(self.fee_transport.get() or 0)
        except ValueError:
            messagebox.showerror("Error", "Fee values must be numbers"); return
        sid = sel.split(" — ")[0]
        total = t + h + tr
        students[sid]["fee"] = total
        self.fee_result_lbl.config(
            text=f"Tuition: ₹{t:,}   Hostel: ₹{h:,}   Transport: ₹{tr:,}\n"
                 f"Total Fee for {students[sid]['name']}: ₹{total:,}")
        messagebox.showinfo("Success", f"Fee of ₹{total:,} saved for {students[sid]['name']}")

    # ─────────────────────────────────────────
    #  Panel: File Export
    # ─────────────────────────────────────────
    def _panel_file(self):
        f = tk.Frame(self.panel_frame, bg="#FFFFFF")

        tk.Label(f, text="Saves all student records to  student_records.txt  and shows the contents.",
                 bg="#FFFFFF", fg="#888888", font=("Helvetica", 10),
                 wraplength=600, justify="left").pack(anchor="w", pady=(0, 10))

        tk.Button(f, text="  💾  Export & Preview Records",
                  bg="#185FA5", fg="#E6F1FB",
                  font=("Helvetica", 10, "bold"), relief="flat",
                  padx=14, pady=8, cursor="hand2",
                  command=self._handle_file).pack(anchor="w", pady=(0, 12))

        self.file_text = tk.Text(f, height=16, font=("Courier", 10),
                                 bg="#F4F4F0", fg="#444444",
                                 relief="flat", bd=0, padx=10, pady=8,
                                 state="disabled")
        self.file_text.pack(fill="both", expand=True)
        return f

    def _handle_file(self):
        if not students:
            messagebox.showwarning("No Data", "No students to export"); return
        with open("student_records.txt", "w") as file:
            for sid, d in students.items():
                line = f"{sid},{d['name']},{d['score']},{d['grade']},{d['courses']},{d['fee']}\n"
                file.write(line)
        with open("student_records.txt", "r") as file:
            content = file.read()
        self.file_text.config(state="normal")
        self.file_text.delete("1.0", "end")
        self.file_text.insert("end", content)
        self.file_text.config(state="disabled")
        messagebox.showinfo("Success", "Records saved to student_records.txt")

    # ─────────────────────────────────────────
    #  Panel: Directory Scan
    # ─────────────────────────────────────────
    def _panel_dir(self):
        f = tk.Frame(self.panel_frame, bg="#FFFFFF")

        tk.Label(f, text="Scans a directory and lists all files and sub-folders (uses os.walk).",
                 bg="#FFFFFF", fg="#888888", font=("Helvetica", 10)).pack(anchor="w", pady=(0, 8))

        row = tk.Frame(f, bg="#FFFFFF")
        row.pack(fill="x", pady=(0, 10))
        self._label(row, "Directory Path").pack(anchor="w", pady=(0, 2))
        inner = tk.Frame(row, bg="#FFFFFF")
        inner.pack(fill="x")
        self.dir_entry = self._entry(inner, width=36)
        self.dir_entry.pack(side="left", padx=(0, 8))
        self.dir_entry.insert(0, os.path.expanduser("~"))
        tk.Button(inner, text="📁  Scan",
                  bg="#185FA5", fg="#E6F1FB",
                  font=("Helvetica", 10, "bold"), relief="flat",
                  padx=12, pady=6, cursor="hand2",
                  command=self._scan_dir).pack(side="left")

        self.dir_text = tk.Text(f, height=15, font=("Courier", 10),
                                bg="#F4F4F0", fg="#444444",
                                relief="flat", bd=0, padx=10, pady=8,
                                state="disabled")
        self.dir_text.pack(fill="both", expand=True)
        return f

    def _scan_dir(self):
        path = self.dir_entry.get().strip()
        self.dir_text.config(state="normal")
        self.dir_text.delete("1.0", "end")
        if not os.path.exists(path):
            self.dir_text.insert("end", f"Invalid path: {path}\n")
            self.dir_text.config(state="disabled")
            return
        for root, dirs, files in os.walk(path):
            indent = root.replace(path, "").count(os.sep)
            self.dir_text.insert("end", "  " * indent + f"📂 {os.path.basename(root)}/\n")
            for fname in files:
                self.dir_text.insert("end", "  " * (indent + 1) + f"📄 {fname}\n")
        self.dir_text.config(state="disabled")

    # ─────────────────────────────────────────
    #  Panel: Comparison Charts  (Program 8)
    # ─────────────────────────────────────────
    def _panel_charts(self):
        f = tk.Frame(self.panel_frame, bg="#FFFFFF")

        # Toolbar row
        toolbar = tk.Frame(f, bg="#FFFFFF")
        toolbar.pack(fill="x", pady=(0, 8))

        tk.Label(toolbar, text="Chart Type:", bg="#FFFFFF", fg="#555555",
                 font=("Helvetica", 10)).pack(side="left")
        self.chart_type_var = tk.StringVar(value="bar_score")
        chart_options = [
            ("Score Bar Chart",     "bar_score"),
            ("Grade Distribution",  "pie_grade"),
            ("Fee Comparison",      "bar_fee"),
            ("Score vs Fee",        "scatter"),
        ]
        for label, val in chart_options:
            tk.Radiobutton(toolbar, text=label, variable=self.chart_type_var,
                           value=val, bg="#FFFFFF", fg="#333333",
                           font=("Helvetica", 9), activebackground="#FFFFFF",
                           command=self._refresh_charts).pack(side="left", padx=(10, 0))

        tk.Button(toolbar, text="🔄  Refresh",
                  bg="#185FA5", fg="#E6F1FB",
                  font=("Helvetica", 9, "bold"), relief="flat",
                  padx=10, pady=4, cursor="hand2",
                  command=self._refresh_charts).pack(side="right")

        # Canvas placeholder
        self.chart_canvas_frame = tk.Frame(f, bg="#FFFFFF")
        self.chart_canvas_frame.pack(fill="both", expand=True)
        self._chart_canvas_widget = None

        # Empty-state label
        self.chart_empty_lbl = tk.Label(
            self.chart_canvas_frame,
            text="📭  No students registered yet.\nRegister students first, then come back here.",
            bg="#FFFFFF", fg="#AAAAAA", font=("Helvetica", 12))
        self.chart_empty_lbl.place(relx=0.5, rely=0.45, anchor="center")

        return f

    def _refresh_charts(self):
        # Clear previous canvas
        if self._chart_canvas_widget:
            self._chart_canvas_widget.get_tk_widget().destroy()
            self._chart_canvas_widget = None

        if not students:
            self.chart_empty_lbl.place(relx=0.5, rely=0.45, anchor="center")
            return

        self.chart_empty_lbl.place_forget()

        chart_type = self.chart_type_var.get()
        fig = Figure(figsize=(7.5, 4.4), dpi=96, facecolor="#FFFFFF")
        ax  = fig.add_subplot(111)
        ax.set_facecolor("#F9F9F7")
        for spine in ax.spines.values():
            spine.set_edgecolor("#DDDDDD")
        ax.tick_params(colors="#555555", labelsize=9)
        ax.title.set_color("#111111")

        names  = [d["name"] for d in students.values()]
        scores = [d["score"] for d in students.values()]
        fees   = [d["fee"]   for d in students.values()]
        short  = [n.split()[0] for n in names]   # first names for x-axis

        BLUE_PALETTE = ["#185FA5", "#2176C7", "#3A8FDB", "#5CA8EA",
                        "#7DBEF2", "#A0D2F8", "#C2E4FF", "#D9EEFF"]

        if chart_type == "bar_score":
            bar_colors = []
            for s in scores:
                g = calc_grade(s)
                bar_colors.append(GRADE_COLORS[g])
            bars = ax.bar(short, scores, color=bar_colors, width=0.55, zorder=3)
            ax.set_ylim(0, 110)
            ax.axhline(90, color="#27500A", lw=0.8, ls="--", alpha=0.5, label="A (90)")
            ax.axhline(75, color="#0C447C", lw=0.8, ls="--", alpha=0.5, label="B (75)")
            ax.axhline(60, color="#633806", lw=0.8, ls="--", alpha=0.5, label="C (60)")
            ax.set_title("Student Score Comparison", fontsize=12, fontweight="bold", pad=10)
            ax.set_xlabel("Student", fontsize=9)
            ax.set_ylabel("Score", fontsize=9)
            ax.yaxis.grid(True, color="#EEEEEE", zorder=0)
            ax.legend(fontsize=8, framealpha=0.6)
            for bar, sc in zip(bars, scores):
                ax.text(bar.get_x() + bar.get_width() / 2,
                        bar.get_height() + 1.5,
                        str(int(sc)), ha="center", va="bottom",
                        fontsize=8, color="#333333")

        elif chart_type == "pie_grade":
            grade_counts = {}
            for d in students.values():
                grade_counts[d["grade"]] = grade_counts.get(d["grade"], 0) + 1
            labels = list(grade_counts.keys())
            sizes  = list(grade_counts.values())
            colors = [GRADE_COLORS.get(g, "#AAAAAA") for g in labels]
            wedges, texts, autotexts = ax.pie(
                sizes, labels=labels, colors=colors,
                autopct="%1.0f%%", startangle=140,
                pctdistance=0.75,
                wedgeprops=dict(linewidth=1.2, edgecolor="#FFFFFF"))
            for at in autotexts:
                at.set_fontsize(9)
                at.set_color("#FFFFFF")
                at.set_fontweight("bold")
            ax.set_title("Grade Distribution", fontsize=12, fontweight="bold", pad=10)

        elif chart_type == "bar_fee":
            colors_fee = [BLUE_PALETTE[i % len(BLUE_PALETTE)] for i in range(len(short))]
            bars = ax.bar(short, fees, color=colors_fee, width=0.55, zorder=3)
            ax.set_title("Fee Comparison per Student (₹)", fontsize=12, fontweight="bold", pad=10)
            ax.set_xlabel("Student", fontsize=9)
            ax.set_ylabel("Total Fee (₹)", fontsize=9)
            ax.yaxis.grid(True, color="#EEEEEE", zorder=0)
            for bar, fee in zip(bars, fees):
                if fee > 0:
                    ax.text(bar.get_x() + bar.get_width() / 2,
                            bar.get_height() + max(fees) * 0.01,
                            f"₹{fee:,}", ha="center", va="bottom",
                            fontsize=7, color="#333333")

        elif chart_type == "scatter":
            sc_colors = [GRADE_COLORS.get(d["grade"], "#AAAAAA") for d in students.values()]
            ax.scatter(scores, fees, c=sc_colors, s=90, zorder=4, edgecolors="#FFFFFF", linewidths=0.8)
            for name, sc, fe in zip(short, scores, fees):
                ax.annotate(name, (sc, fe),
                            textcoords="offset points", xytext=(5, 5),
                            fontsize=8, color="#555555")
            ax.set_title("Score vs Fee", fontsize=12, fontweight="bold", pad=10)
            ax.set_xlabel("Score", fontsize=9)
            ax.set_ylabel("Total Fee (₹)", fontsize=9)
            ax.yaxis.grid(True, color="#EEEEEE", zorder=0)
            ax.xaxis.grid(True, color="#EEEEEE", zorder=0)

        fig.tight_layout(pad=1.8)
        canvas = FigureCanvasTkAgg(fig, master=self.chart_canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        self._chart_canvas_widget = canvas

    # ── Helpers ──────────────────────────────
    def _label(self, parent, text):
        return tk.Label(parent, text=text, bg="#FFFFFF", fg="#555555",
                        font=("Helvetica", 10))

    def _hint(self, parent, text):
        return tk.Label(parent, text=text, bg="#FFFFFF", fg="#AAAAAA",
                        font=("Helvetica", 9, "italic"))

    def _entry(self, parent, width=28):
        e = ttk.Entry(parent, width=width, font=("Helvetica", 11))
        return e


# ─────────────────────────────────────────
#  Run
# ─────────────────────────────────────────
if __name__ == "__main__":
    app = SmartCampusApp()
    app.mainloop()
