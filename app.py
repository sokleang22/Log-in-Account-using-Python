import tkinter as tk
from tkinter import messagebox

# Demo credentials and sample creator data for this local UI preview.
DEMO_USERNAME = "demo"
DEMO_PASSWORD = "python123"

BG = "#f5f6fa"
CARD = "#ffffff"
INK = "#171923"
MUTED = "#777b8c"
ACCENT = "#fe2c55"
DARK = "#111116"


class LoginApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Creator Studio · Login")
        self.geometry("980x680")
        self.minsize(760, 560)
        self.configure(bg=BG)
        self.current_user = None
        self.show_login()

    def clear(self):
        for widget in self.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear()
        shell = tk.Frame(self, bg=BG)
        shell.pack(fill="both", expand=True)
        tk.Label(shell, text="♪", font=("Segoe UI", 38, "bold"), fg=ACCENT, bg=BG).pack(pady=(55, 12))
        tk.Label(shell, text="Creator Studio", font=("Segoe UI", 25, "bold"), fg=INK, bg=BG).pack()
        tk.Label(shell, text="A little home for your creator account", font=("Segoe UI", 11), fg=MUTED, bg=BG).pack(pady=(5, 20))
        card = tk.Frame(shell, bg=CARD, highlightthickness=1, highlightbackground="#e6e7ee")
        card.pack(pady=8, ipadx=15, ipady=12)
        tk.Label(card, text="Log in", font=("Segoe UI", 19, "bold"), fg=INK, bg=CARD).pack(anchor="w", padx=28, pady=(20, 6))
        tk.Label(card, text="USERNAME", font=("Segoe UI", 9, "bold"), fg=INK, bg=CARD).pack(anchor="w", padx=28, pady=(13, 5))
        self.username = self.make_entry(card)
        tk.Label(card, text="PASSWORD", font=("Segoe UI", 9, "bold"), fg=INK, bg=CARD).pack(anchor="w", padx=28, pady=(13, 5))
        self.password = self.make_entry(card, show="•")
        self.password.bind("<Return>", lambda _event: self.login())
        tk.Button(card, text="Log in", command=self.login, font=("Segoe UI", 11, "bold"), bg=ACCENT, fg="white",
                  activebackground="#e51f49", activeforeground="white", relief="flat", cursor="hand2").pack(fill="x", padx=28, pady=(22, 12), ipady=10)
        tk.Label(card, text="Preview login:  demo  /  python123", font=("Segoe UI", 9), fg=MUTED, bg=CARD).pack(pady=(0, 20))
        self.username.focus_set()

    @staticmethod
    def make_entry(parent, show=None):
        entry = tk.Entry(parent, width=35, font=("Segoe UI", 11), relief="flat", bg="#f4f5f8", fg=INK,
                         insertbackground=INK, show=show, highlightthickness=1,
                         highlightbackground="#e1e3eb", highlightcolor=ACCENT)
        entry.pack(padx=28, ipady=10)
        return entry

    def login(self):
        if self.username.get().strip() == DEMO_USERNAME and self.password.get() == DEMO_PASSWORD:
            self.current_user = DEMO_USERNAME
            self.show_dashboard()
        else:
            messagebox.showerror("Could not log in", "Try the preview login: demo / python123", parent=self)
            self.password.delete(0, tk.END)
            self.password.focus_set()

    def show_dashboard(self):
        self.clear()
        self.title("Creator Studio · Dashboard")
        root = tk.Frame(self, bg=BG)
        root.pack(fill="both", expand=True)

        sidebar = tk.Frame(root, bg=DARK, width=205)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        tk.Label(sidebar, text="♪  creator studio", font=("Segoe UI", 14, "bold"), fg="white", bg=DARK).pack(anchor="w", padx=20, pady=(25, 38))
        for label, active in [("▦   Overview", True), ("▷   Videos", False), ("◉   Audience", False), ("⚙   Settings", False)]:
            tk.Label(sidebar, text=label, font=("Segoe UI", 10, "bold" if active else "normal"),
                     fg="white" if active else "#a2a2ad", bg="#292932" if active else DARK,
                     padx=14, pady=12, anchor="w").pack(fill="x", padx=12, pady=3)
        tk.Button(sidebar, text="Log out", command=self.logout, font=("Segoe UI", 10, "bold"),
                  bg="#292932", fg="white", activebackground="#393943", activeforeground="white",
                  relief="flat", cursor="hand2").pack(side="bottom", fill="x", padx=14, pady=20, ipady=8)

        body = tk.Frame(root, bg=BG)
        body.pack(side="left", fill="both", expand=True)
        header = tk.Frame(body, bg=CARD, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="Overview", font=("Segoe UI", 18, "bold"), fg=INK, bg=CARD).pack(side="left", padx=28)
        tk.Label(header, text="DEMO ACCOUNT", font=("Segoe UI", 9, "bold"), fg=MUTED, bg=CARD).pack(side="right", padx=28)

        content = tk.Frame(body, bg=BG)
        content.pack(fill="both", expand=True, padx=28, pady=23)
        tk.Label(content, text="Good to see you, Demo Creator 👋", font=("Segoe UI", 19, "bold"), fg=INK, bg=BG).pack(anchor="w")
        tk.Label(content, text="Here’s how your creator account is doing.", font=("Segoe UI", 10), fg=MUTED, bg=BG).pack(anchor="w", pady=(4, 16))

        profile = tk.Frame(content, bg=CARD, highlightthickness=1, highlightbackground="#e9eaf0")
        profile.pack(fill="x")
        avatar = tk.Label(profile, text="D", font=("Segoe UI", 20, "bold"), fg="white", bg=ACCENT, width=3, height=1)
        avatar.pack(side="left", padx=(18, 13), pady=15)
        info = tk.Frame(profile, bg=CARD)
        info.pack(side="left", pady=14)
        tk.Label(info, text="Demo Creator", font=("Segoe UI", 12, "bold"), fg=INK, bg=CARD).pack(anchor="w")
        tk.Label(info, text="@demo.creator  ·  Lifestyle & fun", font=("Segoe UI", 9), fg=MUTED, bg=CARD).pack(anchor="w", pady=(3, 0))
        tk.Label(profile, text="PROFILE", font=("Segoe UI", 8, "bold"), fg=ACCENT, bg="#fff0f3", padx=10, pady=6).pack(side="right", padx=18)

        stats = tk.Frame(content, bg=BG)
        stats.pack(fill="x", pady=14)
        for title, value, note in [("Followers", "12.8K", "+8.2% this month"), ("Likes", "84.2K", "+12% this month"), ("Video views", "246K", "Last 30 days")]:
            box = tk.Frame(stats, bg=CARD, highlightthickness=1, highlightbackground="#e9eaf0")
            box.pack(side="left", fill="both", expand=True, padx=(0, 10))
            tk.Label(box, text=title, font=("Segoe UI", 9), fg=MUTED, bg=CARD).pack(anchor="w", padx=15, pady=(13, 2))
            tk.Label(box, text=value, font=("Segoe UI", 18, "bold"), fg=INK, bg=CARD).pack(anchor="w", padx=15)
            tk.Label(box, text=note, font=("Segoe UI", 8), fg="#15966a", bg=CARD).pack(anchor="w", padx=15, pady=(2, 13))

        tk.Label(content, text="Recent videos", font=("Segoe UI", 13, "bold"), fg=INK, bg=BG).pack(anchor="w", pady=(4, 9))
        videos = tk.Frame(content, bg=BG)
        videos.pack(fill="x")
        for symbol, title, views, color in [("☀", "A slow morning routine", "48.2K views", "#f6c66b"), ("♫", "My current favorite song", "32.7K views", "#b7a6ee"), ("✦", "Weekend little moments", "21.4K views", "#85d4c4")]:
            tile = tk.Frame(videos, bg=CARD, highlightthickness=1, highlightbackground="#e9eaf0")
            tile.pack(side="left", fill="both", expand=True, padx=(0, 10))
            tk.Label(tile, text=symbol, font=("Segoe UI", 24, "bold"), fg="white", bg=color, height=2).pack(fill="x", padx=9, pady=(9, 7))
            tk.Label(tile, text=title, font=("Segoe UI", 9, "bold"), fg=INK, bg=CARD, wraplength=185).pack(anchor="w", padx=12)
            tk.Label(tile, text=views, font=("Segoe UI", 8), fg=MUTED, bg=CARD).pack(anchor="w", padx=12, pady=(3, 12))

        tk.Label(content, text="Sample dashboard data · Not connected to TikTok", font=("Segoe UI", 8), fg=MUTED, bg=BG).pack(anchor="w", pady=(12, 0))

    def logout(self):
        self.current_user = None
        self.title("Creator Studio · Login")
        self.show_login()


if __name__ == "__main__":
    LoginApp().mainloop()
