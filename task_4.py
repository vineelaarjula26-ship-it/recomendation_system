
import tkinter as tk
import pandas as pd

# ==========================
# MOVIE DATA
# ==========================
data = {
    "Movie": [
        "Avatar",
        "Titanic",
        "Avengers",
        "Iron Man",
        "The Notebook",
        "Inception",
        "Interstellar",
        "Batman Begins",
        "The Dark Knight",
        "Joker"
    ],
    "Genre": [
        "Action Adventure Sci-Fi",
        "Romance Drama",
        "Action Adventure Superhero",
        "Action Superhero Sci-Fi",
        "Romance Drama",
        "Sci-Fi Thriller",
        "Sci-Fi Adventure Drama",
        "Action Superhero",
        "Action Superhero Crime",
        "Crime Drama Thriller"
    ]
}

df = pd.DataFrame(data)

# ==========================
# FUNCTIONS
# ==========================
def add_message(text, sender):
    frame = tk.Frame(chat_frame, bg="#0B1F3A")

    if sender == "user":
        msg = tk.Label(
            frame,
            text=text,
            bg="#0078FF",
            fg="white",
            font=("Segoe UI", 11),
            padx=12,
            pady=8,
            wraplength=300,
            justify="left"
        )
        msg.pack(anchor="e", padx=10, pady=4)

    else:
        msg = tk.Label(
            frame,
            text=text,
            bg="#1E3A5F",
            fg="white",
            font=("Segoe UI", 11),
            padx=12,
            pady=8,
            wraplength=300,
            justify="left"
        )
        msg.pack(anchor="w", padx=10, pady=4)

    frame.pack(fill="x")
    canvas.update_idletasks()
    canvas.yview_moveto(1.0)

def send_message():
    genre = entry.get().strip()

    if not genre:
        return

    add_message(genre, "user")

    results = []

    for i in range(len(df)):
        if genre.lower() in df["Genre"][i].lower():
            results.append(df["Movie"][i])

    if results:
        response = "🎬 Recommended Movies:\n\n" + "\n".join(results)
    else:
        response = "❌ No movies found."

    add_message(response, "bot")

    entry.delete(0, tk.END)

# ==========================
# WINDOW
# ==========================
root = tk.Tk()
root.title("Movie Chat Messenger")
root.geometry("700x650")
root.configure(bg="#0B1F3A")

# HEADER
header = tk.Label(
    root,
    text="🎬 Movie Chat Messenger",
    bg="#102A4C",
    fg="white",
    font=("Segoe UI", 16, "bold"),
    pady=12
)
header.pack(fill="x")

# CHAT AREA
canvas = tk.Canvas(
    root,
    bg="#0B1F3A",
    highlightthickness=0
)

scrollbar = tk.Scrollbar(root, command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

chat_frame = tk.Frame(canvas, bg="#0B1F3A")
canvas.create_window((0, 0), window=chat_frame, anchor="nw")

def configure_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

chat_frame.bind("<Configure>", configure_scroll)

# Welcome Message
add_message(
    "Hello 👋\nEnter a movie genre like Action, Romance, Sci-Fi, Drama, Crime or Superhero.",
    "bot"
)

# INPUT AREA
bottom = tk.Frame(root, bg="#102A4C")
bottom.pack(fill="x")

entry = tk.Entry(
    bottom,
    font=("Segoe UI", 12),
    bg="#1E3A5F",
    fg="white",
    insertbackground="white",
    relief="flat"
)

entry.pack(side="left", fill="x", expand=True, padx=10, pady=10)

send_btn = tk.Button(
    bottom,
    text="➤",
    font=("Segoe UI", 14, "bold"),
    bg="#0078FF",
    fg="white",
    relief="flat",
    command=send_message
)

send_btn.pack(side="right", padx=10, pady=10)

entry.bind("<Return>", lambda e: send_message())

root.mainloop()

