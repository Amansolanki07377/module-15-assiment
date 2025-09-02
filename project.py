import tkinter as tk
from tkinter import messagebox, Text, Listbox
import os

# ----- Classes -----
class User:
    def __init__(self, name):
        self.name = name

class Post:
    def __init__(self, user, title, content):
        self.user = user
        self.title = title
        self.content = content

    def get_filename(self):
        return f"{self.user}_{self.title}.txt"

    def save_to_file(self):
        try:
            with open(self.get_filename(), "w", encoding="utf-8") as f:
                f.write(f"User: {self.user}\n")
                f.write(f"Title: {self.title}\n")
                f.write("Content:\n")
                f.write(self.content)
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Could not save post: {e}")
            return False

# ----- GUI App -----
class MiniBlogApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MiniBlog App")

        # Labels & Entries
        tk.Label(root, text="Name:").grid(row=0, column=0, sticky="w")
        self.name_entry = tk.Entry(root, width=30)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(root, text="Title:").grid(row=1, column=0, sticky="w")
        self.title_entry = tk.Entry(root, width=30)
        self.title_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(root, text="Content:").grid(row=2, column=0, sticky="nw")
        self.content_text = Text(root, width=40, height=10)
        self.content_text.grid(row=2, column=1, padx=5, pady=5)

        # Buttons
        tk.Button(root, text="Save Post", command=self.save_post).grid(row=3, column=1, sticky="e", pady=5)
        tk.Button(root, text="Load Posts", command=self.load_posts).grid(row=4, column=1, sticky="e", pady=5)

        # Listbox to show saved posts
        tk.Label(root, text="Saved Posts:").grid(row=5, column=0, sticky="nw")
        self.post_listbox = Listbox(root, width=40, height=8)
        self.post_listbox.grid(row=5, column=1, padx=5, pady=5)
        self.post_listbox.bind("<<ListboxSelect>>", self.view_post)

    def save_post(self):
        name = self.name_entry.get().strip()
        title = self.title_entry.get().strip()
        content = self.content_text.get("1.0", tk.END).strip()

        if not name or not title or not content:
            messagebox.showwarning("Warning", "All fields are required!")
            return

        user = User(name)
        post = Post(user.name, title, content)

        if post.save_to_file():
            messagebox.showinfo("Success", "Post saved successfully!")
            self.load_posts()

    def load_posts(self):
        self.post_listbox.delete(0, tk.END)
        for file in os.listdir():
            if file.endswith(".txt"):
                self.post_listbox.insert(tk.END, file)

    def view_post(self, event):
        try:
            selected_file = self.post_listbox.get(self.post_listbox.curselection())
            with open(selected_file, "r", encoding="utf-8") as f:
                content = f.read()
            messagebox.showinfo("Post Content", content)
        except Exception:
            pass

# ----- Run App -----
if __name__ == "__main__":
    root = tk.Tk()
    app = MiniBlogApp(root)
    root.mainloop()
