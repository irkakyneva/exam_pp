import tkinter as tk
from tkinter import messagebox


class InvalidPrincipalError(Exception):
    """Ошибка: основная сумма некорректна."""


class InvalidRateError(Exception):
    """Ошибка: процентная ставка некорректна."""


class InvalidYearsError(Exception):
    """Ошибка: срок некорректен."""


def calculate_compound_interest():
    """Calculate compound interest and display the result."""
    try:
        principal = float(entry_principal.get())
        rate = float(entry_rate.get())
        years = int(entry_years.get())

        if principal <= 0:
            raise InvalidPrincipalError(
                "Основная сумма должна быть больше нуля"
            )

        if rate < 0:
            raise InvalidRateError(
                "Процентная ставка не может быть отрицательной"
            )

        if years <= 0:
            raise InvalidYearsError(
                "Срок должен быть положительным числом"
            )

        rate /= 100
        amount = principal * (1 + rate) ** years

        label_result.config(
            text=f"Итоговая сумма: {amount:.2f} ₽"
        )

    except InvalidPrincipalError as error:
        messagebox.showerror("Ошибка", str(error))

    except InvalidRateError as error:
        messagebox.showerror("Ошибка", str(error))

    except InvalidYearsError as error:
        messagebox.showerror("Ошибка", str(error))

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Введите корректные числовые значения"
        )


# Главное окно
root = tk.Tk()
root.title("Калькулятор сложных процентов")
root.geometry("360x280")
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
label_result = tk.Label(
    root,
    text="Итоговая сумма: —",
    font=("Arial", 11, "bold")
)
label_result.pack(pady=5)

# Запуск приложения
root.mainloop()
