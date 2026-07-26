import tkinter as tk
from tkinter import ttk

# Dark & Light Color Tokens
COLORS = {
    "dark": {
        "bg_primary": "#0F172A",        # Slate 900
        "bg_secondary": "#1E293B",      # Slate 800
        "bg_card": "#334155",           # Slate 700
        "text_primary": "#F8FAFC",      # Slate 50
        "text_secondary": "#94A3B8",    # Slate 400
        "accent_purple": "#7C3AED",     # Violet 600
        "accent_blue": "#00F0FF",       # Neon Blue
        "accent_green": "#10B981",      # Emerald 500
        "accent_red": "#EF4444",        # Red 500
        "border": "#475569"             # Slate 600
    },
    "light": {
        "bg_primary": "#F8FAFC",
        "bg_secondary": "#FFFFFF",
        "bg_card": "#F1F5F9",
        "text_primary": "#0F172A",
        "text_secondary": "#64748B",
        "accent_purple": "#6D28D9",
        "accent_blue": "#0284C7",
        "accent_green": "#059669",
        "accent_red": "#DC2626",
        "border": "#E2E8F0"
    }
}

CURRENT_THEME = "dark"

def get_color(key: str) -> str:
    return COLORS[CURRENT_THEME].get(key, "#000000")

def apply_ttk_theme(root: tk.Tk):
    """
    Applies custom high-contrast TTK styling tokens for modern macOS/Windows desktop rendering.
    """
    style = ttk.Style(root)
    if "clam" in style.theme_names():
        style.theme_use("clam")

    c = COLORS[CURRENT_THEME]

    # Treeview Styling
    style.configure(
        "Treeview",
        background=c["bg_secondary"],
        foreground=c["text_primary"],
        fieldbackground=c["bg_secondary"],
        bordercolor=c["border"],
        rowheight=32,
        font=("Segoe UI", 10)
    )

    style.configure(
        "Treeview.Heading",
        background=c["bg_card"],
        foreground=c["text_primary"],
        font=("Segoe UI", 10, "bold"),
        relief="flat"
    )

    style.map("Treeview", background=[("selected", c["accent_purple"])], foreground=[("selected", "#FFFFFF")])

    # Scrollbar
    style.configure("TScrollbar", background=c["bg_card"], troughcolor=c["bg_primary"])
