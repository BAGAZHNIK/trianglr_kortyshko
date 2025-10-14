import tkinter as tk
from tkinter import messagebox


def check_triangle():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        c = int(entry_c.get())

        if a <= 0 or b <= 0 or c <= 0:
            messagebox.showerror("Ошибка", "Длины сторон должны быть положительными числами!")
            return

        if a + b <= c or a + c <= b or b + c <= a:
            messagebox.showerror("Ошибка", "Треугольник с такими сторонами не существует!")
            return

        if a * a + b * b == c * c or a * a + c * c == b * b or b * b + c * c == a * a:
            egyptian = " и египетский"
        else:
            egyptian = ""

        if a == b == c:
            result = "равносторонний"
        elif a == b or a == c or b == c:
            result = "равнобедренный"
        else:
            result = "разносторонний"

        messagebox.showinfo("Результат", f"Это {result}{egyptian} треугольник!")

    except ValueError:
        messagebox.showerror("Ошибка", "Пожалуйста, введите целые числа!")


def exit_program():
    root.quit()

root = tk.Tk()
root.title("Определение типа треугольника")
root.geometry("300x320")
root.resizable(False, False)

label_heading = tk.Label(root, text="Проверка треугольника", fg="blue", font=("Arial", 16))
label_heading.pack(pady=0)

label_question = tk.Label(root, text="Введите длины сторон треугольника", fg="DarkBlue", font=("Arial", 12))
label_question.pack(pady=0)

label_a = tk.Label(root, text="Сторона A:")
label_a.pack(pady=5)

entry_a = tk.Entry(root)
entry_a.pack(pady=5)

label_b = tk.Label(root, text="Сторона B:")
label_b.pack(pady=5)

entry_b = tk.Entry(root)
entry_b.pack(pady=5)

label_c = tk.Label(root, text="Сторона C:")
label_c.pack(pady=5)

entry_c = tk.Entry(root)
entry_c.pack(pady=5)

check_button = tk.Button(root, text="Проверить", command=check_triangle, bg="yellow", font=("Arial", 10))
check_button.pack(pady=10)

exit_button = tk.Button(root, text="Выход", command=exit_program, bg="red", fg="white")
exit_button.pack(side=tk.LEFT, padx=5, pady=5)

root.mainloop()