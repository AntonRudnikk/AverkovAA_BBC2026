import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


window = tk.Tk()

#настойки окна
window.title("Конвертер валют")
window.geometry("400x500")
window.resizable(False, False)
window.configure(bg="#f0f0f0")

#список некоторых валют
currencies = ["USD", "EUR", "RUB", "GBP", "CNY"]

#их курсы(29.11.2026)
rates = {
    "USD": 1.0,
    "EUR": 0.9135,
    "RUB": 82.2732,
    "GBP": 0.7621,
    "CNY": 6.6545
}

#заголовочек
title_label = tk.Label(
    window,
    text="Конвертер валют",
    font=("Arial", 18, "bold"),
    bg="#f0f0f0",
    fg="#222222"
)
title_label.pack(pady=15)

#подпись которая введите сумму
amount_label = tk.Label(
    window,
    text="Введите сумму:",
    bg="#f0f0f0",
    font=("Arial", 11)
)
amount_label.pack()

#само поле куда эту сумму вводим чиселки
amount_entry = tk.Entry(
    window,
    width=20,
    font=("Arial", 12)
)
amount_entry.pack(pady=5)

#исходная валюта(подпись для неё)
from_label = tk.Label(
    window,
    text="Из валюты:",
    bg="#f0f0f0",
    font=("Arial", 11)
)
from_label.pack(pady=5)

#выпадающий список с исходной валютой
from_currency = ttk.Combobox(
    window,
    values=currencies,
    state="readonly",
    width=17
)
from_currency.pack()

#здесь валюту по умолчанию я доллар ставлю
from_currency.set("USD")

#целевая валюта
to_label = tk.Label(
    window,
    text="В валюту:",
    bg="#f0f0f0",
    font=("Arial", 11)
)
to_label.pack(pady=5)

#выпадающий список с целевой валютой
to_currency = ttk.Combobox(
    window,
    values=currencies,
    state="readonly",
    width=17
)
to_currency.pack()

#целевая валюта по умолчанию
to_currency.set("EUR")





#функция конвертации валют
def convert_currency():
    amount = amount_entry.get()

    #проверка на дурачка который не вводит сумму
    if amount == "":
        messagebox.showerror(
            "Ошибка",
            "Введите сумму!"
        )
        return

    #проверяем правильность введённого числа чтобы нормально посчитало
    try:
        amount = float(amount.replace(",", "."))

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Введите корректное число!"
        )
        return

    #проверяем что сумма >0
    if amount <= 0:
        messagebox.showerror(
            "Ошибка",
            "Сумма должна быть больше нуля!"
        )
        return

    #получаем выбранные валюты
    source = from_currency.get()
    target = to_currency.get()

    #делаем конвертацию через доллар
    result = amount / rates[source] * rates[target]

    # Показываем результат
    result_label.config(
        text=f"{amount:.2f} {source} = {result:.2f} {target}"
    )







#кнопка запуска конвертации
convert_button = tk.Button(
    window,
    text="Конвертировать",
    command=convert_currency,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
)
convert_button.pack(pady=5)


#подпись результата
result_label = tk.Label(
    window,
    text="Результат появится здесь",
    font=("Arial", 12, "bold"),
    bg="#f0f0f0",
    fg="#333333",
    wraplength=350
)
result_label.pack(pady=15)

window.mainloop()