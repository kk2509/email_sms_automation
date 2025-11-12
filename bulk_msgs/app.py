import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import csv
from email_sender import send_email
from sms_sender import send_sms

def select_file():
    file_path = filedialog.askopenfilename(
        title="Select CSV File", 
        filetypes=[("CSV files", "*.csv")]
    )
    entry_file.delete(0, tk.END)
    entry_file.insert(0, file_path)

def send_messages():
    file_path = entry_file.get()
    if not file_path:
        messagebox.showerror("Error", "Please select a CSV file first!")
        return

    mode = selected_mode.get()
    log_box.insert(tk.END, f"Starting {mode} sending...\n")

    try:
        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = row.get('name')
                contact = row.get('email') if mode == "Email" else row.get('phone')

                message = f"Hi {name}, this is an automated {mode.lower()} from Python!"
                success = False

                if mode == "Email":
                    success = send_email("Automated Update", message, contact)
                else:
                    success = send_sms(message, contact)

                status = "✅ Sent" if success else "❌ Failed"
                log_box.insert(tk.END, f"{status} → {name} ({contact})\n")
                log_box.yview(tk.END)

        messagebox.showinfo("Done", f"All {mode}s processed successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to process file: {e}")

# ---- Tkinter UI ----
window = tk.Tk()
window.title("Email & SMS Automation Tool")
window.geometry("600x450")
window.config(bg="#E6E6FA")

selected_mode = tk.StringVar(value="Email")

# File selector
tk.Label(window, text="Select Recipient CSV:", bg="#E6E6FA", font=("Arial", 11)).pack(pady=5)
entry_file = tk.Entry(window, width=50)
entry_file.pack()
tk.Button(window, text="Browse", command=select_file, bg="#9370DB", fg="white", font=("Arial", 10)).pack(pady=5)

# Mode selection
frame_mode = tk.Frame(window, bg="#E6E6FA")
frame_mode.pack(pady=10)
tk.Label(frame_mode, text="Choose Mode:", bg="#E6E6FA", font=("Arial", 11)).pack(side=tk.LEFT)
tk.Radiobutton(frame_mode, text="Email", variable=selected_mode, value="Email", bg="#E6E6FA").pack(side=tk.LEFT)
tk.Radiobutton(frame_mode, text="SMS", variable=selected_mode, value="SMS", bg="#E6E6FA").pack(side=tk.LEFT)

# Send button
tk.Button(window, text="Send Messages", command=send_messages, bg="#6A0DAD", fg="white", font=("Arial", 11, "bold")).pack(pady=10)

# Log box
tk.Label(window, text="Logs:", bg="#E6E6FA", font=("Arial", 11)).pack()
log_box = scrolledtext.ScrolledText(window, width=70, height=10, wrap=tk.WORD)
log_box.pack(padx=10, pady=5)

window.mainloop()
