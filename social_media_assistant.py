import tkinter as tk
from tkinter import scrolledtext

history = []

def chat(user_message):
    history.append({"role": "user", "content": user_message})
    reply = "This is a demo response. Connect your Anthropic API key to enable real AI responses."
    history.append({"role": "assistant", "content": reply})
    return reply

def send_message():
    user_input = input_field.get("1.0", tk.END).strip()
    if not user_input:
        return
    input_field.delete("1.0", tk.END)
    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, f"You: {user_input}\n\n", "user")
    chat_display.config(state=tk.DISABLED)
    chat_display.yview(tk.END)

    reply = chat(user_input)

    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, f"AI: {reply}\n\n", "ai")
    chat_display.config(state=tk.DISABLED)
    chat_display.yview(tk.END)

def on_enter(event):
    send_message()
    return "break"

# --- GUI Setup ---
root = tk.Tk()
root.title("Social Media Assistant")
root.geometry("700x600")
root.configure(bg="#1e1e2e")

title = tk.Label(root, text="📱 Social Media Assistant", font=("Helvetica", 16, "bold"),
                 bg="#1e1e2e", fg="#cdd6f4")
title.pack(pady=10)

chat_display = scrolledtext.ScrolledText(root, state=tk.DISABLED, wrap=tk.WORD,
                                          bg="#181825", fg="#cdd6f4", font=("Helvetica", 11),
                                          relief=tk.FLAT, padx=10, pady=10)
chat_display.tag_config("user", foreground="#89b4fa")
chat_display.tag_config("ai", foreground="#a6e3a1")
chat_display.pack(padx=15, pady=5, fill=tk.BOTH, expand=True)

input_frame = tk.Frame(root, bg="#1e1e2e")
input_frame.pack(padx=15, pady=10, fill=tk.X)

input_field = tk.Text(input_frame, height=3, font=("Helvetica", 11),
                      bg="#313244", fg="#cdd6f4", relief=tk.FLAT,
                      insertbackground="white", padx=8, pady=8)
input_field.pack(side=tk.LEFT, fill=tk.X, expand=True)
input_field.bind("<Return>", on_enter)

send_btn = tk.Button(input_frame, text="Send", font=("Helvetica", 11, "bold"),
                     bg="#89b4fa", fg="#1e1e2e", relief=tk.FLAT,
                     padx=15, command=send_message)
send_btn.pack(side=tk.LEFT, padx=(8, 0))

root.mainloop()
