import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# Каталог товаров (Нужна БД?)
catalog = {
    "Диван 'Комфорт'": 25000,
    "Шкаф-купе 'Простор'": 35000,
    "Стол обеденный": 8000,
    "Стул": 3500,
    "Кровать": 15000
}
#.

def calculate():
    try:
        # Получаем выбранный товар
        product = product_var.get()
        if not product:
            messagebox.showerror("Ошибка", "Выберите товар!")
            return

        # Получаем количество
        quantity = int(quantity_entry.get())

        if quantity <= 0:
            messagebox.showerror("Ошибка", "Количество должно быть больше 0!")
            return

        # Цена товара
        price = catalog[product]

        # Стоимость товара
        total_price = price * quantity

        # Стоимость сборки (10%, но не меньше 1000 руб)
        assembly_cost = int(total_price * 0.1)
        if assembly_cost < 1000:
            assembly_cost = 1000

        # Если сборка не нужна
        if not assembly_var.get():
            assembly_cost = 0

        # Итоговая сумма
        grand_total = total_price + assembly_cost

        # Показываем результат
        result_label.config(
            text=f"Товар: {total_price} руб.\nСборка: {assembly_cost} руб.\nИТОГО: {grand_total} руб."
        )

        # Сохраняем в глобальные переменные для сохранения заказа
        global last_total_price, last_assembly_cost, last_grand_total
        last_total_price = total_price
        last_assembly_cost = assembly_cost
        last_grand_total = grand_total

    except ValueError:
        messagebox.showerror("Ошибка", "Количество должно быть числом!")
#.

def save_order():
    """Сохранение заказа в файл"""
    # Проверяем заполнение полей
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()

    if not name or not phone:
        messagebox.showerror("Ошибка", "Заполните ФИО и телефон клиента!")
        return

    product = product_var.get()
    if not product:
        messagebox.showerror("Ошибка", "Выберите товар!")
        return

    quantity = quantity_entry.get()

    # Проверяем, был ли расчет
    try:
        total = last_grand_total
    except NameError:
        messagebox.showerror("Ошибка", "Сначала нажмите «Рассчитать»!")
        return

    # Формируем текст заказа
    order_text = f"""
========== ЗАКАЗ ==========
Дата: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}
Клиент: {name}
Телефон: {phone}
Товар: {product}
Количество: {quantity} шт.
Стоимость товара: {last_total_price} руб.
Сборка: {'Да' if assembly_var.get() else 'Нет'} ({last_assembly_cost} руб.)
ИТОГО К ОПЛАТЕ: {last_grand_total} руб.
============================
"""

    # Сохраняем в файл
    with open("orders.txt", "a", encoding="utf-8") as f:
        f.write(order_text + "\n")

    messagebox.showinfo("Успех", f"Заказ сохранен!\nСумма: {last_grand_total} руб.")

    # Очищаем поля
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    quantity_entry.insert(0, "1")
    product_var.set("")
    assembly_var.set(False)
    result_label.config(text="Результат появится здесь")


# Создаем окно программы
window = tk.Tk()
window.title("Мебель-Норма - Оформление заказа")
window.geometry("500x550")
window.resizable(False, False)

# Переменные для хранения данных
product_var = tk.StringVar()
assembly_var = tk.BooleanVar()
last_total_price = 0
last_assembly_cost = 0
last_grand_total = 0

# ========== Интерфейс ==========

# Заголовок
tk.Label(window, text="ООО «МЕБЕЛЬ-НОРМА»", font=("Arial", 16, "bold")).pack(pady=10)
tk.Label(window, text="Оформление заказа", font=("Arial", 12)).pack()

# Рамка с данными клиента
frame_client = tk.LabelFrame(window, text="Данные клиента", padx=10, pady=10)
frame_client.pack(fill="x", padx=20, pady=10)

tk.Label(frame_client, text="ФИО клиента:").grid(row=0, column=0, sticky="w")
name_entry = tk.Entry(frame_client, width=30)
name_entry.grid(row=0, column=1, padx=10)

tk.Label(frame_client, text="Телефон:").grid(row=1, column=0, sticky="w")
phone_entry = tk.Entry(frame_client, width=30)
phone_entry.grid(row=1, column=1, padx=10)

# Рамка с товаром
frame_product = tk.LabelFrame(window, text="Товар", padx=10, pady=10)
frame_product.pack(fill="x", padx=20, pady=10)

tk.Label(frame_product, text="Выберите товар:").grid(row=0, column=0, sticky="w")
product_menu = tk.OptionMenu(frame_product, product_var, *catalog.keys())
product_menu.grid(row=0, column=1, padx=10)

tk.Label(frame_product, text="Количество:").grid(row=1, column=0, sticky="w")
quantity_entry = tk.Entry(frame_product, width=10)
quantity_entry.insert(0, "1")
quantity_entry.grid(row=1, column=1, padx=10, sticky="w")

# Сборка
tk.Checkbutton(frame_product, text="Требуется сборка мебели", variable=assembly_var).grid(row=2, column=0, columnspan=2, pady=5)

# Кнопка Рассчитать
tk.Button(window, text="РАССЧИТАТЬ СТОИМОСТЬ", command=calculate, bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).pack(pady=10)

# Результат
result_label = tk.Label(window, text="Результат появится здесь", font=("Arial", 12), justify="left", bg="#f0f0f0", relief="sunken", padx=10, pady=10)
result_label.pack(fill="x", padx=20, pady=10)

# Кнопка Оформить заказ
tk.Button(window, text="ОФОРМИТЬ ЗАКАЗ", command=save_order, bg="#2196F3", fg="white", font=("Arial", 12, "bold")).pack(pady=20)

# Запуск программы
window.mainloop()