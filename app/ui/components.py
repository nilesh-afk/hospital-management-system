import tkinter as tk
from app.ui.theme import get_color

class StatCard(tk.Frame):
    """
    Modern glassmorphic analytics card widget.
    """
    def __init__(self, parent, title: str, value: str, accent_color: str = None, **kwargs):
        bg = get_color("bg_secondary")
        border = accent_color or get_color("accent_purple")
        super().__init__(parent, bg=bg, bd=2, relief=tk.RIDGE, padx=16, pady=16, **kwargs)

        self.title_label = tk.Label(
            self,
            text=title.upper(),
            font=("Segoe UI", 9, "bold"),
            fg=get_color("text_secondary"),
            bg=bg
        )
        self.title_label.pack(anchor="w")

        self.value_label = tk.Label(
            self,
            text=str(value),
            font=("Segoe UI", 24, "bold"),
            fg=border,
            bg=bg
        )
        self.value_label.pack(anchor="w", pady=(4, 0))

    def update_value(self, new_val: str):
        self.value_label.config(text=str(new_val))


class ToastNotification:
    """
    Non-blocking Toast Popup Notification for desktop UI feedback.
    """
    @staticmethod
    def show(root: tk.Tk, message: str, is_error: bool = False):
        toast = tk.Toplevel(root)
        toast.overrideredirect(True)
        bg = get_color("accent_red") if is_error else get_color("accent_green")
        fg = "#FFFFFF"

        # Position at top right of main window
        x = root.winfo_x() + root.winfo_width() - 320
        y = root.winfo_y() + 60
        toast.geometry(f"300x50+{x}+{y}")
        toast.configure(bg=bg)

        lbl = tk.Label(
            toast,
            text=message,
            font=("Segoe UI", 10, "bold"),
            fg=fg,
            bg=bg,
            wraplength=280,
            padx=10,
            pady=10
        )
        lbl.pack(expand=True, fill=tk.BOTH)

        # Auto dismiss after 2.5 seconds
        root.after(2500, toast.destroy)


class CanvasChart(tk.Canvas):
    """
    Custom Lightweight Tkinter Canvas Bar Chart for Data Visualization.
    """
    def __init__(self, parent, data: dict, title: str = "Analytics", width=400, height=220, **kwargs):
        bg = get_color("bg_secondary")
        super().__init__(parent, width=width, height=height, bg=bg, highlightthickness=0, **kwargs)
        self.data = data
        self.title = title
        self.draw_chart()

    def draw_chart(self):
        self.delete("all")
        bg = get_color("bg_secondary")
        fg = get_color("text_primary")
        accent = get_color("accent_blue")

        # Draw Title
        self.create_text(20, 20, text=self.title, font=("Segoe UI", 11, "bold"), fill=fg, anchor="w")

        if not self.data:
            self.create_text(200, 110, text="No Data Available", font=("Segoe UI", 10), fill=get_color("text_secondary"))
            return

        max_val = max(self.data.values()) if max(self.data.values()) > 0 else 1
        items = list(self.data.items())
        bar_width = 40
        spacing = 25
        start_x = 50
        max_bar_height = 120
        base_y = 180

        for i, (label, val) in enumerate(items[:5]): # Top 5
            x = start_x + i * (bar_width + spacing)
            h = int((val / max_val) * max_bar_height)
            y = base_y - h

            # Draw Bar
            self.create_rectangle(x, y, x + bar_width, base_y, fill=accent, outline="")
            # Draw Value above
            self.create_text(x + bar_width/2, y - 10, text=str(val), font=("Segoe UI", 9, "bold"), fill=fg)
            # Draw Label below
            self.create_text(x + bar_width/2, base_y + 15, text=str(label), font=("Segoe UI", 8), fill=get_color("text_secondary"))
