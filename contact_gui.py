import tkinter as tk
from tkinter import messagebox

# Add Contact
def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()

    if name == "" or phone == "":
        messagebox.showwarning("⚠️ Error", "Fill all fields")
        return

    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror("❌ Invalid", "Phone must be exactly 10 digits")
        return

    try:
        with open("contacts.txt", "r") as file:
            contacts = file.readlines()
    except:
        contacts = []

    contact_list = []
    duplicate_found = False

    for contact in contacts:
        old_name, old_phone = contact.strip().split(",")

        if phone == old_phone:
            duplicate_found = True
            choice = messagebox.askyesno(
                "⚠️ Duplicate",
                f"Number exists for {old_name}\nUpdate it?"
            )
            if choice:
                contact_list.append((name, phone))
            else:
                return
        else:
            contact_list.append((old_name, old_phone))

    if not duplicate_found:
        contact_list.append((name, phone))

    contact_list.sort(key=lambda x: x[0].lower())

    with open("contacts.txt", "w") as file:
        for n, p in contact_list:
            file.write(f"{n},{p}\n")

    messagebox.showinfo("✅ Success", "Contact saved!")
    clear_fields()
    view_contacts()

# View Contacts
def view_contacts():
    for widget in list_frame.winfo_children():
        widget.destroy()

    try:
        with open("contacts.txt", "r") as file:
            contacts = file.readlines()

        if not contacts:
            tk.Label(list_frame, text="No contacts found", bg="#f5f6fa").pack()
            return

        for contact in contacts:
            name, phone = contact.strip().split(",")

            row = tk.Frame(list_frame, bg="white", bd=1, relief="solid")
            row.pack(fill="x", pady=5, padx=10)

            tk.Label(row, text=f"👤 {name}", bg="white", fg="#2f3640",
                     font=("Arial", 11, "bold"), width=18, anchor="w").pack(side="left", padx=5)

            tk.Label(row, text=f"📞 {phone}", bg="white", fg="#353b48",
                     width=15, anchor="w").pack(side="left")

            tk.Button(row, text="ℹ️", bg="#74b9ff", fg="white",
                      command=lambda n=name, p=phone: show_info(n, p)).pack(side="right", padx=5)

    except:
        tk.Label(list_frame, text="Error loading contacts", bg="#f5f6fa").pack()

# Info Window
def show_info(name, phone):
    win = tk.Toplevel(root)
    win.title("📇 Contact Info")
    win.geometry("300x230")
    win.configure(bg="#f5f6fa")

    tk.Label(win, text="📇 Contact Details", font=("Arial", 14, "bold"),
             bg="#f5f6fa", fg="#2f3640").pack(pady=10)

    tk.Label(win, text=f"👤 {name}", bg="#f5f6fa", fg="#2f3640",
             font=("Arial", 12)).pack(pady=5)

    tk.Label(win, text=f"📞 {phone}", bg="#f5f6fa", fg="#2f3640",
             font=("Arial", 12)).pack(pady=5)

    tk.Button(win, text="❌ Delete", bg="#ff7675", fg="white",
              width=15,
              command=lambda: confirm_action(name, "delete", win)).pack(pady=10)

    tk.Button(win, text="🚫 Block", bg="#a29bfe", fg="white",
              width=15,
              command=lambda: confirm_action(name, "block", win)).pack(pady=5)

# Delete / Block
def confirm_action(name, action, window):
    confirm = messagebox.askyesno("Confirm", f"Are you sure you want to {action} {name}?")

    if not confirm:
        return

    try:
        with open("contacts.txt", "r") as file:
            contacts = file.readlines()

        new_list = []

        for contact in contacts:
            n, p = contact.strip().split(",")
            if n.lower() != name.lower():
                new_list.append(contact)

        with open("contacts.txt", "w") as file:
            file.writelines(new_list)

        messagebox.showinfo("Success", f"{name} {action}ed!")
        window.destroy()
        view_contacts()

    except:
        messagebox.showerror("Error", "Something went wrong")

# Clear
def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("📱 Contact Manager")
root.geometry("500x550")
root.configure(bg="#f5f6fa")

tk.Label(root, text="📞 Contact Manager", font=("Arial", 18, "bold"),
         bg="#f5f6fa", fg="#2f3640").pack(pady=10)

frame = tk.Frame(root, bg="white", padx=10, pady=10, bd=1, relief="solid")
frame.pack(pady=10)

tk.Label(frame, text="👤 Name", bg="white").grid(row=0, column=0)
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="📞 Phone", bg="white").grid(row=1, column=0)
phone_entry = tk.Entry(frame)
phone_entry.grid(row=1, column=1)

btn_frame = tk.Frame(root, bg="#f5f6fa")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="➕ Add", bg="#55efc4", fg="black",
          width=12, command=add_contact).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="📋 View", bg="#81ecec", fg="black",
          width=12, command=view_contacts).grid(row=0, column=1, padx=5)

list_frame = tk.Frame(root, bg="#f5f6fa")
list_frame.pack(fill="both", expand=True)

root.mainloop()