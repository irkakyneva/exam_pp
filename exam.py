import tkinter as tk
from tkinter import messagebox


def calculate_compound_interest():
    """Calculate final amount with compound interest."""
    try:
        principal = float(entry_principal.get())
        rate = float(entry_rate.get()) / 100
        years = int(entry_years.get())

        amount = principal * (1 + rate) ** years
        label_result.config(
            text=f"Итоговая сумма: {amount:.2f} ₽"
        )
    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Введите корректные числовые значения"
        )


# Создание главного окна
root = tk.Tk()
root.title("Калькулятор сложных процентов")
root.geometry("350x250")
root.resizable(False, False)

# Основная сумма
label_principal = tk.Label(root, text="Основная сумма:")
label_principal.pack(pady=5)

entry_principal = tk.Entry(root)
entry_principal.pack()

# Процентная ставка
label_rate = tk.Label(root, text="Годовая ставка (%):")
label_rate.pack(pady=5)

entry_rate = tk.Entry(root)
entry_rate.pack()

# Срок
label_years = tk.Label(root, text="Срок (лет):")
label_years.pack(pady=5)

entry_years = tk.Entry(root)
entry_years.pack()

# Кнопка расчёта
button_calculate = tk.Button(
    root,
    text="Рассчитать",
    command=calculate_compound_interest
)
button_calculate.pack(pady=15)

# Результат
label_result = tk.Label(root, text="Итоговая сумма: —")
label_result.pack(pady=5)

# Запуск приложения
root.mainloop()
