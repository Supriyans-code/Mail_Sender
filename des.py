import smtplib
from tkinter import *
from tkinter import messagebox, ttk

def send_email():
    sender = entry_sender.get()
    password = entry_password.get()
    receiver = entry_receiver.get()
    message = entry_message.get("1.0", END)

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, message)
        server.quit()
        messagebox.showinfo("Success", "Email sent successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email.\n\n{e}")

# GUI Setup
window = Tk()
window.title("Professional Mail Sender")
window.geometry("600x500")
window.configure(bg="#AEEA94")

title_label = Label(window, text="Email Sender Application", font=("Helvetica", 18, "bold"), bg="#F5F5F5", fg="#333")
title_label.pack(pady=20)

# Create main frame
main_frame = Frame(window, bg="#FFFFFF", bd=2, relief=RIDGE)
main_frame.pack(padx=30, pady=10, fill=BOTH, expand=True)

# Gmail
Label(main_frame, text="Your Gmail:", font=("Helvetica", 12), bg="#FFFFFF").grid(row=0, column=0, sticky=W, padx=10, pady=10)
entry_sender = Entry(main_frame, font=("Helvetica", 12), width=40)
entry_sender.grid(row=0, column=1, padx=10, pady=10)

# Password
Label(main_frame, text="App Password:", font=("Helvetica", 12), bg="#FFFFFF").grid(row=1, column=0, sticky=W, padx=10, pady=10)
entry_password = Entry(main_frame, show="*", font=("Helvetica", 12), width=40)
entry_password.grid(row=1, column=1, padx=10, pady=10)

# Receiver
Label(main_frame, text="Receiver's Email:", font=("Helvetica", 12), bg="#FFFFFF").grid(row=2, column=0, sticky=W, padx=10, pady=10)
entry_receiver = Entry(main_frame, font=("Helvetica", 12), width=40)
entry_receiver.grid(row=2, column=1, padx=10, pady=10)

# Message
Label(main_frame, text="Message:", font=("Helvetica", 12), bg="#FFFFFF").grid(row=3, column=0, sticky=NW, padx=10, pady=10)
entry_message = Text(main_frame, font=("Helvetica", 12), width=40, height=8)
entry_message.grid(row=3, column=1, padx=10, pady=10)

# Send Button
send_button = Button(window, text="Send Email", font=("Helvetica", 12, "bold"), bg="#4CAF50", fg="white", width=20, command=send_email)
send_button.pack(pady=20)

window.mainloop()