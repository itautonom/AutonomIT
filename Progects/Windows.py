# ============================================================
# WindowsActivation.py — информация об услуге активации Windows
# ============================================================
# Что делает программа:
# 1. Открывает окно с описанием услуги «Активация Windows».
# 2. Показывает важные условия: связь с покупателем,
#    согласование времени и дистанционный доступ к ПК.
# 3. Даёт кнопку «Скопировать контакты».
# 4. Даёт кнопку «Закрыть».
#
# Важно:
# - Программа НЕ выполняет активацию и НЕ содержит ключей.
# - Это только информационное окно с условиями услуги.
# - Активация проводится только легально и только с согласия
#   владельца ПК.
# ============================================================

import tkinter as tk
from tkinter import messagebox


CONTACTS = (
    "The Creator: @SaA1DeN\n"
    "Telegram Manager: @elliotandersonela\n"
    "Telegram channel: https://t.me/AutonombySa1DeN\n"
    "Website: https://itautonom.netlify.app/\n"
    "GitHub: https://github.com/itautonom/AutonomIT\n"
    "Email: itautonom@gmail.com"
)

INFO_TEXT = """АКТИВАЦИЯ WINDOWS — от 400 ₽

Как проходит услуга:

1. Сначала нужно связаться с покупателем / клиентом.
   Обсуждаем версию Windows, текущее состояние системы
   и способ активации.

2. Согласовываем дату и время выполнения.
   Работа проводится только после подтверждения клиента.

3. Клиенту нужно будет предоставить свой ПК
   для дистанционного доступа — добровольно и с его согласия.
   Без согласия владельца удалённый доступ не выполняется.

4. Перед началом проверяем систему и предупреждаем
   о возможных ограничениях.

5. После выполнения клиент проверяет результат.

Важно:
- Услуга выполняется только легально.
- Мы не выдаём ключи без согласования.
- Клиент должен быть готов предоставить свой ПК
  на дистанционный доступ, если это требуется для услуги.
- Пароли и личные данные клиента не сохраняются.

Стоимость:
- Активация Windows — от 400 ₽.
- Точная цена зависит от версии Windows и ситуации.

Связь:
""" + CONTACTS


def copy_contacts():
    root.clipboard_clear()
    root.clipboard_append(CONTACTS)
    messagebox.showinfo(
        "Контакты скопированы",
        "Контакты AUTONOM IT скопированы в буфер обмена."
    )


def main():
    global root

    root = tk.Tk()
    root.title("AUTONOM IT — Активация Windows")
    root.geometry("660x560")
    root.resizable(False, False)

    title = tk.Label(
        root,
        text="Активация Windows — условия услуги",
        font=("Segoe UI", 14, "bold")
    )
    title.pack(pady=(12, 6))

    subtitle = tk.Label(
        root,
        text="Перед выполнением нужно связаться с покупателем и согласовать дистанционный доступ.",
        font=("Segoe UI", 10),
        wraplength=610,
        justify="center"
    )
    subtitle.pack(pady=(0, 10))

    frame = tk.Frame(root)
    frame.pack(fill="both", expand=True, padx=14, pady=6)

    text = tk.Text(
        frame,
        wrap="word",
        font=("Consolas", 10),
        padx=10,
        pady=10,
        bg="#f7f7f7"
    )
    text.pack(side="left", fill="both", expand=True)

    scrollbar = tk.Scrollbar(frame, command=text.yview)
    scrollbar.pack(side="right", fill="y")
    text.config(yscrollcommand=scrollbar.set)

    text.insert("1.0", INFO_TEXT)
    text.config(state="disabled")

    buttons = tk.Frame(root)
    buttons.pack(pady=12)

    btn_copy = tk.Button(
        buttons,
        text="Скопировать контакты",
        command=copy_contacts,
        width=24
    )
    btn_copy.pack(side="left", padx=8)

    btn_close = tk.Button(
        buttons,
        text="Закрыть",
        command=root.destroy,
        width=18
    )
    btn_close.pack(side="left", padx=8)

    root.mainloop()


if __name__ == "__main__":
    main()


# ============================================================
# КАК ЗАПУСТИТЬ
# ============================================================
# 1. Установить Python 3 для Windows.
# 2. Запустить:
#      py WindowsActivation.py
#
# ============================================================
# КАК СОБРАТЬ .EXE ЧЕРЕЗ auto-py-to-exe
# ============================================================
# 1. Установить сборщик:
#      py -m pip install auto-py-to-exe
#
# 2. Запустить:
#      py -m auto_py_to_exe
#
# 3. В окне auto-py-to-exe:
#    - Script Location: выбрать WindowsActivation.py
#    - Onefile: выбрать «One File»
#    - Console Window: выбрать «Window Based»
#    - нажать «Convert .py to .exe»
#
# 4. Готовый файл появится в папке:
#      output/WindowsActivation.exe
#    или:
#      dist/WindowsActivation.exe
#
# 5. Проверить: запустить .exe двойным щелчком.
#
# ============================================================
# КАК ЭТО РАБОТАЕТ
# ============================================================
# - tkinter создаёт окно.
# - Text + Scrollbar показывают длинный текст с прокруткой.
# - Кнопка «Скопировать контакты» кладёт контакты в буфер обмена.
# - Кнопка «Закрыть» вызывает root.destroy().
# - root.mainloop() держит окно открытым.
# - auto-py-to-exe упаковывает скрипт и Python в один .exe.
# ============================================================
