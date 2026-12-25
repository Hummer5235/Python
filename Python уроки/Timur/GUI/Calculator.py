import tkinter as tk

root = tk.Tk()
root.title("Калькулятор")

# --- Верхняя строка: метки и поля ввода ---
label_input1 = tk.Label(root, text="Первое число:")
label_input1.pack(side=tk.LEFT, padx=5, pady=10)

entry_input1 = tk.Entry(root, width=25)
entry_input1.pack(side=tk.LEFT)

label_input2 = tk.Label(root, text="Второе число:")
label_input2.pack(side=tk.LEFT, padx=(20, 5))

entry_input2 = tk.Entry(root, width=25)
entry_input2.pack(side=tk.LEFT)

# --- Строка "Результат" ---
label_result = tk.Label(root, text="Результат:")
label_result.pack(side=tk.LEFT, padx=5, pady=10)

# --- Четыре кнопки горизонтально ---
buttons = []
for i in range(4):
    btn = tk.Button(root, text=f"Кнопка {i+1}")
    btn.pack(side=tk.LEFT, padx=5)
    buttons.append(btn)

# Пример обработчиков кнопок (можно добавить свои функции)
def on_button_click_1():
    print("Кнопка 1 нажата!")

def on_button_click_2():
    print("Кнопка 2 нажата!")

def on_button_click_3():
    print("Кнопка 3 нажата!")

def on_button_click_4():
    print("Кнопка 4 нажата!")

buttons[0].config(command=on_button_click_1)
buttons[1].config(command=on_button_click_2)
buttons[2].config(command=on_button_click_3)
buttons[3].config(command=on_button_click_4)

root.mainloop()
