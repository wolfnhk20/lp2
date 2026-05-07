import tkinter as tk
from tkinter import scrolledtext

def get_response(user):
    user = user.lower()

    if "hello" in user or "hi" in user:
        return "Hello! How can I assist you?"
    elif "price" in user:
        return "Please visit our pricing section on the website."
    elif "hours" in user:
        return "We are open from 9 AM to 9 PM."
    elif "help" in user:
        return "I can help with pricing, hours, and general queries."
    elif "bye" in user:
        return "Goodbye! Have a great day 😊"
    else:
        return "Sorry, I didn't understand that. Can you rephrase?"

def send_message(event=None):
    user_input = entry_box.get().strip()
    if user_input == "":
        return

    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, "You: " + user_input + "\n", "user")

    response = get_response(user_input)

    chat_area.insert(tk.END, "Bot: " + response + "\n\n", "bot")
    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)

    entry_box.delete(0, tk.END)

root = tk.Tk()
root.title("Customer Support Chatbot")
root.geometry("400x500")
root.resizable(False, False)

chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state=tk.DISABLED, font=("Arial", 11), bg="#e5ddd5")
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

chat_area.tag_config("user", foreground="blue", justify="right")
chat_area.tag_config("bot", foreground="green", justify="left")

entry_frame = tk.Frame(root)
entry_frame.pack(fill=tk.X, padx=10, pady=5)

entry_box = tk.Entry(entry_frame, font=("Arial", 12))
entry_box.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
entry_box.bind("<Return>", send_message)

send_button = tk.Button(entry_frame, text="Send", width=10, command=send_message)
send_button.pack(side=tk.RIGHT)

chat_area.config(state=tk.NORMAL)
chat_area.insert(tk.END, "Bot: Welcome! How can I help you today?\n\n", "bot")
chat_area.config(state=tk.DISABLED)

root.mainloop()