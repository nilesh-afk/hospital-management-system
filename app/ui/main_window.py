import tkinter as tk
from tkinter import ttk, messagebox
import datetime

from app.services.auth_service import AuthService
from app.services.patient_service import PatientService
from app.services.analytics_service import AnalyticsService
from app.services.export_service import ExportService
from app.repositories.patient_repository import PatientRepository
from app.repositories.prescription_repository import PrescriptionRepository
from app.repositories.user_repository import UserRepository
from app.models.patient import Patient
from app.models.prescription import Prescription
from app.ui.theme import get_color, apply_ttk_theme
from app.ui.components import StatCard, ToastNotification, CanvasChart
from app.config.settings import APP_NAME, APP_VERSION
from app.validators.validators import ValidationError


class LoginView(tk.Toplevel):
    """Secure login modal dialog."""

    def __init__(self, root, auth_service: AuthService, on_success):
        super().__init__(root)
        self.auth_service = auth_service
        self.on_success = on_success
        self.root = root

        self.title("Apex Care — Secure Login")
        self.geometry("420x500")
        self.resizable(False, False)
        self.configure(bg=get_color("bg_primary"))
        self.grab_set()
        self.focus_force()
        self.protocol("WM_DELETE_WINDOW", root.destroy)

        self._build_ui()
        self._center_window()

    def _center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - 210
        y = (self.winfo_screenheight() // 2) - 250
        self.geometry(f"+{x}+{y}")

    def _build_ui(self):
        c = get_color
        bg = c("bg_primary")
        bg2 = c("bg_secondary")

        # Header
        header = tk.Frame(self, bg=c("accent_purple"), padx=20, pady=30)
        header.pack(fill=tk.X)
        tk.Label(header, text="🏥", font=("Segoe UI", 28), bg=c("accent_purple"), fg="white").pack()
        tk.Label(header, text="APEX CARE HMS", font=("Segoe UI", 16, "bold"),
                 bg=c("accent_purple"), fg="white").pack()
        tk.Label(header, text="Enterprise Healthcare Management", font=("Segoe UI", 9),
                 bg=c("accent_purple"), fg="#DDD6FE").pack()

        # Form
        form = tk.Frame(self, bg=bg, padx=40, pady=30)
        form.pack(fill=tk.BOTH, expand=True)

        tk.Label(form, text="Username", font=("Segoe UI", 10, "bold"),
                 fg=c("text_secondary"), bg=bg).pack(anchor="w")
        self.username_var = tk.StringVar()
        username_entry = tk.Entry(form, textvariable=self.username_var, font=("Segoe UI", 12),
                                  bg=bg2, fg=c("text_primary"), insertbackground=c("text_primary"),
                                  relief=tk.FLAT, bd=8)
        username_entry.pack(fill=tk.X, pady=(4, 16))
        username_entry.focus()

        tk.Label(form, text="Password", font=("Segoe UI", 10, "bold"),
                 fg=c("text_secondary"), bg=bg).pack(anchor="w")
        self.password_var = tk.StringVar()
        password_entry = tk.Entry(form, textvariable=self.password_var, show="●",
                                  font=("Segoe UI", 12), bg=bg2, fg=c("text_primary"),
                                  insertbackground=c("text_primary"), relief=tk.FLAT, bd=8)
        password_entry.pack(fill=tk.X, pady=(4, 24))
        password_entry.bind("<Return>", lambda e: self._attempt_login())

        login_btn = tk.Button(form, text="SECURE LOGIN", command=self._attempt_login,
                              bg=c("accent_purple"), fg="white", font=("Segoe UI", 12, "bold"),
                              relief=tk.FLAT, padx=20, pady=12, cursor="hand2",
                              activebackground="#6D28D9", activeforeground="white")
        login_btn.pack(fill=tk.X)

        hint = tk.Frame(form, bg=bg, pady=16)
        hint.pack(fill=tk.X)
        tk.Label(hint, text="Default credentials:", font=("Segoe UI", 9),
                 fg=c("text_secondary"), bg=bg).pack()
        for role, user, pwd in [("Admin", "admin", "admin123"), ("Doctor", "doctor", "doctor123"),
                                  ("Reception", "receptionist", "recep123")]:
            tk.Label(hint, text=f"{role}: {user} / {pwd}", font=("Segoe UI", 8),
                     fg=c("accent_blue"), bg=bg).pack()

    def _attempt_login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()

        if not username or not password:
            messagebox.showerror("Login Failed", "Please enter username and password.", parent=self)
            return

        user = self.auth_service.login(username, password)
        if user:
            self.destroy()
            self.on_success(user)
        else:
            messagebox.showerror("Access Denied", "Invalid username or password.\nPlease try again.", parent=self)


class MainWindow:
    """Enterprise HMS Main Application Window."""

    def __init__(self, root: tk.Tk, db_manager):
        self.root = root
        self.db = db_manager

        # Initialize Services
        user_repo = UserRepository(db_manager)
        self.patient_repo = PatientRepository(db_manager)
        self.prescription_repo = PrescriptionRepository(db_manager)
        self.auth_service = AuthService(user_repo)
        self.patient_service = PatientService(self.patient_repo)
        self.analytics_service = AnalyticsService(db_manager)
        self.export_service = ExportService()

        self.current_user = None
        self.active_view = None

        apply_ttk_theme(root)
        self._show_login()

    def _show_login(self):
        self.root.withdraw()
        LoginView(self.root, self.auth_service, self._on_login_success)

    def _on_login_success(self, user):
        self.current_user = user
        self.root.deiconify()
        self._build_main_ui()

    def _build_main_ui(self):
        self.root.title(f"{APP_NAME} v{APP_VERSION} — {self.current_user.full_name} [{self.current_user.role}]")
        self.root.geometry("1400x850")
        self.root.minsize(1100, 650)
        self.root.configure(bg=get_color("bg_primary"))

        # Sidebar + Content layout
        self.main_frame = tk.Frame(self.root, bg=get_color("bg_primary"))
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self._build_sidebar()
        self._build_content_area()
        self._show_dashboard()

    def _build_sidebar(self):
        c = get_color
        sidebar = tk.Frame(self.main_frame, bg=c("bg_secondary"), width=220, padx=0, pady=0)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)

        # Logo
        logo_frame = tk.Frame(sidebar, bg=c("accent_purple"), padx=20, pady=20)
        logo_frame.pack(fill=tk.X)
        tk.Label(logo_frame, text="🏥 APEX CARE", font=("Segoe UI", 13, "bold"),
                 fg="white", bg=c("accent_purple")).pack()
        tk.Label(logo_frame, text="HMS Enterprise", font=("Segoe UI", 8),
                 fg="#DDD6FE", bg=c("accent_purple")).pack()

        # User info
        user_frame = tk.Frame(sidebar, bg=c("bg_card"), padx=16, pady=12)
        user_frame.pack(fill=tk.X, padx=10, pady=10)
        tk.Label(user_frame, text=self.current_user.full_name, font=("Segoe UI", 10, "bold"),
                 fg=c("text_primary"), bg=c("bg_card"), wraplength=160, justify="left").pack(anchor="w")
        tk.Label(user_frame, text=f"Role: {self.current_user.role}", font=("Segoe UI", 9),
                 fg=c("accent_blue"), bg=c("bg_card")).pack(anchor="w")

        # Nav buttons
        self.nav_buttons = {}
        nav_items = [
            ("📊  Dashboard", "dashboard"),
            ("👥  Patients", "patients"),
            ("💊  Prescriptions", "prescriptions"),
            ("📋  Records", "records"),
        ]

        for label, key in nav_items:
            btn = tk.Button(
                sidebar, text=label, font=("Segoe UI", 11),
                fg=c("text_primary"), bg=c("bg_secondary"),
                relief=tk.FLAT, anchor="w", padx=20, pady=12,
                cursor="hand2",
                activebackground=c("accent_purple"),
                activeforeground="white",
                command=lambda k=key: self._navigate(k)
            )
            btn.pack(fill=tk.X, padx=0, pady=1)
            self.nav_buttons[key] = btn

        # Spacer + Logout
        tk.Frame(sidebar, bg=c("bg_secondary")).pack(fill=tk.BOTH, expand=True)
        tk.Button(sidebar, text="🚪  Logout", font=("Segoe UI", 11),
                  fg=c("accent_red"), bg=c("bg_secondary"), relief=tk.FLAT,
                  anchor="w", padx=20, pady=12, cursor="hand2",
                  command=self._logout).pack(fill=tk.X, pady=(0, 10))

    def _build_content_area(self):
        self.content = tk.Frame(self.main_frame, bg=get_color("bg_primary"))
        self.content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def _clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def _navigate(self, key: str):
        for k, btn in self.nav_buttons.items():
            btn.config(bg=get_color("bg_secondary"), fg=get_color("text_primary"))
        self.nav_buttons[key].config(bg=get_color("accent_purple"), fg="white")

        views = {
            "dashboard": self._show_dashboard,
            "patients": self._show_patients,
            "prescriptions": self._show_prescriptions,
            "records": self._show_records,
        }
        views.get(key, self._show_dashboard)()

    # ─── DASHBOARD VIEW ──────────────────────────────────────────────
    def _show_dashboard(self):
        self._clear_content()
        c = get_color
        bg = c("bg_primary")

        # Header
        header = tk.Frame(self.content, bg=c("accent_purple"), padx=24, pady=16)
        header.pack(fill=tk.X)
        tk.Label(header, text="📊 Clinical Dashboard", font=("Segoe UI", 16, "bold"),
                 fg="white", bg=c("accent_purple")).pack(side=tk.LEFT)
        tk.Label(header, text=f"Welcome, {self.current_user.full_name}  •  {datetime.date.today()}",
                 font=("Segoe UI", 10), fg="#DDD6FE", bg=c("accent_purple")).pack(side=tk.RIGHT)

        metrics = self.analytics_service.get_dashboard_metrics()

        # Stats Row
        stats_row = tk.Frame(self.content, bg=bg, padx=20, pady=20)
        stats_row.pack(fill=tk.X)

        cards = [
            ("Total Patients", metrics["total_patients"], c("accent_blue")),
            ("Prescriptions", metrics["total_prescriptions"], c("accent_purple")),
            ("Active Doctors", "—", c("accent_green")),
            ("System Status", "✓ Online", c("accent_green")),
        ]
        for title, value, accent in cards:
            card = StatCard(stats_row, title=title, value=str(value), accent_color=accent)
            card.pack(side=tk.LEFT, padx=8, pady=4, ipadx=10, ipady=8)

        # Charts Row
        charts_row = tk.Frame(self.content, bg=bg, padx=20, pady=10)
        charts_row.pack(fill=tk.BOTH, expand=True)

        gender_dist = metrics.get("gender_distribution", {})
        gender_chart = CanvasChart(charts_row, data=gender_dist,
                                   title="Gender Distribution", width=380, height=220)
        gender_chart.pack(side=tk.LEFT, padx=8, pady=8)

        blood_dist = metrics.get("blood_group_distribution", {})
        blood_chart = CanvasChart(charts_row, data=blood_dist,
                                  title="Blood Group Distribution", width=380, height=220)
        blood_chart.pack(side=tk.LEFT, padx=8, pady=8)

        # Recent activity info
        info = tk.Frame(self.content, bg=c("bg_secondary"), padx=24, pady=16, bd=0)
        info.pack(fill=tk.X, padx=20, pady=10)
        tk.Label(info, text="ℹ  System is running Apex Care HMS v2.0 — Database: SQLite  •  Auth: PBKDF2/SHA-256",
                 font=("Segoe UI", 9), fg=c("text_secondary"), bg=c("bg_secondary")).pack(anchor="w")

    # ─── PATIENTS VIEW ───────────────────────────────────────────────
    def _show_patients(self):
        self._clear_content()
        c = get_color
        bg = c("bg_primary")

        # Header
        header = tk.Frame(self.content, bg=c("accent_purple"), padx=24, pady=14)
        header.pack(fill=tk.X)
        tk.Label(header, text="👥 Patient Management", font=("Segoe UI", 15, "bold"),
                 fg="white", bg=c("accent_purple")).pack(side=tk.LEFT)

        # Search bar
        search_frame = tk.Frame(self.content, bg=c("bg_secondary"), padx=16, pady=10)
        search_frame.pack(fill=tk.X)
        tk.Label(search_frame, text="🔍 Search:", font=("Segoe UI", 10),
                 fg=c("text_secondary"), bg=c("bg_secondary")).pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var,
                                font=("Segoe UI", 11), bg=c("bg_card"),
                                fg=c("text_primary"), relief=tk.FLAT, bd=6, width=30)
        search_entry.pack(side=tk.LEFT, padx=8)
        tk.Button(search_frame, text="Search", command=self._search_patients,
                  bg=c("accent_blue"), fg="black", font=("Segoe UI", 10, "bold"),
                  relief=tk.FLAT, padx=12, cursor="hand2").pack(side=tk.LEFT)
        tk.Button(search_frame, text="Show All", command=self._load_patients,
                  bg=c("bg_card"), fg=c("text_primary"), font=("Segoe UI", 10),
                  relief=tk.FLAT, padx=12, cursor="hand2").pack(side=tk.LEFT, padx=4)
        tk.Button(search_frame, text="➕ Add Patient", command=self._show_patient_form,
                  bg=c("accent_green"), fg="white", font=("Segoe UI", 10, "bold"),
                  relief=tk.FLAT, padx=12, cursor="hand2").pack(side=tk.RIGHT)

        # Form area (collapsible)
        self.patient_form_frame = tk.Frame(self.content, bg=c("bg_secondary"), padx=20, pady=10)

        # Treeview
        tree_frame = tk.Frame(self.content, bg=bg, padx=16, pady=8)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        cols = ("Patient ID", "Name", "DOB", "Gender", "Phone", "Blood Group", "Registered")
        self.patient_tree = ttk.Treeview(tree_frame, columns=cols, show="headings", selectmode="browse")
        for col in cols:
            self.patient_tree.heading(col, text=col)
            self.patient_tree.column(col, width=140, minwidth=80)

        scroll_y = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.patient_tree.yview)
        scroll_x = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL, command=self.patient_tree.xview)
        self.patient_tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.patient_tree.pack(fill=tk.BOTH, expand=True)
        self.patient_tree.bind("<<TreeviewSelect>>", self._on_patient_select)

        # Action buttons
        action_bar = tk.Frame(self.content, bg=c("bg_secondary"), padx=16, pady=8)
        action_bar.pack(fill=tk.X)
        tk.Button(action_bar, text="🗑  Delete Selected", command=self._delete_patient,
                  bg=c("accent_red"), fg="white", font=("Segoe UI", 10),
                  relief=tk.FLAT, padx=12, cursor="hand2").pack(side=tk.LEFT)
        tk.Button(action_bar, text="📥 Export CSV", command=self._export_csv,
                  bg=c("accent_blue"), fg="black", font=("Segoe UI", 10),
                  relief=tk.FLAT, padx=12, cursor="hand2").pack(side=tk.LEFT, padx=6)

        self._load_patients()
        self._show_patient_form()

    def _show_patient_form(self):
        c = get_color
        frame = self.patient_form_frame
        for w in frame.winfo_children():
            w.destroy()
        frame.pack(fill=tk.X, padx=16, pady=4)

        tk.Label(frame, text="Patient Registration Form", font=("Segoe UI", 11, "bold"),
                 fg=c("accent_blue"), bg=c("bg_secondary")).grid(row=0, column=0, columnspan=6, sticky="w", pady=(0,8))

        self.patient_form_vars = {}
        fields = [
            ("Patient ID*", "patient_id"), ("Full Name*", "name"), ("Date of Birth* (YYYY-MM-DD)", "dob"),
            ("Gender*", "gender"), ("Phone*", "phone"), ("Blood Group", "blood_group"),
            ("Email", "email"), ("Address", "address"), ("Emergency Contact", "emergency_contact"),
        ]
        for i, (label, key) in enumerate(fields):
            row, col = divmod(i, 3)
            tk.Label(frame, text=label, font=("Segoe UI", 9), fg=c("text_secondary"),
                     bg=c("bg_secondary")).grid(row=row*2+1, column=col, sticky="w", padx=8)
            var = tk.StringVar()
            self.patient_form_vars[key] = var
            tk.Entry(frame, textvariable=var, font=("Segoe UI", 10), bg=c("bg_card"),
                     fg=c("text_primary"), relief=tk.FLAT, bd=6, width=22,
                     insertbackground=c("text_primary")).grid(row=row*2+2, column=col, padx=8, pady=4, sticky="ew")

        btn_row = (len(fields) // 3 + 1) * 2 + 1
        tk.Button(frame, text="💾  Save / Update Patient", command=self._save_patient,
                  bg=c("accent_purple"), fg="white", font=("Segoe UI", 10, "bold"),
                  relief=tk.FLAT, padx=16, pady=8, cursor="hand2").grid(
            row=btn_row, column=0, columnspan=2, pady=8, sticky="w", padx=8)
        tk.Button(frame, text="✖ Clear", command=self._clear_patient_form,
                  bg=c("bg_card"), fg=c("text_primary"), font=("Segoe UI", 10),
                  relief=tk.FLAT, padx=12, pady=8, cursor="hand2").grid(
            row=btn_row, column=2, pady=8, sticky="w")

    def _save_patient(self):
        data = {k: v.get() for k, v in self.patient_form_vars.items()}
        try:
            self.patient_service.register_patient(data)
            ToastNotification.show(self.root, f"✓ Patient '{data['name']}' saved successfully!")
            self._clear_patient_form()
            self._load_patients()
        except ValidationError as ve:
            messagebox.showerror("Validation Error", str(ve))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save patient.\n{e}")

    def _clear_patient_form(self):
        for var in self.patient_form_vars.values():
            var.set("")

    def _load_patients(self):
        for row in self.patient_tree.get_children():
            self.patient_tree.delete(row)
        for p in self.patient_service.list_all():
            self.patient_tree.insert("", tk.END, values=(
                p.patient_id, p.name, p.dob, p.gender, p.phone,
                p.blood_group or "N/A", p.created_at or ""
            ))

    def _search_patients(self):
        query = self.search_var.get().strip()
        if not query:
            self._load_patients()
            return
        for row in self.patient_tree.get_children():
            self.patient_tree.delete(row)
        for p in self.patient_service.search_patients(query):
            self.patient_tree.insert("", tk.END, values=(
                p.patient_id, p.name, p.dob, p.gender, p.phone,
                p.blood_group or "N/A", p.created_at or ""
            ))

    def _on_patient_select(self, event):
        selected = self.patient_tree.selection()
        if not selected:
            return
        values = self.patient_tree.item(selected[0], "values")
        keys = ["patient_id", "name", "dob", "gender", "phone", "blood_group"]
        if hasattr(self, "patient_form_vars"):
            for i, key in enumerate(keys):
                if key in self.patient_form_vars and i < len(values):
                    self.patient_form_vars[key].set(values[i])

    def _delete_patient(self):
        selected = self.patient_tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a patient to delete.")
            return
        pid = self.patient_tree.item(selected[0], "values")[0]
        if messagebox.askyesno("Confirm Delete", f"Delete patient '{pid}'? This cannot be undone."):
            self.patient_service.remove_patient(pid)
            ToastNotification.show(self.root, f"Patient {pid} deleted.", is_error=True)
            self._load_patients()

    def _export_csv(self):
        patients = self.patient_service.list_all()
        path = self.export_service.export_patients_csv(patients)
        ToastNotification.show(self.root, f"✓ Exported to {path.name}")
        messagebox.showinfo("Export Successful", f"Patient registry exported to:\n{path}")

    # ─── PRESCRIPTIONS VIEW ──────────────────────────────────────────
    def _show_prescriptions(self):
        self._clear_content()
        c = get_color

        header = tk.Frame(self.content, bg=c("accent_purple"), padx=24, pady=14)
        header.pack(fill=tk.X)
        tk.Label(header, text="💊 Prescription Management", font=("Segoe UI", 15, "bold"),
                 fg="white", bg=c("accent_purple")).pack(side=tk.LEFT)

        # Prescription Form
        form_frame = tk.Frame(self.content, bg=c("bg_secondary"), padx=20, pady=12)
        form_frame.pack(fill=tk.X, padx=16, pady=8)
        tk.Label(form_frame, text="New Prescription Entry", font=("Segoe UI", 11, "bold"),
                 fg=c("accent_blue"), bg=c("bg_secondary")).grid(row=0, column=0, columnspan=6, sticky="w", pady=(0,8))

        self.rx_vars = {}
        rx_fields = [
            ("Patient ID*", "patient_id"), ("Tablet Name*", "tablet_name"),
            ("Reference No*", "reference_no"), ("Dose*", "dose"),
            ("No. of Tablets", "no_of_tablets"), ("Lot No.", "lot_no"),
            ("Issue Date (YYYY-MM-DD)", "issue_date"), ("Exp. Date (YYYY-MM-DD)", "exp_date"),
            ("Daily Dose", "daily_dose"), ("Blood Pressure", "blood_pressure"),
            ("Side Effects", "side_effects"), ("Storage Advice", "storage_advice"),
            ("Doctor Name", "doctor_name"), ("Notes", "notes"),
        ]
        for i, (label, key) in enumerate(rx_fields):
            row, col = divmod(i, 3)
            tk.Label(form_frame, text=label, font=("Segoe UI", 9),
                     fg=c("text_secondary"), bg=c("bg_secondary")).grid(row=row*2+1, column=col, sticky="w", padx=8)
            var = tk.StringVar()
            self.rx_vars[key] = var
            tk.Entry(form_frame, textvariable=var, font=("Segoe UI", 10), bg=c("bg_card"),
                     fg=c("text_primary"), relief=tk.FLAT, bd=6, width=22,
                     insertbackground=c("text_primary")).grid(row=row*2+2, column=col, padx=8, pady=4, sticky="ew")

        # Default issue date
        self.rx_vars["issue_date"].set(str(datetime.date.today()))

        btn_row = (len(rx_fields) // 3 + 1) * 2 + 1
        tk.Button(form_frame, text="💾  Save Prescription", command=self._save_prescription,
                  bg=c("accent_purple"), fg="white", font=("Segoe UI", 10, "bold"),
                  relief=tk.FLAT, padx=16, pady=8, cursor="hand2").grid(
            row=btn_row, column=0, columnspan=2, pady=8, sticky="w", padx=8)

        # Treeview
        tree_frame = tk.Frame(self.content, bg=c("bg_primary"), padx=16, pady=4)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        cols = ("ID", "Patient ID", "Tablet", "Dose", "Issue Date", "Exp Date", "Doctor", "Created")
        self.rx_tree = ttk.Treeview(tree_frame, columns=cols, show="headings", selectmode="browse")
        for col in cols:
            self.rx_tree.heading(col, text=col)
            self.rx_tree.column(col, width=130, minwidth=80)

        sy = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.rx_tree.yview)
        sx = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL, command=self.rx_tree.xview)
        self.rx_tree.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        sy.pack(side=tk.RIGHT, fill=tk.Y)
        sx.pack(side=tk.BOTTOM, fill=tk.X)
        self.rx_tree.pack(fill=tk.BOTH, expand=True)

        # Action bar
        action_bar = tk.Frame(self.content, bg=c("bg_secondary"), padx=16, pady=8)
        action_bar.pack(fill=tk.X)
        tk.Button(action_bar, text="🗑  Delete Selected", command=self._delete_prescription,
                  bg=c("accent_red"), fg="white", font=("Segoe UI", 10),
                  relief=tk.FLAT, padx=12, cursor="hand2").pack(side=tk.LEFT)
        tk.Button(action_bar, text="📄  Export Report", command=self._export_prescription,
                  bg=c("accent_blue"), fg="black", font=("Segoe UI", 10),
                  relief=tk.FLAT, padx=12, cursor="hand2").pack(side=tk.LEFT, padx=6)

        self._load_prescriptions()

    def _save_prescription(self):
        data = {k: v.get().strip() for k, v in self.rx_vars.items()}
        required = ["patient_id", "tablet_name", "reference_no", "dose"]
        for req in required:
            if not data.get(req):
                messagebox.showerror("Validation Error", f"Field '{req.replace('_', ' ').title()}' is required.")
                return

        try:
            p = Prescription(
                id=None,
                patient_id=data["patient_id"],
                tablet_name=data["tablet_name"],
                reference_no=data["reference_no"],
                dose=data["dose"],
                no_of_tablets=int(data.get("no_of_tablets") or 0),
                lot_no=data.get("lot_no", ""),
                issue_date=data.get("issue_date", str(datetime.date.today())),
                exp_date=data.get("exp_date", ""),
                daily_dose=data.get("daily_dose", ""),
                blood_pressure=data.get("blood_pressure", ""),
                side_effects=data.get("side_effects", ""),
                storage_advice=data.get("storage_advice", ""),
                doctor_name=data.get("doctor_name", ""),
                notes=data.get("notes", ""),
            )
            self.prescription_repo.add(p)
            ToastNotification.show(self.root, "✓ Prescription saved successfully!")
            for var in self.rx_vars.values():
                var.set("")
            self.rx_vars["issue_date"].set(str(datetime.date.today()))
            self._load_prescriptions()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save prescription.\n{e}")

    def _load_prescriptions(self):
        for row in self.rx_tree.get_children():
            self.rx_tree.delete(row)
        for p in self.prescription_repo.get_all():
            self.rx_tree.insert("", tk.END, values=(
                p.id, p.patient_id, p.tablet_name, p.dose,
                p.issue_date, p.exp_date, p.doctor_name or "—", p.created_at or ""
            ))

    def _delete_prescription(self):
        selected = self.rx_tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a prescription to delete.")
            return
        rx_id = int(self.rx_tree.item(selected[0], "values")[0])
        if messagebox.askyesno("Confirm Delete", "Delete this prescription record?"):
            self.prescription_repo.delete(rx_id)
            ToastNotification.show(self.root, "Prescription deleted.", is_error=True)
            self._load_prescriptions()

    def _export_prescription(self):
        selected = self.rx_tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a prescription to export.")
            return
        rx_id = int(self.rx_tree.item(selected[0], "values")[0])
        all_rx = self.prescription_repo.get_all()
        rx = next((r for r in all_rx if r.id == rx_id), None)
        if rx:
            path = self.export_service.export_prescription_text(rx)
            ToastNotification.show(self.root, f"✓ Report saved to exports/")
            messagebox.showinfo("Export Successful", f"Prescription report saved:\n{path}")

    # ─── RECORDS VIEW ────────────────────────────────────────────────
    def _show_records(self):
        self._clear_content()
        c = get_color

        header = tk.Frame(self.content, bg=c("accent_purple"), padx=24, pady=14)
        header.pack(fill=tk.X)
        tk.Label(header, text="📋 Patient History — Legacy Prescription Tool",
                 font=("Segoe UI", 15, "bold"), fg="white", bg=c("accent_purple")).pack(side=tk.LEFT)

        # Preserve original hospital.py interaction pattern as-is (no breakage)
        note = tk.Frame(self.content, bg=c("bg_secondary"), padx=20, pady=16)
        note.pack(fill=tk.X, padx=16, pady=8)
        tk.Label(note, text="This view mirrors the original Hospital Management System workflow.",
                 font=("Segoe UI", 10), fg=c("text_secondary"), bg=c("bg_secondary")).pack(anchor="w")
        tk.Label(note, text="All records are persisted in the SQLite database. Use the Patients and Prescriptions tabs for full enterprise features.",
                 font=("Segoe UI", 10), fg=c("text_secondary"), bg=c("bg_secondary"), wraplength=700).pack(anchor="w")

        # Legacy prescription builder
        self._build_legacy_view()

    def _build_legacy_view(self):
        """Preserved original hospital.py feature set — no functionality removed."""
        c = get_color
        outer = tk.Frame(self.content, bg=c("bg_primary"), padx=16, pady=8)
        outer.pack(fill=tk.BOTH, expand=True)

        fields = [
            "Name of Tablets", "Reference No", "Dose", "No of Tablets", "Lot",
            "Issue Date", "Exp Date", "Daily Dose", "Side Effect",
            "Further Information", "Blood Pressure", "Storage Advice",
            "Medication", "Patient ID", "NHS Number", "Patient Name",
            "Date of Birth", "Patient Address"
        ]
        self._legacy_vars = {f: tk.StringVar() for f in fields}

        form_area = tk.Frame(outer, bg=c("bg_secondary"), padx=16, pady=12)
        form_area.pack(fill=tk.X)

        left_fields = fields[:9]
        right_fields = fields[9:]

        for i, field in enumerate(left_fields):
            tk.Label(form_area, text=field, bg=c("bg_secondary"), fg=c("text_secondary"),
                     font=("Segoe UI", 9)).grid(row=i, column=0, sticky="w", padx=8, pady=3)
            tk.Entry(form_area, textvariable=self._legacy_vars[field], width=28,
                     font=("Segoe UI", 10), bg=c("bg_card"), fg=c("text_primary"),
                     relief=tk.FLAT, bd=5, insertbackground=c("text_primary")).grid(row=i, column=1, padx=8, pady=3)

        for i, field in enumerate(right_fields):
            tk.Label(form_area, text=field, bg=c("bg_secondary"), fg=c("text_secondary"),
                     font=("Segoe UI", 9)).grid(row=i, column=2, sticky="w", padx=8, pady=3)
            tk.Entry(form_area, textvariable=self._legacy_vars[field], width=28,
                     font=("Segoe UI", 10), bg=c("bg_card"), fg=c("text_primary"),
                     relief=tk.FLAT, bd=5, insertbackground=c("text_primary")).grid(row=i, column=3, padx=8, pady=3)

        # Prescription preview
        preview_frame = tk.LabelFrame(outer, text="Prescription Preview",
                                       font=("Segoe UI", 10, "bold"),
                                       bg=c("bg_secondary"), fg=c("text_primary"), padx=10, pady=10)
        preview_frame.pack(fill=tk.BOTH, expand=True, pady=8)
        self._preview_text = tk.Text(preview_frame, height=10, font=("Courier New", 10),
                                      bg=c("bg_card"), fg=c("text_primary"),
                                      insertbackground=c("text_primary"), relief=tk.FLAT, wrap=tk.WORD)
        self._preview_text.pack(fill=tk.BOTH, expand=True)

        # Buttons
        btn_frame = tk.Frame(outer, bg=c("bg_secondary"), pady=8)
        btn_frame.pack(fill=tk.X)

        bstyle = dict(font=("Segoe UI", 10, "bold"), fg="white", bg=c("accent_purple"),
                      relief=tk.FLAT, padx=16, pady=8, cursor="hand2")

        def gen_prescription():
            self._preview_text.delete("1.0", tk.END)
            for f in fields:
                self._preview_text.insert(tk.END, f"{f}: {self._legacy_vars[f].get()}\n")

        def add_date():
            self._preview_text.insert(tk.END, f"\nDate: {datetime.date.today()}\n")

        def clear_all():
            for v in self._legacy_vars.values():
                v.set("")
            self._preview_text.delete("1.0", tk.END)

        tk.Button(btn_frame, text="📄 Generate Prescription", command=gen_prescription, **bstyle).pack(side=tk.LEFT, padx=4)
        tk.Button(btn_frame, text="📅 Add Date", command=add_date, **bstyle).pack(side=tk.LEFT, padx=4)
        tk.Button(btn_frame, text="✖ Clear", command=clear_all,
                  font=("Segoe UI", 10, "bold"), fg="white", bg=c("accent_red"),
                  relief=tk.FLAT, padx=16, pady=8, cursor="hand2").pack(side=tk.LEFT, padx=4)

    def _logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.auth_service.logout()
            self._clear_content()
            self.main_frame.destroy()
            self._show_login()
