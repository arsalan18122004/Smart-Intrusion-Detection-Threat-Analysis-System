import tkinter as tk
from tkinter import messagebox, scrolledtext

# ================== AAA FRAMEWORK ==================
USERS = {"admin": "admin123"}
is_logged_in = False

def authenticate(user, pwd):
    return USERS.get(user) == pwd

# ================== ATTACK DETECTION ==================
ATTACK_KEYWORDS = [
    "failed login",
    "port scan",
    "unauthorized",
    "malware",
    "attack"
]

def detect_intrusion(logs):
    for word in ATTACK_KEYWORDS:
        if word in logs.lower():
            return True
    return False

# ================== GUI ==================
class SmartIDS:
    def __init__(self, root):
        self.root = root
        root.title("Smart Intrusion Detection & Threat Analysis System")
        root.geometry("720x560")
        root.configure(bg="#2c3e50")

        # Logo at the top (styled text)
        logo_frame = tk.Frame(root, bg="#1abc9c", height=60)
        logo_frame.pack(fill="x")
        logo_label = tk.Label(logo_frame, text="🛡️ Intrusion Detection System 🛡️",
                              font=("Segoe UI Black", 20, "bold"), bg="#1abc9c", fg="white")
        logo_label.pack(pady=10)

        # Title Label
        title = tk.Label(root, text="Smart Intrusion Detection & Threat Analysis System",
                         font=("Helvetica", 16, "bold"), bg="#2c3e50", fg="#ecf0f1")
        title.pack(pady=(10, 10))

        # Login Frame
        login_frame = tk.Frame(root, bg="#34495e", bd=2, relief="ridge")
        login_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(login_frame, text="Login (AAA Framework)", font=("Arial", 14, "bold"),
                 bg="#34495e", fg="#ecf0f1").pack(pady=(10,5))

        user_label = tk.Label(login_frame, text="Username:", bg="#34495e", fg="#ecf0f1")
        user_label.pack(anchor="w", padx=10)
        self.user = tk.Entry(login_frame, font=("Arial", 12))
        self.user.pack(fill="x", padx=10, pady=(0, 10))

        pwd_label = tk.Label(login_frame, text="Password:", bg="#34495e", fg="#ecf0f1")
        pwd_label.pack(anchor="w", padx=10)
        self.pwd = tk.Entry(login_frame, show="*", font=("Arial", 12))
        self.pwd.pack(fill="x", padx=10, pady=(0, 15))

        self.login_btn = tk.Button(login_frame, text="Login", font=("Arial", 12, "bold"),
                                   bg="#27ae60", fg="white", activebackground="#2ecc71",
                                   command=self.login)
        self.login_btn.pack(padx=10, pady=(0, 15), fill="x")

        # Log Input Frame
        logs_frame = tk.Frame(root, bg="#34495e", bd=2, relief="ridge")
        logs_frame.pack(pady=10, padx=20, fill="both", expand=True)

        tk.Label(logs_frame, text="System Logs:", font=("Arial", 14, "bold"),
                 bg="#34495e", fg="#ecf0f1").pack(anchor="w", padx=10, pady=(10,5))

        # Scrollable Text Box
        self.log_box = scrolledtext.ScrolledText(logs_frame, wrap=tk.WORD, font=("Consolas", 11),
                                                 height=10, bg="#ecf0f1", fg="#2c3e50", state="disabled")
        self.log_box.pack(padx=10, pady=(0, 10), fill="both", expand=True)

        self.analyze_btn = tk.Button(root, text="Analyze Logs", font=("Arial", 14, "bold"),
                                     bg="#c0392b", fg="white", activebackground="#e74c3c",
                                     command=self.analyze)
        self.analyze_btn.pack(pady=(5, 10), ipadx=10, ipady=5)

        # Status Frame with emoji character
        status_frame = tk.Frame(root, bg="#2c3e50")
        status_frame.pack(pady=(0,10))

        self.status = tk.Label(status_frame, text="Status: Not logged in", font=("Arial", 12),
                               bg="#2c3e50", fg="#e74c3c")
        self.status.pack(side="left")

        self.character = tk.Label(status_frame, text="😐", font=("Arial", 24), bg="#2c3e50")
        self.character.pack(side="left", padx=10)

        # Button hover effects
        self.login_btn.bind("<Enter>", lambda e: self.login_btn.config(bg="#2ecc71"))
        self.login_btn.bind("<Leave>", lambda e: self.login_btn.config(bg="#27ae60"))
        self.analyze_btn.bind("<Enter>", lambda e: self.analyze_btn.config(bg="#e74c3c"))
        self.analyze_btn.bind("<Leave>", lambda e: self.analyze_btn.config(bg="#c0392b"))

    def login(self):
        global is_logged_in
        username = self.user.get().strip()
        password = self.pwd.get().strip()

        if authenticate(username, password):
            is_logged_in = True
            self.log_box.config(state="normal")
            self.status.config(text=f"Status: Logged in as '{username}'", fg="#27ae60")
            self.character.config(text="😄")  # Happy face
            messagebox.showinfo("Login", "Authentication Successful")
        else:
            is_logged_in = False
            self.log_box.config(state="disabled")
            self.status.config(text="Status: Login failed", fg="#e74c3c")
            self.character.config(text="😞")  # Sad face
            messagebox.showerror("Login", "Authentication Failed")

    def analyze(self):
        if not is_logged_in:
            messagebox.showwarning("Access Denied", "Please login first!")
            return

        logs = self.log_box.get("1.0", tk.END).strip()
        if not logs:
            messagebox.showwarning("No Logs", "Please enter logs to analyze.")
            return

        if detect_intrusion(logs):
            self.status.config(text="Status: Intrusion detected!", fg="#e74c3c")
            self.character.config(text="😡")  # Angry face for alert
            messagebox.showerror("ALERT", "Intrusion / Malware Detected")
        else:
            self.status.config(text="Status: System secure", fg="#27ae60")
            self.character.config(text="😌")  # Relaxed face for safe
            messagebox.showinfo("SAFE", "System Secure")

# ================== RUN ==================
if __name__ == "__main__":
    root = tk.Tk()
    app = SmartIDS(root)
    root.mainloop()
