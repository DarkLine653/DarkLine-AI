import tkinter as tk
from PIL import Image, ImageTk
import requests
import json

# =========================
# OLLAMA AYARI
# =========================

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "tinyllama"

memory = []

memory = []

memory = []

def ask_ai(user_message):
    global memory

    memory.append({"role": "user", "content": user_message})

    payload = {
        "model": MODEL_NAME,
        "messages": memory,
        "stream": False
    }

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json=payload,
            timeout=60
        )

        if response.status_code != 200:
            return f"Hata {response.status_code}: {response.text}"

        result = response.json()
        ai_text = result["message"]["content"].strip()

        memory.append({"role": "assistant", "content": ai_text})

        return ai_text

    except Exception as e:
        return f"Hata: {str(e)}"


# =========================
# PENCERE
# =========================

root = tk.Tk()
root.title("DarkLine AI")
root.geometry("420x650")
root.resizable(True, True)

# =========================
# GÖRSEL
# =========================

IMAGE_PATH = "darkline.png"

try:
    img = Image.open(IMAGE_PATH)
    img = img.resize((300, 300))
    photo = ImageTk.PhotoImage(img)

    label_img = tk.Label(root, image=photo)
    label_img.pack(pady=10)
except:
    pass


# =========================
# CHAT KUTUSU
# =========================

chat_box = tk.Text(root, height=12, wrap="word", font=("Arial", 11))
chat_box.pack(padx=10, pady=5, fill="both", expand=True)
chat_box.insert("end", "DarkLine aktif.\n\n")
chat_box.config(state="disabled")


# =========================
# MESAJ GİRİŞİ
# =========================

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5, fill="x", padx=10)

def send_message(event=None):
    user_text = entry.get().strip()
    entry.delete(0, tk.END)

    if not user_text:
        return

    chat_box.config(state="normal")
    chat_box.insert("end", "Sen: " + user_text + "\n")
    chat_box.config(state="disabled")
    chat_box.see("end")
    root.update()

    ai_response = ask_ai(user_text)

    chat_box.config(state="normal")
    chat_box.insert("end", "DarkLine: " + ai_response + "\n\n")
    chat_box.config(state="disabled")
    chat_box.see("end")

entry.bind("<Return>", send_message)

# =========================
# KAPATMA TUŞU
# =========================

close_button = tk.Button(root, text="Kapat", command=root.destroy)
close_button.pack(pady=5)

root.mainloop()
