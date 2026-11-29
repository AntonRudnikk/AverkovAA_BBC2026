import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from database import (
    create_db,
    save_conversion,
    get_history,
    clear_history,
    delete_record
)


#создаю базу данных
create_db()



window = tk.Tk()

window.title("Конвертер валют")
window.geometry("450x700")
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


#переменная для хранения записей истории
history_records = []


#тут обновление истории
def update_history():
    global history_records

    history_listbox.delete(0, tk.END)

    history_records = get_history()

    for record in history_records:
        record_id, amount, source, target, result, date = record

        history_text = (
            f"{amount:.2f} {source} → "
            f"{result:.2f} {target} | {date}"
        )

        history_listbox.insert(tk.END, history_text)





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
    conversion_text = (
        f"{amount:.2f} {source} = "
        f"{result:.2f} {target}"
    )

    result_label.config(
        text=conversion_text
    )

    #сохраняем в бд
    save_conversion(
        amount,
        source,
        target,
        result
    )

    #обновляем историю
    update_history()




#очистка всей истории по кнопочке
def delete_history():
    answer = messagebox.askyesno(
        "Подтверждение",
        "Вы действительно хотите удалить всю историю?"
    )

    if answer:
        clear_history()
        update_history()

        messagebox.showinfo(
            "Успешно",
            "История очищена!"
        )


#удаление выбранной записи
def delete_selected_record():
    selected_index = history_listbox.curselection()

    #проверяем что запись выбрана
    if not selected_index:
        messagebox.showwarning(
            "Внимание",
            "Сначала выберите запись в истории!"
        )
        return

    #индекс строки
    index = selected_index[0]

    #айдишник записи
    record = history_records[index]
    record_id = record[0]

    #доп подтверждение по приколу
    answer = messagebox.askyesno(
        "Подтверждение",
        "Удалить выбранную запись?"
    )

    if answer:
        delete_record(record_id)

        update_history()

        messagebox.showinfo(
            "Успешно",
            "Запись удалена!"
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
    wraplength=400
)
result_label.pack(pady=10)


#заголовок истории создаём
history_label = tk.Label(
    window,
    text="История конвертаций",
    font=("Arial", 12, "bold"),
    bg="#f0f0f0"
)
history_label.pack(pady=5)


#список истории делаем
history_listbox = tk.Listbox(
    window,
    width=55,
    height=10,
    font=("Arial", 9)
)
history_listbox.pack(pady=5)


#кнопка удаления записи
delete_record_button = tk.Button(
    window,
    text="Удалить выбранную запись",
    command=delete_selected_record,
    bg="#ff9800",
    fg="white",
    font=("Arial", 10),
    width=25
)
delete_record_button.pack(pady=5)


#кнопка очистки всей истории
history_clear_button = tk.Button(
    window,
    text="Очистить историю",
    command=delete_history,
    bg="#d9534f",
    fg="white",
    font=("Arial", 10),
    width=20
)
history_clear_button.pack(pady=5)


#загружаем историю при запуске
update_history()



window.mainloop()