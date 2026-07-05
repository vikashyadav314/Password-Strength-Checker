import tkinter as tk
from tkinter import ttk
import password_checker

class PasswordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Shield")
        
        # Center the window on the screen
        window_width = 500
        window_height = 650
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        center_x = int(screen_width / 2 - window_width / 2)
        center_y = int(screen_height / 2 - window_height / 2)
        self.root.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")
        self.root.resizable(False, False)
        
        # Style definition
        self.bg_main = "#121212"       # Dark background
        self.bg_card = "#1E1E1E"       # Slightly lighter dark for cards
        self.bg_input = "#2A2A2A"      # Grey for input fields
        self.fg_primary = "#FFFFFF"    # White text
        self.fg_secondary = "#A0A0A0"  # Muted grey text
        self.color_accent = "#3B82F6"  # Blue accent
        self.color_accent_hover = "#2563EB"
        
        self.root.configure(bg=self.bg_main)
        
        # Variables
        self.password_var = tk.StringVar()
        self.password_var.trace_add("write", self.on_password_change)
        self.hide_password = True
        self.gen_length = tk.IntVar(value=14)
        
        self.setup_ui()
        
    def setup_ui(self):
        # --- HEADER AREA ---
        header_frame = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=25)
        header_frame.pack(fill="x")
        
        logo_label = tk.Label(
            header_frame, 
            text="🛡️", 
            font=("Segoe UI", 36), 
            bg=self.bg_main, 
            fg=self.color_accent
        )
        logo_label.pack()
        
        title_label = tk.Label(
            header_frame, 
            text="Password Strength Shield", 
            font=("Segoe UI", 18, "bold"), 
            bg=self.bg_main, 
            fg=self.fg_primary
        )
        title_label.pack(pady=(5, 2))
        
        subtitle_label = tk.Label(
            header_frame, 
            text="Secure your digital identity with robust passwords", 
            font=("Segoe UI", 10), 
            bg=self.bg_main, 
            fg=self.fg_secondary
        )
        subtitle_label.pack()

        # --- MAIN CARD ---
        card = tk.Frame(self.root, bg=self.bg_card, bd=0, highlightthickness=0)
        card.pack(fill="both", expand=True, padx=25, pady=(0, 25))
        
        # Toast notification for copied status (initially hidden)
        self.toast_label = tk.Label(
            card,
            text="📋 Password copied to clipboard!",
            font=("Segoe UI", 10, "bold"),
            bg="#2E7D32",
            fg="#FFFFFF",
            pady=6
        )
        # We will place/hide this dynamically
        
        # Password Entry Label
        input_label = tk.Label(
            card, 
            text="ENTER PASSWORD", 
            font=("Segoe UI", 9, "bold"), 
            bg=self.bg_card, 
            fg=self.fg_secondary
        )
        input_label.pack(anchor="w", padx=25, pady=(20, 5))
        
        # Entry Container (for customized border styling)
        entry_container = tk.Frame(card, bg=self.bg_input, padx=2, pady=2)
        entry_container.pack(fill="x", padx=25)
        
        self.password_entry = tk.Entry(
            entry_container, 
            textvariable=self.password_var,
            font=("Consolas", 13), 
            bg=self.bg_input, 
            fg=self.fg_primary,
            bd=0, 
            insertbackground=self.fg_primary,
            show="*"
        )
        self.password_entry.pack(side="left", fill="x", expand=True, padx=8, pady=8)
        
        self.toggle_btn = tk.Button(
            entry_container,
            text="👁️",
            font=("Segoe UI", 11),
            bg=self.bg_input,
            fg=self.fg_secondary,
            activebackground=self.bg_input,
            activeforeground=self.fg_primary,
            bd=0,
            cursor="hand2",
            command=self.toggle_password_visibility
        )
        self.toggle_btn.pack(side="right", padx=8)

        # --- STRENGTH METER ---
        meter_label = tk.Label(
            card, 
            text="STRENGTH", 
            font=("Segoe UI", 9, "bold"), 
            bg=self.bg_card, 
            fg=self.fg_secondary
        )
        meter_label.pack(anchor="w", padx=25, pady=(20, 5))
        
        # Custom Progress Bar (Sleek Canvas/Frame)
        self.bar_container = tk.Frame(card, bg="#2D2D2D", height=8)
        self.bar_container.pack(fill="x", padx=25)
        self.bar_container.pack_propagate(False) # lock height
        
        self.bar_fill = tk.Frame(self.bar_container, bg="#FF4D4D", height=8)
        self.bar_fill.place(x=0, y=0, relwidth=0.0, relheight=1.0)
        
        # Strength Level Label & Details
        self.strength_desc = tk.Label(
            card, 
            text="Very Weak", 
            font=("Segoe UI", 11, "bold"), 
            bg=self.bg_card, 
            fg="#FF4D4D"
        )
        self.strength_desc.pack(anchor="w", padx=25, pady=(5, 10))

        # --- CRITERIA CHECKLIST ---
        checklist_frame = tk.Frame(card, bg=self.bg_card)
        checklist_frame.pack(fill="x", padx=25, pady=5)
        
        self.criteria_widgets = {}
        criteria_list = [
            ("length", "At least 8 characters"),
            ("lowercase", "At least one lowercase letter"),
            ("uppercase", "At least one uppercase letter"),
            ("digit", "At least one number"),
            ("special", "At least one special character (!@#$ etc.)")
        ]
        
        for key, text in criteria_list:
            lbl = tk.Label(
                checklist_frame, 
                text=f"✗  {text}", 
                font=("Segoe UI", 10), 
                bg=self.bg_card, 
                fg="#EF5350",
                anchor="w"
            )
            lbl.pack(fill="x", pady=3)
            self.criteria_widgets[key] = lbl

        # --- GENERATOR SECTION ---
        separator = tk.Frame(card, bg="#2D2D2D", height=1)
        separator.pack(fill="x", padx=25, pady=20)
        
        gen_title = tk.Label(
            card, 
            text="GENERATE SECURE PASSWORD", 
            font=("Segoe UI", 9, "bold"), 
            bg=self.bg_card, 
            fg=self.fg_secondary
        )
        gen_title.pack(anchor="w", padx=25, pady=(0, 10))
        
        slider_frame = tk.Frame(card, bg=self.bg_card)
        slider_frame.pack(fill="x", padx=25)
        
        self.slider_label = tk.Label(
            slider_frame,
            text="Length: 14",
            font=("Segoe UI", 10),
            bg=self.bg_card,
            fg=self.fg_primary
        )
        self.slider_label.pack(side="left")
        
        # Style the Scale/Slider to fit the dark theme
        self.slider = tk.Scale(
            slider_frame, 
            from_=8, 
            to=24, 
            orient="horizontal", 
            variable=self.gen_length,
            showvalue=False,
            bg=self.bg_card,
            fg=self.fg_primary,
            troughcolor="#2D2D2D",
            activebackground=self.color_accent,
            highlightthickness=0,
            bd=0,
            command=self.on_slider_move
        )
        self.slider.pack(side="right", fill="x", expand=True, padx=(15, 0))
        
        # Generate Button
        self.gen_btn = tk.Button(
            card,
            text="Generate & Copy Password",
            font=("Segoe UI", 11, "bold"),
            bg=self.color_accent,
            fg=self.fg_primary,
            activebackground=self.color_accent_hover,
            activeforeground=self.fg_primary,
            bd=0,
            pady=10,
            cursor="hand2",
            command=self.generate_and_copy
        )
        self.gen_btn.pack(fill="x", padx=25, pady=(20, 20))
        
        # Bind hover effects to standard buttons
        self.gen_btn.bind("<Enter>", lambda e: self.gen_btn.configure(bg=self.color_accent_hover))
        self.gen_btn.bind("<Leave>", lambda e: self.gen_btn.configure(bg=self.color_accent))
        
    def toggle_password_visibility(self):
        if self.hide_password:
            self.password_entry.configure(show="")
            self.toggle_btn.configure(text="🙈", fg=self.fg_primary)
            self.hide_password = False
        else:
            self.password_entry.configure(show="*")
            self.toggle_btn.configure(text="👁️", fg=self.fg_secondary)
            self.hide_password = True
            
    def on_slider_move(self, val):
        self.slider_label.configure(text=f"Length: {val}")
        
    def on_password_change(self, *args):
        password = self.password_var.get()
        if not password:
            # Reset indicators to default/empty state
            self.bar_fill.place(relwidth=0.0)
            self.strength_desc.configure(text="Very Weak", fg="#FF4D4D")
            for lbl in self.criteria_widgets.values():
                # Extract description text without prefix
                txt = lbl.cget("text")[3:]
                lbl.configure(text=f"✗  {txt}", fg="#EF5350")
            return
            
        result = password_checker.check_strength(password)
        
        # Update progress bar fill and color
        self.bar_fill.place(relwidth=result["score"] / 5.0)
        self.bar_fill.configure(bg=result["color"])
        
        # Update strength description text and color
        self.strength_desc.configure(text=result["rating"], fg=result["color"])
        
        # Update checklist labels
        for key, met in result["criteria"].items():
            lbl = self.criteria_widgets[key]
            txt = lbl.cget("text")[3:]
            if met:
                lbl.configure(text=f"✓  {txt}", fg="#4CAF50")
            else:
                lbl.configure(text=f"✗  {txt}", fg="#EF5350")
                
    def generate_and_copy(self):
        length = self.gen_length.get()
        strong_pw = password_checker.generate_password(length)
        
        # Update entry field (this automatically triggers strength checker)
        self.password_var.set(strong_pw)
        
        # Copy to clipboard
        self.root.clipboard_clear()
        self.root.clipboard_append(strong_pw)
        self.root.update()
        
        # Show toast notification
        self.show_toast()
        
    def show_toast(self):
        self.toast_label.place(relx=0.5, y=10, anchor="n", relwidth=0.9)
        self.root.after(2000, self.hide_toast)
        
    def hide_toast(self):
        self.toast_label.place_forget()

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()
