
import tkinter as tk
from tkinter import ttk, messagebox

from password_checker import check_password
from password_generator import generate_password


class PasswordAnalyzer:

    def __init__(self, root):

        self.root = root
        self.root.title("Password Strength Analyzer")
        self.root.geometry("650x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4f6f9")

        self.show_password = tk.BooleanVar(value=False)

        self.create_interface()

    def create_interface(self):

        title = tk.Label(
            self.root,
            text="PASSWORD STRENGTH ANALYZER",
            font=("Arial", 19, "bold"),
            bg="#f4f6f9",
            fg="#172b4d"
        )
        title.pack(pady=(25, 5))

        subtitle = tk.Label(
            self.root,
            text="Evaluate your password security",
            font=("Arial", 11),
            bg="#f4f6f9",
            fg="#64748b"
        )
        subtitle.pack(pady=(0, 25))

        input_frame = tk.Frame(
            self.root,
            bg="white",
            padx=25,
            pady=20,
            highlightbackground="#dce2ea",
            highlightthickness=1
        )
        input_frame.pack(
            padx=35,
            fill="x"
        )

        tk.Label(
            input_frame,
            text="Enter Password",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#172b4d"
        ).pack(anchor="w", pady=(0, 10))

        self.password_entry = tk.Entry(
            input_frame,
            font=("Arial", 13),
            show="*",
            relief="solid",
            bd=1,
            width=45
        )
        self.password_entry.pack(
            fill="x",
            ipady=8
        )

        self.password_entry.bind(
            "<Return>",
            lambda event: self.analyze_password()
        )

        show_check = tk.Checkbutton(
            input_frame,
            text="Show Password",
            variable=self.show_password,
            command=self.toggle_password,
            bg="white",
            font=("Arial", 10),
            activebackground="white"
        )
        show_check.pack(anchor="w", pady=8)

        button_frame = tk.Frame(
            input_frame,
            bg="white"
        )
        button_frame.pack(fill="x", pady=12)

        analyze_button = tk.Button(
            button_frame,
            text="Analyze Password",
            command=self.analyze_password,
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=9
        )
        analyze_button.pack(
            side="left",
            expand=True,
            fill="x",
            padx=(0, 5)
        )

        generate_button = tk.Button(
            button_frame,
            text="Generate Password",
            command=self.create_password,
            bg="#0f766e",
            fg="white",
            activebackground="#115e59",
            activeforeground="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=9
        )
        generate_button.pack(
            side="left",
            expand=True,
            fill="x",
            padx=(5, 0)
        )

        result_frame = tk.Frame(
            self.root,
            bg="white",
            padx=25,
            pady=20,
            highlightbackground="#dce2ea",
            highlightthickness=1
        )
        result_frame.pack(
            padx=35,
            pady=20,
            fill="both",
            expand=True
        )

        tk.Label(
            result_frame,
            text="Analysis Result",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#172b4d"
        ).pack(anchor="w")

        self.strength_label = tk.Label(
            result_frame,
            text="Enter a password to begin",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#64748b"
        )
        self.strength_label.pack(
            anchor="w",
            pady=12
        )

        self.progress = ttk.Progressbar(
            result_frame,
            orient="horizontal",
            length=500,
            mode="determinate",
            maximum=8
        )
        self.progress.pack(fill="x", pady=5)

        self.score_label = tk.Label(
            result_frame,
            text="Score: 0/8",
            font=("Arial", 10),
            bg="white",
            fg="#64748b"
        )
        self.score_label.pack(anchor="e")

        tk.Label(
            result_frame,
            text="Suggestions for improvement",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#172b4d"
        ).pack(anchor="w", pady=(18, 8))

        self.suggestion_box = tk.Text(
            result_frame,
            height=7,
            font=("Arial", 10),
            bg="#f8fafc",
            fg="#334155",
            relief="flat",
            wrap="word",
            padx=10,
            pady=10,
            state="disabled"
        )
        self.suggestion_box.pack(fill="both", expand=True)

        footer = tk.Label(
            self.root,
            text="Password Strength Analyzer | Python Project",
            font=("Arial", 9),
            bg="#f4f6f9",
            fg="#94a3b8"
        )
        footer.pack(pady=(0, 12))

    def toggle_password(self):

        if self.show_password.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    def analyze_password(self):

        password = self.password_entry.get()

        if not password:
            messagebox.showwarning(
                "Input Required",
                "Please enter a password first."
            )
            return

        result = check_password(password)

        strength = result["strength"]
        score = result["score"]

        colors = {
            "Very Weak": "#dc2626",
            "Weak": "#ea580c",
            "Moderate": "#d97706",
            "Strong": "#16a34a",
            "Very Strong": "#15803d"
        }

        self.strength_label.config(
            text=f"Password Strength: {strength}",
            fg=colors[strength]
        )

        self.progress["value"] = score

        self.score_label.config(
            text=f"Score: {score}/8"
        )

        self.suggestion_box.config(state="normal")
        self.suggestion_box.delete("1.0", tk.END)

        for suggestion in result["suggestions"]:
            self.suggestion_box.insert(
                tk.END,
                "• " + suggestion + "\n\n"
            )

        self.suggestion_box.config(state="disabled")

    def create_password(self):

        try:
            new_password = generate_password(16)

            self.password_entry.delete(0, tk.END)
            self.password_entry.insert(0, new_password)

            self.analyze_password()

            self.root.clipboard_clear()
            self.root.clipboard_append(new_password)

            messagebox.showinfo(
                "Password Generated",
                "A strong random password has been generated "
                "and copied to your clipboard.\n\n"
                "Store it safely in a password manager."
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to generate password: {error}"
            )


if __name__ == "__main__":

    root = tk.Tk()

    app = PasswordAnalyzer(root)

    root.mainloop()
