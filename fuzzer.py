import random
import string
import tkinter as tk
from target import login, search

# Random generator
def random_string(length):
    return ''.join(random.choice(string.ascii_letters + string.digits + "!@#$%^&*") for _ in range(length))

# Fuzz login
def fuzz_login():
    output.delete("1.0", tk.END)
    for i in range(50):
        username = random_string(random.randint(1, 20))
        password = random_string(random.randint(1, 20))
        try:
            login(username, password)
            output.insert(tk.END, f"Login Test {i}: OK\n")
        except Exception as e:
            output.insert(tk.END, f"Login Test {i}: CRASH - {e}\n")

# Fuzz search
def fuzz_search():
    output.delete("1.0", tk.END)
    for i in range(50):
        query = random_string(random.randint(0, 25))
        try:
            search(query)
            output.insert(tk.END, f"Search Test {i}: OK\n")
        except Exception as e:
            output.insert(tk.END, f"Search Test {i}: CRASH - {e}\n")

# GUI
root = tk.Tk()
root.title("Fuzz Testing Tool")

tk.Label(root, text="Fuzz Testing Tool", font=("Arial", 16)).pack()

tk.Button(root, text="Run Login Fuzzing", command=fuzz_login).pack(pady=5)
tk.Button(root, text="Run Search Fuzzing", command=fuzz_search).pack(pady=5)

output = tk.Text(root, height=15, width=50)
output.pack()

root.mainloop()