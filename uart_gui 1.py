import tkinter as tk
from tkinter import messagebox
import serial

ser = None

# --- Основні кольори дизайну ---
BG_COLOR = "#2b2b2b"      # Темно-сірий фон
TEXT_COLOR = "#ffffff"    # Білий колір тексту
BTN_COLOR = "#3c3f41"     # Колір кнопок
LOG_BG = "#1e1e1e"        # Фон журналу
LOG_FG = "#00ff00"        # Яскраво-зелений текст журналу

def connect_port():
    global ser
    port_name = port_entry.get()
    try:
        ser = serial.Serial(port_name, 9600, timeout=1)
        status_label.config(text=f"Підключено до {port_name}", fg="#00ff00")
        log_text.insert(tk.END, f"--- Порт {port_name} відкрито ---\n")
    except Exception as e:
        messagebox.showerror("Помилка підключення", f"Не вдалося відкрити порт {port_name}.\nПеревірте кабель!")

def send_data():
    if ser and ser.is_open:
        text = send_entry.get() + '\r\n'
        ser.write(text.encode('utf-8'))
        log_text.insert(tk.END, f"[TX ->] {text}")
    else:
        messagebox.showwarning("Увага", "Спочатку натисніть 'Підключитися'!")

def read_data():
    if ser and ser.is_open:
        if ser.in_waiting > 0:
            data = ser.read(ser.in_waiting).decode('utf-8', errors='ignore')
            log_text.insert(tk.END, f"[RX <-] {data}\n")
            log_text.see(tk.END)
    root.after(100, read_data)

# --- Налаштування вікна ---
root = tk.Tk()
root.title("UART Термінал")
root.geometry("450x500")
root.configure(bg=BG_COLOR, padx=10, pady=10)

# Поле порту
tk.Label(root, text="COM-порт:", bg=BG_COLOR, fg=TEXT_COLOR, font=("Arial", 10, "bold")).pack()
port_entry = tk.Entry(root, justify="center", font=("Arial", 12), bg=BTN_COLOR, fg=TEXT_COLOR, insertbackground=TEXT_COLOR)
port_entry.insert(0, "COM4")
port_entry.pack(pady=5)

# Кнопка підключення
tk.Button(root, text="Підключитися", command=connect_port, bg=BTN_COLOR, fg=TEXT_COLOR, activebackground="#505354", width=20).pack()
status_label = tk.Label(root, text="Відключено", bg=BG_COLOR, fg="#ff4d4d", font=("Arial", 10, "bold"))
status_label.pack(pady=5)

# Поле відправки
tk.Label(root, text="Команда для відправки:", bg=BG_COLOR, fg=TEXT_COLOR).pack(pady=5)
send_entry = tk.Entry(root, width=40, font=("Arial", 11), bg=BTN_COLOR, fg=TEXT_COLOR, insertbackground=TEXT_COLOR)
send_entry.insert(0, "")
send_entry.pack()
tk.Button(root, text="Відправити", command=send_data, bg=BTN_COLOR, fg=TEXT_COLOR, activebackground="#505354", width=20).pack(pady=10)

# Вікно логів
tk.Label(root, text="Журнал повідомлень:", bg=BG_COLOR, fg=TEXT_COLOR).pack()
log_text = tk.Text(root, height=15, width=50, bg=LOG_BG, fg=LOG_FG, font=("Consolas", 10))
log_text.pack()

root.after(100, read_data)
root.mainloop()