import tkinter
from tkinter import*
import random
from tkinter import messagebox
from tkinter import ttk
import sqlite3
from datetime import datetime, timedelta

root = Tk()
root.title("Let's Math")
root.geometry("300x500")
root.iconbitmap(r"Logotipe.ico")

data_base = sqlite3.connect("data_base_LM.db")
data_base_assitent = data_base.cursor()

data_base_assitent.execute("CREATE TABLE IF NOT EXISTS data_base_LM("
                           "id INTEGER PRIMARY KEY, "
                           "login TEXT NOT NULL, "
                           "password TEXT NOT NULL,"
                           "surname TEXT NOT NULL, "
                           "name TEXT NOT NULL, "
                           "class TEXT NOT NULL, "
                           "points TEXT NOT NULL, "
                           "time TEXT NOT NULL)")

Name = StringVar()
Classes = ['5','6','7','8','9','10','11']

Class_number = StringVar()

Class_five_theme_algebra = ["Натуральные числа","Разложение числа на простые множители","Обыкновенные дроби","Геометрические фигуры","Десятичные дроби"]
Class_six_theme_algebra = ["Отношения, пропорции, проценты","Рациональные числа","Преобразование буквенных выражений"]
Class_seven_theme_algebra = ["Математические модели","Линейная функция y = kx + b","Решение систем линейных уравнений с двумя переменными",
                             "Свойства степеней с натуральным показателем","Одночлены. Сложение и вычитание, умножение и деление одночленов",
                             "Многочлены. Арифметические действия с многочленами","Разложение многочленов на множители. Способы разложения","Квадратичная функция y = x²"]
Class_eight_theme_algebra = ["Алгебраические дроби. Арифметические операции над алгебраическими дробями","Действительные числа",
                             "Функция y = |x|. Функция квадратного корня y = √x","Квадратные уравнения","Квадратичная функция y = ax². Функция y = k/x"
                             ,"Неравенства"]
Class_nine_theme_algebra = ["Неравенства и системы неравенств","Системы уравнений. Равносильные преобразования","Числовые функции. Свойства числовых функций",
                            "Числовые последовательности. Прогрессии","Элементы комбинаторики, статистики и теории вероятностей"]
Class_ten_theme_algebra = ["Действительные числа","Степени с рациональным показателем. Корни. Степенные функции","Числовые функции",
                           "Синус и косинус. Тангенс и котангенс. Свойства и графики тригонометрических функций","Тригонометрические уравнения",
                           "Формулы преобразования тригонометрических выражений"]
Class_eleven_theme_algebra = ["Логарифмы. Показательная и логарифмическая функции","Графики тригонометрических функций","Производная. Применение производной для исследования функций",
                              "Первообразная. Неопределённые и определённые интегралы","Начальные сведения комбинаторики","Начальные сведения теории вероятностей",
                              "Начальные сведения математической статистики","Уравнения и неравенства"]
All_theme_algebra = Class_five_theme_algebra+Class_six_theme_algebra+Class_seven_theme_algebra+Class_eight_theme_algebra+Class_nine_theme_algebra+Class_ten_theme_algebra+Class_eleven_theme_algebra

geometry_theme_choice = StringVar()
algebra_theme_choice = StringVar()

gm_practic_ansver_input_get = StringVar()

al_practic_ansver_input_get = StringVar()

Daily_Ex_ansver_input_get = StringVar()

Class_five_theme_geometry = ["Измерение углов треугольников","Перпендикулярность прямых","Биссектриса угла"]
Class_six_theme_geometry = ["Окружность и круг. Число Пи. Длина окружности. Площадь круга","Параллельность прямых","Центральная и осевая симметрия"]
Class_seven_theme_geometry = ["Признаки равенства треугольников","Перпендикулярные прямые. Смежные и вертикальные углы","Окружность. Радиус. Задачи на построение"]
Class_eight_theme_geometry = ["Площади геометрических фигур","Подобности треугольников","Теорема Пифагора","Касательная и Окружность","Вписаные углы"]
Class_nine_theme_geometry = ["Векторы","Длина окружности и площадь круга","Понятие движения","Соотношения между сторонами и углами треугольника. Скалярное произведение векторов","Начальные сведения о стереометрии"]
Class_ten_theme_geometry = ["Основные понятия стереометрии","Параллельность в пространстве","Параллелепипед, призма, пирамида. Объёмы многогранников"]
Class_eleven_theme_geometry = ["Векторы в пространстве. Действия с векторами","Прямоугольная система координат в пространстве. Метод координат","Площадь поверхности тел вращения","Нахождение объёмов тел"]

All_theme_geometry = Class_five_theme_geometry + Class_six_theme_geometry + Class_seven_theme_geometry + Class_eight_theme_geometry + Class_nine_theme_geometry + Class_ten_theme_geometry + Class_eleven_theme_geometry

register_massive_data_checker = []
x1 = 65
y1 = 225

x2 = 238
y2 = 430

mx1 = 190
my1 = 0
mx2 = 300
my2 = 70

x11 = 40
y11 = 450

x22 = 264
y22 = 490

mx11 = 240
my11 = 2
mx22 = 350
my22 = 53


bgx1 = 0
bgy1 = 0

bgx2 = 150
bgy2 = 250


tax1 = 20
tay1 = 225

tax2 = 285
tay2 = 320

mbx1 = 175
mby1 = 175

lb1mx1 = 150
lb1my1 = 460
lb2mx2 = 150
lb2my2 = 480

Points_Counter = 0

subject_choose = StringVar()

Person_Massive = []

Login = StringVar()
Password = StringVar()

Reg_Login = StringVar()
Reg_Password = StringVar()

Reg_Name = StringVar()
Reg_Surname = StringVar()

Reg_Class = StringVar()


background_1_image = PhotoImage(file ="Bg1.png")

lobby_image = PhotoImage(file ="Bg2.png")

gm_practic_image = PhotoImage(file ="Bg3.png")

gm_teory_image1 = PhotoImage(file="Teory_1.png")

gm_teory_image2 = PhotoImage(file="Teory_2.png")

gm_teory_image3 = PhotoImage(file="Teory_3.png")

gm_teory_image4 = PhotoImage(file="Teory_4.png")

gm_teory_image5 = PhotoImage(file="Teory_5.png")

gm_practic_image_2 = PhotoImage(file = "Practic1.png")

al_teory_image1 = PhotoImage(file="Teory_6.png")

al_teory_image2 = PhotoImage(file="Teory_7.png")

al_teory_image3 = PhotoImage(file="Teory_8.png")

al_teory_image4 = PhotoImage(file="Teory_9.png")

al_teory_image5 = PhotoImage(file="Teory_10.png")

al_practic_image1 = PhotoImage(file ="Practic_1.png")

al_practic_image2 = PhotoImage(file ="Practic_2.png")

al_practic_image3 = PhotoImage(file ="Practic_3.png")

al_practic_image4 = PhotoImage(file ="Practic_4.png")

al_practic_image5 = PhotoImage(file ="Practic_5.png")

al_practic_image6 = PhotoImage(file ="Practic_6.png")

Competitions_image = PhotoImage(file="Bg4.png")

Competitions_image_2 = PhotoImage(file="Competitions Table.png")

Competitions_image_3 = PhotoImage(file="For Table.png")

Competitions_image_4 = PhotoImage(file="Test Count.png")


initial_height = 800

p5 = 0

p7 = 0


def Login_Registr():

    def registration():
        def Competitions():

            Reg_Password_number = 0
            Reg_Name_number = 0
            Reg_Surname_number = 0
            Reg_Class_number = 0

            if len(Reg_Password.get()) <= 7 or "qwerty" in Reg_Password.get() or "123" in Reg_Password.get() or "12345" in Reg_Password.get() or "123456789" in Reg_Password.get():
                Reg_Password_number = 1
                messagebox.showinfo("Ошибка","Неправильно введён пароль! Пароль слишком лёгкий или коротки(не менее 8 смиволов)")


            if Reg_Name.get() == "" or Reg_Name.get() == " " or Reg_Name.get() == "Имя":
                Reg_Name_number = 1
                messagebox.showinfo("Ошибка",
                                    "Неправильно введено имя! Введите своё имя!")


            if Reg_Surname.get() == "" or Reg_Surname.get() == " " or Reg_Surname.get() == 'Фамилия':
                Reg_Surname_number = 1
                messagebox.showinfo("Ошибка",
                                    "Неправильно введена фамилия! Введите свою фамилию!")


            if Reg_Class.get() not in Classes:
                Reg_Class_number = 1
                messagebox.showinfo("Ошибка",
                                    "Неправильно введён класс! Введите номер класса от 5 до 11")




            if Reg_Password_number == 0 and Reg_Name_number == 0 and Reg_Surname_number == 0 and Reg_Class_number == 0:


                data_base_assitent.execute("SELECT * FROM data_base_LM")
                Person_Massive = data_base_assitent.fetchall()
                reg_count = 0
                for i1 in Person_Massive:
                    if Reg_Login.get() in i1:
                        reg_count += 1
                if reg_count > 0:
                    messagebox.showinfo("Ошибка","Такие данные уже существуют")
                else:

                    data_base_assitent.execute("INSERT INTO data_base_LM(login, password, surname, name, class, points, time) VALUES(?,?,?,?,?,?,?)",(Reg_Login.get(), Reg_Password.get(), Reg_Surname.get(), Reg_Name.get(), Reg_Class.get(), 0, datetime.now()))
                    data_base.commit()

                    Reg_root.destroy()
                    Log_root.destroy()

                    def Daily_Ex():
                        data_base_assitent.execute("SELECT * FROM data_base_LM")
                        Person_Massive = data_base_assitent.fetchall()

                        reg_time_count_now = datetime.now()

                        if reg_time_count_now - datetime.now() >= timedelta(hours=24):

                            data_base_assitent.execute("UPDATE data_base_LM SET time = ? WHERE login = ?", (reg_time_count_now, Reg_Login.get()))

                            data_base.commit()

                            def Daily_Ex_answer_check_1():
                                global Points_Counter, Daily_Ex
                                if Reg_Class.get() == "8":
                                    if random_question == 1:
                                        if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question == 2:
                                        if Daily_Ex_ansver_input_get.get() == "54":
                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question == 3:
                                        if Daily_Ex_ansver_input_get.get() == "-6":
                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question == 4:
                                        formula = A * B
                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question == 5:
                                        formula = A * B / 2
                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка",
                                                                "Неправильный ответ!")

                                    elif random_question == 6:
                                        formula1 = (A + B + C) / 2
                                        formula = formula1 * (formula1 - A) * (formula1 - B) * (formula1 - C)
                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question == 7:
                                        formula = (A + B) * C / 2
                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    gm_Daily_Ex_root.destroy()

                                    def Daily_Ex_answer_check_2():
                                        global Points_Counter
                                        if Reg_Class.get() == "8":
                                            if random_question1 == 1:
                                                if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question1 == 2:
                                                if Daily_Ex_ansver_input_get.get() == "54":
                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question1 == 3:
                                                if Daily_Ex_ansver_input_get.get() == "-6":
                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question1 == 4:
                                                formula = A1 * B1
                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question1 == 5:
                                                formula = A1 * B1 / 2
                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка",
                                                                        "Неправильный ответ!")

                                            elif random_question1 == 6:
                                                formula1 = (A1 + B1 + C1) / 2
                                                formula = formula1 * (formula1 - A1) * (formula1 - B1) * (formula1 - C1)
                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question1 == 7:
                                                formula = (A1 + B1) * C1 / 2
                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            gm_Daily_Ex_root1.destroy()

                                            def Daily_Ex_answer_check_3():
                                                global Points_Counter
                                                if Reg_Class.get() == "8":
                                                    if random_question2 == 1:
                                                        if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question2 == 2:
                                                        if Daily_Ex_ansver_input_get.get() == "54":
                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question2 == 3:
                                                        if Daily_Ex_ansver_input_get.get() == "-6":
                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question2 == 4:
                                                        formula = A2 * B2
                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question2 == 5:
                                                        formula = A2 * B2 / 2
                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка",
                                                                                "Неправильный ответ!")

                                                    elif random_question2 == 6:
                                                        formula1 = (A2 + B2 + C2) / 2
                                                        formula = formula1 * (formula1 - A2) * (formula1 - B2) * (formula1 - C2)
                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question1 == 7:
                                                        formula = (A2 + B2) * C2 / 2
                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    gm_Daily_Ex_root2.destroy()

                                                    def Daily_Ex_answer_check_4():
                                                        global Points_Counter
                                                        if Reg_Class.get() == "8":
                                                            if random_question3 == 1:
                                                                if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                            elif random_question3 == 2:
                                                                if Daily_Ex_ansver_input_get.get() == "54":
                                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                            elif random_question3 == 3:
                                                                if Daily_Ex_ansver_input_get.get() == "-6":
                                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                            elif random_question3 == 4:
                                                                formula = A3 * B3
                                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                            elif random_question3 == 5:
                                                                formula = A3 * B3 / 2
                                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка",
                                                                                        "Неправильный ответ!")

                                                            elif random_question3 == 6:
                                                                formula1 = (A3 + B3 + C3) / 2
                                                                formula = formula1 * (formula1 - A3) * (formula1 - B3) * (
                                                                            formula1 - C3)
                                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                            elif random_question3 == 7:
                                                                formula = (A3 + B3) * C3 / 2
                                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                            gm_Daily_Ex_root3.destroy()

                                                            def Daily_Ex_answer_check_5():
                                                                global Points_Counter
                                                                if Reg_Class.get() == "8":
                                                                    if random_question4 == 1:
                                                                        if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                            Points_Counter += 1

                                                                        else:
                                                                            messagebox.showinfo("Проверка",
                                                                                                "Неправильный ответ!")

                                                                    elif random_question4 == 2:
                                                                        if Daily_Ex_ansver_input_get.get() == "54":
                                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                            Points_Counter += 1

                                                                        else:
                                                                            messagebox.showinfo("Проверка",
                                                                                                "Неправильный ответ!")

                                                                    elif random_question4 == 3:
                                                                        if Daily_Ex_ansver_input_get.get() == "-6":
                                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                            Points_Counter += 1

                                                                        else:
                                                                            messagebox.showinfo("Проверка",
                                                                                                "Неправильный ответ!")

                                                                    elif random_question4 == 4:
                                                                        formula = A4 * B4
                                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                                            Points_Counter += 1

                                                                        else:
                                                                            messagebox.showinfo("Проверка",
                                                                                                "Неправильный ответ!")

                                                                    elif random_question4 == 5:
                                                                        formula = A4 * B4 / 2
                                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                            Points_Counter += 1

                                                                        else:
                                                                            messagebox.showinfo("Проверка",
                                                                                                "Неправильный ответ!")

                                                                    elif random_question4 == 6:
                                                                        formula1 = (A4 + B4 + C4) / 2
                                                                        formula = formula1 * (formula1 - A4) * (
                                                                                    formula1 - B4) * (
                                                                                          formula1 - C4)
                                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                                            Points_Counter += 1

                                                                        else:
                                                                            messagebox.showinfo("Проверка",
                                                                                                "Неправильный ответ!")

                                                                    elif random_question4 == 7:
                                                                        formula = (A4 + B4) * C4 / 2
                                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                                            Points_Counter += 1

                                                                        else:
                                                                            messagebox.showinfo("Проверка",
                                                                                                "Неправильный ответ!")

                                                                    data_base_assitent.execute("SELECT points FROM data_base_LM WHERE login = ?", (Reg_Login.get(),))
                                                                    point_assistent = data_base_assitent.fetchone()
                                                                    new_points = int(point_assistent[0]) + Points_Counter
                                                                    data_base_assitent.execute("UPDATE data_base_LM SET points = ? WHERE login = ?", (new_points, Reg_Login.get()))
                                                                    data_base.commit()
                                                                    Points_Counter = 0
                                                                    gm_Daily_Ex_root4.destroy()

                                                            gmx11 = 340
                                                            gmy11 = 200

                                                            gmx1 = 10
                                                            gmy1 = 10
                                                            gmx2 = 690
                                                            gmy2 = 320

                                                            gmxx1 = 10
                                                            gmyy1 = 340
                                                            gmxx2 = 690
                                                            gmyy2 = 385

                                                            gmx12 = 350
                                                            gmy12 = 175

                                                            gmx13 = 100
                                                            gmy13 = 220

                                                            gm_Daily_Ex_root4 = tkinter.Toplevel()
                                                            gm_Daily_Ex_root4.geometry("700x400")
                                                            gm_Daily_Ex_root4.title("Ежедневные задания")
                                                            gm_Daily_Ex_root4.iconbitmap(r"Logotipe.ico")
                                                            gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root4, width=700,height=400,bg="white")
                                                            gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                                                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11,image=gm_practic_image)
                                                            gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2,fill="#FFD700",outline="#FFA500")

                                                            gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2,fill="#FFD700",outline="#FFA500")

                                                            gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root4, width=55,font="Arial, 13",textvariable=Daily_Ex_ansver_input_get)
                                                            gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                                                            gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root4,text="Ответить",width=23,command=Daily_Ex_answer_check_5)
                                                            gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                                                            if Reg_Class.get() == "8":
                                                                random_question4 = random.randint(1, 7)

                                                                if random_question4 == 1:
                                                                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11,
                                                                                                    image=al_practic_image1)
                                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root4,text="При каком значении переменной равна нулю алгебраическая дробь",background="#FFD700", font="Arial,19")
                                                                    Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                                                                elif random_question4 == 2:
                                                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12,image=al_practic_image2)
                                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root4,text="Найти корень уравнения",background="#FFD700", font="Arial,25")
                                                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                                                                elif random_question4 == 3:
                                                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12,
                                                                                                    image=al_practic_image3)
                                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root4,text="Найти корень уравнения",background="#FFD700", font="Arial,25")
                                                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                                                                elif random_question4 == 4:
                                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root4, text="",width=110,background="#FFD700")
                                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root4, text="",width=110,background="#FFD700")
                                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root4, text="",width=110,background="#FFD700")
                                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                                    A4 = random.randint(3, 12)
                                                                    B4 = random.randint(5, 15)
                                                                    Ex_text_1.config(text=f'Высота параллелограмма равна {A4}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                                                    Ex_text_2.config(text=f'прилегает высота равна {B4}')

                                                                elif random_question4 == 5:

                                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root4, text="", width=110, background="#FFD700")
                                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,background="#FFD700")
                                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root4, text="",width=110,background="#FFD700")
                                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                           width=110,
                                                                                           background="#FFD700")
                                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                           width=110,
                                                                                           background="#FFD700")
                                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                                    A4 = random.randint(3, 12)
                                                                    B4 = random.randint(5, 15)
                                                                    Ex_text_1.config(
                                                                        text=f'Высота треугольника равна {A4}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                                                    Ex_text_2.config(text=f'прилегает высота равна {B4}')

                                                                elif random_question4 == 6:

                                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                           width=110,
                                                                                           background="#FFD700")
                                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                           width=110,
                                                                                           background="#FFD700")
                                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                           width=110,
                                                                                           background="#FFD700")
                                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                                    A4 = random.randint(8, 12)
                                                                    B4 = random.randint(10, 13)
                                                                    C4 = random.randint(3, 6)
                                                                    Ex_text_1.config(text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A4}, {B4}, {C4}')

                                                                elif random_question4 == 7:
                                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                          background="#FFD700")
                                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                           width=110,
                                                                                           background="#FFD700")
                                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                           width=110,
                                                                                           background="#FFD700")
                                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                           width=110,
                                                                                           background="#FFD700")
                                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                                    A4 = random.randint(3, 12)
                                                                    B4 = random.randint(5, 15)
                                                                    C4 = random.randint(3, 10)
                                                                    Ex_text_1.config(
                                                                        text=f'Вычислите площадь трапеции, если её основания равны {A4} и {B4}, а высота равна {C4}')

                                                    gmx11 = 340
                                                    gmy11 = 200

                                                    gmx1 = 10
                                                    gmy1 = 10
                                                    gmx2 = 690
                                                    gmy2 = 320

                                                    gmxx1 = 10
                                                    gmyy1 = 340
                                                    gmxx2 = 690
                                                    gmyy2 = 385

                                                    gmx12 = 350
                                                    gmy12 = 175

                                                    gmx13 = 100
                                                    gmy13 = 220

                                                    gm_Daily_Ex_root3 = tkinter.Toplevel()
                                                    gm_Daily_Ex_root3.geometry("700x400")
                                                    gm_Daily_Ex_root3.title("Ежедневные задания")
                                                    gm_Daily_Ex_root3.iconbitmap(r"Logotipe.ico")
                                                    gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root3, width=700, height=400,
                                                                                bg="white")
                                                    gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                                                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                                                    gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700",
                                                                                        outline="#FFA500")

                                                    gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2,
                                                                                        fill="#FFD700",
                                                                                        outline="#FFA500")

                                                    gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root3, width=55,
                                                                                         font="Arial, 13",
                                                                                         textvariable=Daily_Ex_ansver_input_get)
                                                    gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                                                    gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root3, text="Ответить",
                                                                                           width=23,
                                                                                           command=Daily_Ex_answer_check_4)
                                                    gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                                                    if Reg_Class.get() == "8":
                                                        random_question3 = random.randint(1, 7)

                                                        if random_question3 == 1:
                                                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11,
                                                                                            image=al_practic_image1)
                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root3,
                                                                                  text="При каком значении переменной равна нулю алгебраическая дробь",
                                                                                  background="#FFD700", font="Arial,19")
                                                            Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                                                        elif random_question3 == 2:
                                                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12,
                                                                                            image=al_practic_image2)
                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root3,
                                                                                  text="Найти корень уравнения",
                                                                                  background="#FFD700", font="Arial,25")
                                                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                                                        elif random_question3 == 3:
                                                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12,
                                                                                            image=al_practic_image3)
                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root3,
                                                                                  text="Найти корень уравнения",
                                                                                  background="#FFD700", font="Arial,25")
                                                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                                                        elif random_question3 == 4:
                                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                            A3 = random.randint(3, 12)
                                                            B3 = random.randint(5, 15)
                                                            Ex_text_1.config(
                                                                text=f'Высота параллелограмма равна {A3}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                                            Ex_text_2.config(text=f'прилегает высота равна {B3}')

                                                        elif random_question3 == 5:

                                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                            A3 = random.randint(3, 12)
                                                            B3 = random.randint(5, 15)
                                                            Ex_text_1.config(
                                                                text=f'Высота треугольника равна {A3}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                                            Ex_text_2.config(text=f'прилегает высота равна {B3}')

                                                        elif random_question3 == 6:

                                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                            A3 = random.randint(8, 12)
                                                            B3 = random.randint(10, 13)
                                                            C3 = random.randint(3, 6)
                                                            Ex_text_1.config(
                                                                text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A3}, {B3}, {C3}')

                                                        elif random_question3 == 7:
                                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                            A3 = random.randint(3, 12)
                                                            B3 = random.randint(5, 15)
                                                            C3 = random.randint(3, 10)
                                                            Ex_text_1.config(text=f'Вычислите площадь трапеции, если её основания равны {A3} и {B3}, а высота равна {C3}')


                                            gmx11 = 340
                                            gmy11 = 200

                                            gmx1 = 10
                                            gmy1 = 10
                                            gmx2 = 690
                                            gmy2 = 320

                                            gmxx1 = 10
                                            gmyy1 = 340
                                            gmxx2 = 690
                                            gmyy2 = 385

                                            gmx12 = 350
                                            gmy12 = 175

                                            gmx13 = 100
                                            gmy13 = 220

                                            gm_Daily_Ex_root2 = tkinter.Toplevel()
                                            gm_Daily_Ex_root2.geometry("700x400")
                                            gm_Daily_Ex_root2.title("Ежедневные задания")
                                            gm_Daily_Ex_root2.iconbitmap(r"Logotipe.ico")
                                            gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root2, width=700, height=400, bg="white")
                                            gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                                            gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700",
                                                                                outline="#FFA500")

                                            gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2, fill="#FFD700",
                                                                                outline="#FFA500")

                                            gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root2, width=55, font="Arial, 13",
                                                                                 textvariable=Daily_Ex_ansver_input_get)
                                            gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                                            gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root2, text="Ответить", width=23,
                                                                                   command=Daily_Ex_answer_check_3)
                                            gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                                            if Reg_Class.get() == "8":
                                                random_question2 = random.randint(1, 7)

                                                if random_question2 == 1:
                                                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=al_practic_image1)
                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root2,
                                                                          text="При каком значении переменной равна нулю алгебраическая дробь",
                                                                          background="#FFD700", font="Arial,19")
                                                    Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                                                elif random_question2 == 2:
                                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image2)
                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="Найти корень уравнения",
                                                                          background="#FFD700", font="Arial,25")
                                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                                                elif random_question2 == 3:
                                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image3)
                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="Найти корень уравнения",
                                                                          background="#FFD700", font="Arial,25")
                                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                                                elif random_question2 == 4:
                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                    A2 = random.randint(3, 12)
                                                    B2 = random.randint(5, 15)
                                                    Ex_text_1.config(
                                                        text=f'Высота параллелограмма равна {A2}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                                    Ex_text_2.config(text=f'прилегает высота равна {B2}')

                                                elif random_question2 == 5:

                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                    A2 = random.randint(3, 12)
                                                    B2 = random.randint(5, 15)
                                                    Ex_text_1.config(
                                                        text=f'Высота треугольника равна {A2}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                                    Ex_text_2.config(text=f'прилегает высота равна {B2}')

                                                elif random_question2 == 6:

                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                    A2 = random.randint(8, 12)
                                                    B2 = random.randint(10, 13)
                                                    C2 = random.randint(3, 6)
                                                    Ex_text_1.config(text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A2}, {B2}, {C2}')

                                                elif random_question2 == 7:
                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                    A2 = random.randint(3, 12)
                                                    B2 = random.randint(5, 15)
                                                    C2 = random.randint(3, 10)
                                                    Ex_text_1.config(text=f'Вычислите площадь трапеции, если её основания равны {A2} и {B2}, а высота равна {C2}')
                                    gmx11 = 340
                                    gmy11 = 200

                                    gmx1 = 10
                                    gmy1 = 10
                                    gmx2 = 690
                                    gmy2 = 320

                                    gmxx1 = 10
                                    gmyy1 = 340
                                    gmxx2 = 690
                                    gmyy2 = 385

                                    gmx12 = 350
                                    gmy12 = 175

                                    gmx13 = 100
                                    gmy13 = 220

                                    gm_Daily_Ex_root1 = tkinter.Toplevel()
                                    gm_Daily_Ex_root1.geometry("700x400")
                                    gm_Daily_Ex_root1.title("Ежедневные задания")
                                    gm_Daily_Ex_root1.iconbitmap(r"Logotipe.ico")
                                    gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root1, width=700, height=400, bg="white")
                                    gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                                    gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700",
                                                                        outline="#FFA500")

                                    gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2, fill="#FFD700",
                                                                        outline="#FFA500")

                                    gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root1, width=55, font="Arial, 13",
                                                                         textvariable=Daily_Ex_ansver_input_get)
                                    gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                                    gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root1, text="Ответить", width=23,
                                                                           command=Daily_Ex_answer_check_2)
                                    gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                                    if Reg_Class.get() == "8":
                                        random_question1 = random.randint(1, 7)

                                        if random_question1 == 1:
                                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=al_practic_image1)
                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root1,
                                                                  text="При каком значении переменной равна нулю алгебраическая дробь",
                                                                  background="#FFD700", font="Arial,19")
                                            Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                                        elif random_question1 == 2:
                                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image2)
                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="Найти корень уравнения",
                                                                  background="#FFD700", font="Arial,25")
                                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                                        elif random_question1 == 3:
                                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image3)
                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="Найти корень уравнения",
                                                                  background="#FFD700", font="Arial,25")
                                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                                        elif random_question1 == 4:
                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                            A1 = random.randint(3, 12)
                                            B1 = random.randint(5, 15)
                                            Ex_text_1.config(
                                                text=f'Высота параллелограмма равна {A1}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                            Ex_text_2.config(text=f'прилегает высота равна {B1}')

                                        elif random_question1 == 5:

                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                            A1 = random.randint(3, 12)
                                            B1 = random.randint(5, 15)
                                            Ex_text_1.config(
                                                text=f'Высота треугольника равна {A1}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                            Ex_text_2.config(text=f'прилегает высота равна {B1}')

                                        elif random_question1 == 6:

                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                            A1 = random.randint(8, 12)
                                            B1 = random.randint(10, 13)
                                            C1 = random.randint(3, 6)
                                            Ex_text_1.config(
                                                text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A1}, {B1}, {C1}')

                                        elif random_question1 == 7:
                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                            A1 = random.randint(3, 12)
                                            B1 = random.randint(5, 15)
                                            C1 = random.randint(3, 10)
                                            Ex_text_1.config(text=f'Вычислите площадь трапеции, если её основания равны {A1} и {B1}, а высота равна {C1}')


                            gmx11 = 340
                            gmy11 = 200

                            gmx1 = 10
                            gmy1 = 10
                            gmx2 = 690
                            gmy2 = 320

                            gmxx1 = 10
                            gmyy1 = 340
                            gmxx2 = 690
                            gmyy2 = 385

                            gmx12 = 350
                            gmy12 = 175

                            gmx13 = 100
                            gmy13 = 220

                            gm_Daily_Ex_root = tkinter.Toplevel()
                            gm_Daily_Ex_root.geometry("700x400")
                            gm_Daily_Ex_root.title("Ежедневные задания")
                            gm_Daily_Ex_root.iconbitmap(r"Logotipe.ico")
                            gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root, width=700, height=400, bg="white")
                            gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                            gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700", outline="#FFA500")

                            gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2, fill="#FFD700", outline="#FFA500")

                            gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root, width=55, font="Arial, 13",textvariable=Daily_Ex_ansver_input_get)
                            gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                            gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root, text="Ответить", width=23,command = Daily_Ex_answer_check_1)
                            gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)


                            if Reg_Class.get() == "8":
                                random_question = random.randint(1, 7)

                                if random_question == 1:
                                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=al_practic_image1)
                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root,text="При каком значении переменной равна нулю алгебраическая дробь",background="#FFD700", font="Arial,19")
                                    Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                                elif random_question == 2:
                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image2)
                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="Найти корень уравнения",background="#FFD700", font="Arial,25")
                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                                elif random_question == 3:
                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image3)
                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="Найти корень уравнения",background="#FFD700", font="Arial,25")
                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                                elif random_question == 4:
                                        Ex_text_1 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                        Ex_text_2 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                        Ex_text_3 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                        Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                        Ex_text_5 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                        Ex_text_6 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                        Ex_text_7 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                        Ex_text_8 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                        Ex_text_9 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                        Ex_text_10 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                        Ex_text_11 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                        Ex_text_12 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                        A = random.randint(3, 12)
                                        B = random.randint(5, 15)
                                        Ex_text_1.config(
                                            text=f'Высота параллелограмма равна {A}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                        Ex_text_2.config(text=f'прилегает высота равна {B}')

                                elif random_question == 5:

                                        Ex_text_1 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                        Ex_text_2 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                        Ex_text_3 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                        Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                        Ex_text_5 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                        Ex_text_6 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                        Ex_text_7 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                        Ex_text_8 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                        Ex_text_9 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                        Ex_text_10 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                        Ex_text_11 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                        Ex_text_12 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                        A = random.randint(3, 12)
                                        B = random.randint(5, 15)
                                        Ex_text_1.config(
                                            text=f'Высота треугольника равна {A}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                        Ex_text_2.config(text=f'прилегает высота равна {B}')

                                elif random_question == 6:

                                        Ex_text_1 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                        Ex_text_2 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                        Ex_text_3 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                        Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                        Ex_text_5 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                        Ex_text_6 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                        Ex_text_7 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                        Ex_text_8 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                        Ex_text_9 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                        Ex_text_10 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                        Ex_text_11 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                        Ex_text_12 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                        A = random.randint(8, 12)
                                        B = random.randint(10, 13)
                                        C = random.randint(3, 6)
                                        Ex_text_1.config(
                                            text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A}, {B}, {C}')

                                elif random_question == 7:
                                        Ex_text_1 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                        Ex_text_2 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                        Ex_text_3 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                        Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                        Ex_text_5 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                        Ex_text_6 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                        Ex_text_7 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                        Ex_text_8 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                        Ex_text_9 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                        Ex_text_10 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                        Ex_text_11 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                        Ex_text_12 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                                        Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                        A = random.randint(3, 12)
                                        B = random.randint(5, 15)
                                        C = random.randint(3, 10)
                                        Ex_text_1.config(text=f'Вычислите площадь трапеции, если её основания равны {A} и {B}, а высота равна {C}')

                        else:
                            messagebox.showinfo("Ежедневные задания",f"Ежедневные задания недоступны. Ежедневные задания можно выполнить через 24 часа после регистрации")

                    global Points_Counter

                    p5 = 0

                    Competitions_root1 = tkinter.Toplevel()
                    Competitions_root1.title("Let's Math Соревнования")
                    Competitions_root1.geometry("700x1000")
                    Competitions_root1.iconbitmap(r"Logotipe.ico")


                    Cp_Label_1 = ttk.Label()
                    Cp_Label_2 = ttk.Label()
                    Cp_Label_3 = ttk.Label()
                    Cp_Label_4 = ttk.Label()
                    Cp_Label_5 = ttk.Label()
                    Cp_Label_6 = ttk.Label()
                    Cp_Label_7 = ttk.Label()
                    Cp_Label_8 = ttk.Label()
                    Cp_Label_9 = ttk.Label()
                    Cp_Label_10 = ttk.Label()
                    Cp_Label_11 = ttk.Label()
                    Cp_Label_12 = ttk.Label()

                    Competitions_numbers_massive_1 = [Cp_Label_1, Cp_Label_2, Cp_Label_3, Cp_Label_4, Cp_Label_5, Cp_Label_6
                        , Cp_Label_7, Cp_Label_8, Cp_Label_9, Cp_Label_10, Cp_Label_11, Cp_Label_12]

                    Cp_Label1_1 = ttk.Label()
                    Cp_Label1_2 = ttk.Label()
                    Cp_Label1_3 = ttk.Label()
                    Cp_Label1_4 = ttk.Label()
                    Cp_Label1_5 = ttk.Label()
                    Cp_Label1_6 = ttk.Label()
                    Cp_Label1_7 = ttk.Label()
                    Cp_Label1_8 = ttk.Label()
                    Cp_Label1_9 = ttk.Label()
                    Cp_Label1_10 = ttk.Label()
                    Cp_Label1_11 = ttk.Label()
                    Cp_Label1_12 = ttk.Label()

                    Competitions_numbers_massive_2 = [Cp_Label1_1, Cp_Label1_2, Cp_Label1_3, Cp_Label1_4, Cp_Label1_5,
                        Cp_Label1_6, Cp_Label1_7, Cp_Label1_8, Cp_Label1_9, Cp_Label1_10, Cp_Label1_11, Cp_Label1_12]

                    Cp_Label2_1 = ttk.Label()
                    Cp_Label2_2 = ttk.Label()
                    Cp_Label2_3 = ttk.Label()
                    Cp_Label2_4 = ttk.Label()
                    Cp_Label2_5 = ttk.Label()
                    Cp_Label2_6 = ttk.Label()
                    Cp_Label2_7 = ttk.Label()
                    Cp_Label2_8 = ttk.Label()
                    Cp_Label2_9 = ttk.Label()
                    Cp_Label2_10 = ttk.Label()
                    Cp_Label2_11 = ttk.Label()
                    Cp_Label2_12 = ttk.Label()

                    Competitions_numbers_massive_3 = [Cp_Label2_1, Cp_Label2_2, Cp_Label2_3, Cp_Label2_4, Cp_Label2_5,
                        Cp_Label2_6, Cp_Label2_7, Cp_Label2_8, Cp_Label2_9, Cp_Label2_10, Cp_Label2_11, Cp_Label2_12]

                    Cp_Label3_1 = ttk.Label()
                    Cp_Label3_2 = ttk.Label()
                    Cp_Label3_3 = ttk.Label()
                    Cp_Label3_4 = ttk.Label()
                    Cp_Label3_5 = ttk.Label()
                    Cp_Label3_6 = ttk.Label()
                    Cp_Label3_7 = ttk.Label()
                    Cp_Label3_8 = ttk.Label()
                    Cp_Label3_9 = ttk.Label()
                    Cp_Label3_10 = ttk.Label()
                    Cp_Label3_11 = ttk.Label()
                    Cp_Label3_12 = ttk.Label()

                    Competitions_numbers_massive_4 = [Cp_Label3_1, Cp_Label3_2, Cp_Label3_3, Cp_Label3_4, Cp_Label3_5,
                        Cp_Label3_6, Cp_Label3_7, Cp_Label3_8, Cp_Label3_9, Cp_Label3_10, Cp_Label3_11, Cp_Label3_12]

                    Competitions_number = 0

                    Cpx = 350
                    Cpy = 500

                    Cpx1 = 350
                    Cpy1 = 600

                    Cpx2 = 352
                    Cpy2 = 100

                    Pcx = 90
                    Pcy = 60

                    Pcx1 = 100
                    Pcy1 = 62

                    data_base_assitent.execute("SELECT points FROM data_base_LM WHERE login = ?", (Reg_Login.get(),))
                    point_assistent = data_base_assitent.fetchone()


                    Competitions_root_Canvas = Canvas(Competitions_root1, width=700, height=1000, bg="white")
                    Competitions_root_Canvas.place(relx=.5, rely=.5, anchor=CENTER)
                    Competitions_root_Canvas.create_image(Cpx, Cpy, image=Competitions_image)

                    Competitions_root_Canvas.create_image(Cpx1, Cpy1, image=Competitions_image_2)

                    Competitions_root_Canvas.create_image(Cpx2, Cpy2, image=Competitions_image_3)

                    Competitions_Label_1 = ttk.Label(Competitions_root1, text="Ежедневные Задания", background="#FFD700",
                                                     font="Arial, 20")
                    Competitions_Label_1.place(relx=.5, rely=.06, anchor=CENTER)

                    Competitions_root_Canvas.create_image(Pcx, Pcy, image=Competitions_image_4)

                    Competitions_root_Canvas.create_text(Pcx1,Pcy1, text = f"{int(point_assistent[0])}", font = "Arial, 13")

                    def point_uplouder():
                        data_base_assitent.execute("SELECT points FROM data_base_LM WHERE login = ?",
                                                   (Reg_Login.get(),))
                        point_assistent = data_base_assitent.fetchone()


                        Competitions_root_Canvas.create_image(Pcx, Pcy, image=Competitions_image_4)

                        Competitions_root_Canvas.create_text(Pcx1, Pcy1, text=f"{int(point_assistent[0])}",
                                                             font="Arial, 13")

                    def table_uplouder():
                        data_base_assitent.execute("SELECT * FROM data_base_LM")
                        tabl_massive1 = data_base_assitent.fetchall()
                        tabl_massive_points1 = []
                        tabl_massive_points21 = []
                        tabl_massive_surnames1 = []
                        tabl_massive_names1 = []
                        tabl_massive_classes1 = []

                        for n7 in tabl_massive1:
                            tabl_massive_points1.append(n7[6])
                            tabl_massive_points21.append(n7[6])
                            tabl_massive_surnames1.append(n7[3])
                            tabl_massive_names1.append(n7[4])
                            tabl_massive_classes1.append(n7[5])

                        tabl_massive_points1.sort()

                        p71 = 0

                        index_count11 = -1

                        for n3 in tabl_massive1:
                            index_count11 += 1
                            p71 += 1

                            Competitions_numbers_massive_4[index_count11].config(
                                text=f"{tabl_massive_points1[len(tabl_massive_points1) - p71]}")

                            Competitions_numbers_massive_1[index_count11].config(
                                text=f"{tabl_massive_surnames1[tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71])]}")

                            Competitions_numbers_massive_2[index_count11].config(
                                text=f"{tabl_massive_names1[tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71])]}")

                            Competitions_numbers_massive_3[index_count11].config(
                                text=f"{tabl_massive_classes1[tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71])]}")

                            tabl_massive_surnames1.pop(
                                tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71]))

                            tabl_massive_names1.pop(
                                tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71]))

                            tabl_massive_classes1.pop(
                                tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71]))

                            tabl_massive_points21.pop(
                                tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71]))

                    p7 = 0


                    Competitions_Button_point_uploud = ttk.Button(Competitions_root1, text = "Обновить", command = point_uplouder)
                    Competitions_Button_point_uploud.place(relx = .14, rely = .1, anchor = CENTER)

                    Competitions_Button_table_uploud = ttk.Button(Competitions_root1, text = "Обновить", command = table_uplouder, width = 20)
                    Competitions_Button_table_uploud.place(relx = .88, rely = .2, anchor = CENTER)

                    Competitions_Button = ttk.Button(Competitions_root1, text="Начать", width=107, command = Daily_Ex)
                    Competitions_Button.place(relx=.5, rely=.145, anchor=CENTER)


                    for i in range(12):
                        Competitions_Label = ttk.Label(Competitions_root1, text=f"#{i + 1}", font="Arial, 20",
                                                       background="white")
                        Competitions_Label.place(relx=.1, rely=.305 + Competitions_number, anchor=CENTER)

                        Competitions_numbers_massive_1[i] = ttk.Label(Competitions_root1, text="", background="white",
                                                                      font="Arial, 15")
                        Competitions_numbers_massive_1[i].place(relx=.317, rely=.305 + Competitions_number, anchor=CENTER)

                        Competitions_numbers_massive_2[i] = ttk.Label(Competitions_root1, text="", background="white",
                                                                      font="Arial, 15")
                        Competitions_numbers_massive_2[i].place(relx=.525, rely=.305 + Competitions_number, anchor=CENTER)

                        Competitions_numbers_massive_3[i] = ttk.Label(Competitions_root1, text="", background="white",
                                                                      font="Arial, 15")
                        Competitions_numbers_massive_3[i].place(relx=.7, rely=.305 + Competitions_number, anchor=CENTER)

                        Competitions_numbers_massive_4[i] = ttk.Label(Competitions_root1, text="", background="white",
                                                                      font="Arial, 15")
                        Competitions_numbers_massive_4[i].place(relx=.88, rely=.305 + Competitions_number, anchor=CENTER)

                        Competitions_number += 0.05845

                        data_base_assitent.execute("SELECT * FROM data_base_LM")
                        tabl_massive1 = data_base_assitent.fetchall()
                        tabl_massive_points1 = []
                        tabl_massive_points21 = []
                        tabl_massive_surnames1 = []
                        tabl_massive_names1 = []
                        tabl_massive_classes1 = []

                        for n7 in tabl_massive1:
                            tabl_massive_points1.append(n7[6])
                            tabl_massive_points21.append(n7[6])
                            tabl_massive_surnames1.append(n7[3])
                            tabl_massive_names1.append(n7[4])
                            tabl_massive_classes1.append(n7[5])

                        tabl_massive_points1.sort()

                        p71 = 0

                        index_count11 = -1

                        for n3 in tabl_massive1:
                            index_count11 += 1
                            p71 += 1

                            Competitions_numbers_massive_4[index_count11].config(
                                text=f"{tabl_massive_points1[len(tabl_massive_points1) - p71]}")

                            Competitions_numbers_massive_1[index_count11].config(
                                text=f"{tabl_massive_surnames1[tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71])]}")

                            Competitions_numbers_massive_2[index_count11].config(
                                text=f"{tabl_massive_names1[tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71])]}")

                            Competitions_numbers_massive_3[index_count11].config(
                                text=f"{tabl_massive_classes1[tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71])]}")

                            tabl_massive_surnames1.pop(tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71]))

                            tabl_massive_names1.pop(tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71]))

                            tabl_massive_classes1.pop(tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71]))

                            tabl_massive_points21.pop(tabl_massive_points21.index(tabl_massive_points1[len(tabl_massive_points1) - p71]))
                p7 = 0

        Reg_root = tkinter.Toplevel()
        Reg_root.title("Login/Registration")
        Reg_root.geometry("350x450")
        Reg_root.iconbitmap(r"Logotipe.ico")

        Reg_label = ttk.Label(Reg_root, text="Регистрация", font=("Arial", 25))
        Reg_label.place(relx=0.5, rely=0.05, anchor=CENTER)
        Reg_label_1 = ttk.Label(Reg_root, text="Создайте свою учётную запись", font=("Arial", 11))
        Reg_label_1.place(relx=0.5, rely=0.11, anchor=CENTER)

        Reg_Name_Input = ttk.Entry(Reg_root, textvariable=Reg_Name, width=40)
        Reg_Name_Input.place(relx=0.5, rely=0.2, anchor=CENTER)
        Reg_Name_Input.delete(0, END)
        Reg_Name_Input.insert(0, "Имя")

        Reg_Surname_Input = ttk.Entry(Reg_root, textvariable=Reg_Surname, width=40)
        Reg_Surname_Input.place(relx=0.5, rely=0.3, anchor=CENTER)
        Reg_Surname_Input.delete(0, END)
        Reg_Surname_Input.insert(0, "Фамилия")

        Reg_Class_Input = ttk.Entry(Reg_root, textvariable=Reg_Class, width=40)
        Reg_Class_Input.place(relx=0.5, rely=0.4, anchor=CENTER)
        Reg_Class_Input.delete(0, END)
        Reg_Class_Input.insert(0, "Класс")


        Reg_Login_Input = ttk.Entry(Reg_root, width=40, textvariable=Reg_Login)
        Reg_Login_Input.place(relx=0.5, rely=0.5, anchor=CENTER)
        Reg_Login_Input.delete(0, END)
        Reg_Login_Input.insert(0, "Логин")

        Reg_Password_Input = ttk.Entry(Reg_root, width=40, textvariable=Reg_Password)
        Reg_Password_Input.place(relx=0.5, rely=0.6, anchor=CENTER)
        Reg_Password_Input.delete(0, END)
        Reg_Password_Input.insert(0, "Пароль")

        Reg_Button = ttk.Button(Reg_root, text="Зарегистрироваться", width=40, command=Competitions)
        Reg_Button.place(relx=0.5, rely=0.7, anchor=CENTER)


        Log_in_Label = ttk.Label(Reg_root, text="Уже есть учётная запись?", font=("Arial", 11))
        Log_in_Label.place(relx=0.5, rely=0.8, anchor=CENTER)

        Log_in_Button = ttk.Button(Reg_root, text="Войти", width=21, command=Login_Registr)
        Log_in_Button.place(relx=0.5, rely=0.9, anchor=CENTER)

    def login():
        data_base_assitent.execute("SELECT * FROM data_base_LM")
        Person_Massive =data_base_assitent.fetchall()

        login_count = 0
        for z in Person_Massive:
            if Login.get() not in z or Password.get() not in z:
                login_count += 1
            else:
                login_count = 0
                break

        if  login_count > 0:
            messagebox.showinfo("Ошибка",f"Данные указаны неверно {Person_Massive}")
        else:

            Log_root.destroy()

            def Daily_Ex():

                data_base_assitent.execute("SELECT * FROM data_base_LM")
                Person_Massive = data_base_assitent.fetchall()

                Person_Info = 0
                for l in Person_Massive:
                    if Login.get() in l:
                        Person_Info = l

                log_time_count_now = datetime.now()
                log_last_time = 0

                log_last_time = datetime.fromisoformat(Person_Info[7])

                if log_time_count_now - log_last_time >= timedelta(hours=24):


                    data_base_assitent.execute("UPDATE data_base_LM SET time = ? WHERE login = ?",(log_time_count_now, Person_Info[1]))
                    data_base.commit()

                    def Daily_Ex_answer_check_1():
                        global Points_Counter, Daily_Ex
                        if Person_Info[5] == "8":
                            if random_question == 1:
                                if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                    Points_Counter += 1

                                else:
                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                            elif random_question == 2:
                                if Daily_Ex_ansver_input_get.get() == "54":
                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                    Points_Counter += 1

                                else:
                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                            elif random_question == 3:
                                if Daily_Ex_ansver_input_get.get() == "-6":
                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                    Points_Counter += 1

                                else:
                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                            elif random_question == 4:
                                formula = A * B
                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                    Points_Counter += 1

                                else:
                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                            elif random_question == 5:
                                formula = A * B / 2
                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                    Points_Counter += 1

                                else:
                                    messagebox.showinfo("Проверка",
                                                        "Неправильный ответ!")

                            elif random_question == 6:
                                formula1 = (A + B + C) / 2
                                formula = formula1 * (formula1 - A) * (formula1 - B) * (formula1 - C)
                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                    Points_Counter += 1

                                else:
                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                            elif random_question == 7:
                                formula = (A + B) * C / 2
                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                    Points_Counter += 1

                                else:
                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                            gm_Daily_Ex_root.destroy()

                            def Daily_Ex_answer_check_2():
                                global Points_Counter
                                if Person_Info[5] == "8":
                                    if random_question1 == 1:
                                        if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question1 == 2:
                                        if Daily_Ex_ansver_input_get.get() == "54":
                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question1 == 3:
                                        if Daily_Ex_ansver_input_get.get() == "-6":
                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question1 == 4:
                                        formula = A1 * B1
                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question1 == 5:
                                        formula = A1 * B1 / 2
                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка",
                                                                "Неправильный ответ!")

                                    elif random_question1 == 6:
                                        formula1 = (A1 + B1 + C1) / 2
                                        formula = formula1 * (formula1 - A1) * (formula1 - B1) * (formula1 - C1)
                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    elif random_question1 == 7:
                                        formula = (A1 + B1) * C1 / 2
                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                            Points_Counter += 1

                                        else:
                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                    gm_Daily_Ex_root1.destroy()

                                    def Daily_Ex_answer_check_3():
                                        global Points_Counter
                                        if Person_Info[5] == "8":
                                            if random_question2 == 1:
                                                if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question2 == 2:
                                                if Daily_Ex_ansver_input_get.get() == "54":
                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question2 == 3:
                                                if Daily_Ex_ansver_input_get.get() == "-6":
                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question2 == 4:
                                                formula = A2 * B2
                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question2 == 5:
                                                formula = A2 * B2 / 2
                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка",
                                                                        "Неправильный ответ!")

                                            elif random_question2 == 6:
                                                formula1 = (A2 + B2 + C2) / 2
                                                formula = formula1 * (formula1 - A2) * (formula1 - B2) * (formula1 - C2)
                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            elif random_question1 == 7:
                                                formula = (A2 + B2) * C2 / 2
                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                    Points_Counter += 1

                                                else:
                                                    messagebox.showinfo("Проверка", "Неправильный ответ!")

                                            gm_Daily_Ex_root2.destroy()

                                            def Daily_Ex_answer_check_4():
                                                global Points_Counter
                                                if Person_Info[5] == "8":
                                                    if random_question3 == 1:
                                                        if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question3 == 2:
                                                        if Daily_Ex_ansver_input_get.get() == "54":
                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question3 == 3:
                                                        if Daily_Ex_ansver_input_get.get() == "-6":
                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question3 == 4:
                                                        formula = A3 * B3
                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question3 == 5:
                                                        formula = A3 * B3 / 2
                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                            messagebox.showinfo("Проверка", "Правильный ответ!")
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка",
                                                                                "Неправильный ответ!")

                                                    elif random_question3 == 6:
                                                        formula1 = (A3 + B3 + C3) / 2
                                                        formula = formula1 * (formula1 - A3) * (formula1 - B3) * (
                                                                formula1 - C3)
                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    elif random_question3 == 7:
                                                        formula = (A3 + B3) * C3 / 2
                                                        if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                            messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                            Points_Counter += 1

                                                        else:
                                                            messagebox.showinfo("Проверка", "Неправильный ответ!")

                                                    gm_Daily_Ex_root3.destroy()

                                                    def Daily_Ex_answer_check_5():
                                                        global Points_Counter
                                                        if Person_Info[5] == "8":
                                                            if random_question4 == 1:
                                                                if Daily_Ex_ansver_input_get.get() == "-0,125" or Daily_Ex_ansver_input_get.get() == "-0.125":
                                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка",
                                                                                        "Неправильный ответ!")

                                                            elif random_question4 == 2:
                                                                if Daily_Ex_ansver_input_get.get() == "54":
                                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка",
                                                                                        "Неправильный ответ!")

                                                            elif random_question4 == 3:
                                                                if Daily_Ex_ansver_input_get.get() == "-6":
                                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка",
                                                                                        "Неправильный ответ!")

                                                            elif random_question4 == 4:
                                                                formula = A4 * B4
                                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка",
                                                                                        "Неправильный ответ!")

                                                            elif random_question4 == 5:
                                                                formula = A4 * B4 / 2
                                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                    messagebox.showinfo("Проверка", "Правильный ответ!")
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка",
                                                                                        "Неправильный ответ!")

                                                            elif random_question4 == 6:
                                                                formula1 = (A4 + B4 + C4) / 2
                                                                formula = formula1 * (formula1 - A4) * (
                                                                        formula1 - B4) * (
                                                                                  formula1 - C4)
                                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка",
                                                                                        "Неправильный ответ!")

                                                            elif random_question4 == 7:
                                                                formula = (A4 + B4) * C4 / 2
                                                                if int(Daily_Ex_ansver_input_get.get()) == formula:
                                                                    messagebox.showinfo('Проверка', 'Правильный ответ!')
                                                                    Points_Counter += 1

                                                                else:
                                                                    messagebox.showinfo("Проверка",
                                                                                        "Неправильный ответ!")

                                                            data_base_assitent.execute(
                                                                "SELECT points FROM data_base_LM WHERE login = ?",
                                                                (Person_Info[1],))
                                                            point_assistent = data_base_assitent.fetchone()
                                                            new_points = int(point_assistent[0]) + Points_Counter
                                                            data_base_assitent.execute(
                                                                "UPDATE data_base_LM SET points = ? WHERE login = ?",
                                                                (new_points, Person_Info[1]))
                                                            data_base.commit()
                                                            Points_Counter = 0
                                                            gm_Daily_Ex_root4.destroy()

                                                    gmx11 = 340
                                                    gmy11 = 200

                                                    gmx1 = 10
                                                    gmy1 = 10
                                                    gmx2 = 690
                                                    gmy2 = 320

                                                    gmxx1 = 10
                                                    gmyy1 = 340
                                                    gmxx2 = 690
                                                    gmyy2 = 385

                                                    gmx12 = 350
                                                    gmy12 = 175

                                                    gmx13 = 100
                                                    gmy13 = 220

                                                    gm_Daily_Ex_root4 = tkinter.Toplevel()
                                                    gm_Daily_Ex_root4.geometry("700x400")
                                                    gm_Daily_Ex_root4.title("Ежедневные задания")
                                                    gm_Daily_Ex_root4.iconbitmap(r"Logotipe.ico")
                                                    gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root4, width=700, height=400,
                                                                                bg="white")
                                                    gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                                                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                                                    gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2,
                                                                                        fill="#FFD700", outline="#FFA500")

                                                    gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2,
                                                                                        fill="#FFD700", outline="#FFA500")

                                                    gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root4, width=55,
                                                                                         font="Arial, 13",
                                                                                         textvariable=Daily_Ex_ansver_input_get)
                                                    gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                                                    gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root4,
                                                                                           text="Ответить", width=23,
                                                                                           command=Daily_Ex_answer_check_5)
                                                    gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                                                    if Person_Info[5] == "8":
                                                        random_question4 = random.randint(1, 7)

                                                        if random_question4 == 1:
                                                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11,
                                                                                            image=al_practic_image1)
                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root4,
                                                                                  text="При каком значении переменной равна нулю алгебраическая дробь",
                                                                                  background="#FFD700", font="Arial,19")
                                                            Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                                                        elif random_question4 == 2:
                                                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12,
                                                                                            image=al_practic_image2)
                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root4,
                                                                                  text="Найти корень уравнения",
                                                                                  background="#FFD700", font="Arial,25")
                                                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                                                        elif random_question4 == 3:
                                                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12,
                                                                                            image=al_practic_image3)
                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root4,
                                                                                  text="Найти корень уравнения",
                                                                                  background="#FFD700", font="Arial,25")
                                                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                                                        elif random_question4 == 4:
                                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                            A4 = random.randint(3, 12)
                                                            B4 = random.randint(5, 15)
                                                            Ex_text_1.config(
                                                                text=f'Высота параллелограмма равна {A4}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                                            Ex_text_2.config(text=f'прилегает высота равна {B4}')

                                                        elif random_question4 == 5:

                                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                   width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                   width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                            A4 = random.randint(3, 12)
                                                            B4 = random.randint(5, 15)
                                                            Ex_text_1.config(
                                                                text=f'Высота треугольника равна {A4}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                                            Ex_text_2.config(text=f'прилегает высота равна {B4}')

                                                        elif random_question4 == 6:

                                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                   width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                   width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                   width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                            A4 = random.randint(8, 12)
                                                            B4 = random.randint(10, 13)
                                                            C4 = random.randint(3, 6)
                                                            Ex_text_1.config(
                                                                text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A4}, {B4}, {C4}')

                                                        elif random_question4 == 7:
                                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root4, text="", width=110,
                                                                                  background="#FFD700")
                                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                   width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                   width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root4, text="",
                                                                                   width=110,
                                                                                   background="#FFD700")
                                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                            A4 = random.randint(3, 12)
                                                            B4 = random.randint(5, 15)
                                                            C4 = random.randint(3, 10)
                                                            Ex_text_1.config(
                                                                text=f'Вычислите площадь трапеции, если её основания равны {A4} и {B4}, а высота равна {C4}')

                                            gmx11 = 340
                                            gmy11 = 200

                                            gmx1 = 10
                                            gmy1 = 10
                                            gmx2 = 690
                                            gmy2 = 320

                                            gmxx1 = 10
                                            gmyy1 = 340
                                            gmxx2 = 690
                                            gmyy2 = 385

                                            gmx12 = 350
                                            gmy12 = 175

                                            gmx13 = 100
                                            gmy13 = 220

                                            gm_Daily_Ex_root3 = tkinter.Toplevel()
                                            gm_Daily_Ex_root3.geometry("700x400")
                                            gm_Daily_Ex_root3.title("Ежедневные задания")
                                            gm_Daily_Ex_root3.iconbitmap(r"Logotipe.ico")
                                            gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root3, width=700, height=400,
                                                                        bg="white")
                                            gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                                            gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700",
                                                                                outline="#FFA500")

                                            gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2,
                                                                                fill="#FFD700",
                                                                                outline="#FFA500")

                                            gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root3, width=55,
                                                                                 font="Arial, 13",
                                                                                 textvariable=Daily_Ex_ansver_input_get)
                                            gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                                            gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root3, text="Ответить",
                                                                                   width=23,
                                                                                   command=Daily_Ex_answer_check_4)
                                            gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                                            if Person_Info[5] == "8":
                                                random_question3 = random.randint(1, 7)

                                                if random_question3 == 1:
                                                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11,
                                                                                    image=al_practic_image1)
                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root3,
                                                                          text="При каком значении переменной равна нулю алгебраическая дробь",
                                                                          background="#FFD700", font="Arial,19")
                                                    Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                                                elif random_question3 == 2:
                                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12,
                                                                                    image=al_practic_image2)
                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root3,
                                                                          text="Найти корень уравнения",
                                                                          background="#FFD700", font="Arial,25")
                                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                                                elif random_question3 == 3:
                                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12,
                                                                                    image=al_practic_image3)
                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root3,
                                                                          text="Найти корень уравнения",
                                                                          background="#FFD700", font="Arial,25")
                                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                                                elif random_question3 == 4:
                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                    A3 = random.randint(3, 12)
                                                    B3 = random.randint(5, 15)
                                                    Ex_text_1.config(
                                                        text=f'Высота параллелограмма равна {A3}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                                    Ex_text_2.config(text=f'прилегает высота равна {B3}')

                                                elif random_question3 == 5:

                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                    A3 = random.randint(3, 12)
                                                    B3 = random.randint(5, 15)
                                                    Ex_text_1.config(
                                                        text=f'Высота треугольника равна {A3}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                                    Ex_text_2.config(text=f'прилегает высота равна {B3}')

                                                elif random_question3 == 6:

                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                    A3 = random.randint(8, 12)
                                                    B3 = random.randint(10, 13)
                                                    C3 = random.randint(3, 6)
                                                    Ex_text_1.config(
                                                        text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A3}, {B3}, {C3}')

                                                elif random_question3 == 7:
                                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                          background="#FFD700")
                                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root3, text="", width=110,
                                                                           background="#FFD700")
                                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                                    A3 = random.randint(3, 12)
                                                    B3 = random.randint(5, 15)
                                                    C3 = random.randint(3, 10)
                                                    Ex_text_1.config(
                                                        text=f'Вычислите площадь трапеции, если её основания равны {A3} и {B3}, а высота равна {C3}')

                                    gmx11 = 340
                                    gmy11 = 200

                                    gmx1 = 10
                                    gmy1 = 10
                                    gmx2 = 690
                                    gmy2 = 320

                                    gmxx1 = 10
                                    gmyy1 = 340
                                    gmxx2 = 690
                                    gmyy2 = 385

                                    gmx12 = 350
                                    gmy12 = 175

                                    gmx13 = 100
                                    gmy13 = 220

                                    gm_Daily_Ex_root2 = tkinter.Toplevel()
                                    gm_Daily_Ex_root2.geometry("700x400")
                                    gm_Daily_Ex_root2.title("Ежедневные задания")
                                    gm_Daily_Ex_root2.iconbitmap(r"Logotipe.ico")
                                    gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root2, width=700, height=400, bg="white")
                                    gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                                    gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700",
                                                                        outline="#FFA500")

                                    gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2, fill="#FFD700",
                                                                        outline="#FFA500")

                                    gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root2, width=55, font="Arial, 13",
                                                                         textvariable=Daily_Ex_ansver_input_get)
                                    gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                                    gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root2, text="Ответить", width=23,
                                                                           command=Daily_Ex_answer_check_3)
                                    gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                                    if Person_Info[5] == "8":
                                        random_question2 = random.randint(1, 7)

                                        if random_question2 == 1:
                                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=al_practic_image1)
                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root2,
                                                                  text="При каком значении переменной равна нулю алгебраическая дробь",
                                                                  background="#FFD700", font="Arial,19")
                                            Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                                        elif random_question2 == 2:
                                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image2)
                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="Найти корень уравнения",
                                                                  background="#FFD700", font="Arial,25")
                                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                                        elif random_question2 == 3:
                                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image3)
                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="Найти корень уравнения",
                                                                  background="#FFD700", font="Arial,25")
                                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                                        elif random_question2 == 4:
                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                            A2 = random.randint(3, 12)
                                            B2 = random.randint(5, 15)
                                            Ex_text_1.config(
                                                text=f'Высота параллелограмма равна {A2}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                            Ex_text_2.config(text=f'прилегает высота равна {B2}')

                                        elif random_question2 == 5:

                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                            A2 = random.randint(3, 12)
                                            B2 = random.randint(5, 15)
                                            Ex_text_1.config(
                                                text=f'Высота треугольника равна {A2}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                            Ex_text_2.config(text=f'прилегает высота равна {B2}')

                                        elif random_question2 == 6:

                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                            A2 = random.randint(8, 12)
                                            B2 = random.randint(10, 13)
                                            C2 = random.randint(3, 6)
                                            Ex_text_1.config(
                                                text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A2}, {B2}, {C2}')

                                        elif random_question2 == 7:
                                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                  background="#FFD700")
                                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root2, text="", width=110,
                                                                   background="#FFD700")
                                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                            A2 = random.randint(3, 12)
                                            B2 = random.randint(5, 15)
                                            C2 = random.randint(3, 10)
                                            Ex_text_1.config(
                                                text=f'Вычислите площадь трапеции, если её основания равны {A2} и {B2}, а высота равна {C2}')

                            gmx11 = 340
                            gmy11 = 200

                            gmx1 = 10
                            gmy1 = 10
                            gmx2 = 690
                            gmy2 = 320

                            gmxx1 = 10
                            gmyy1 = 340
                            gmxx2 = 690
                            gmyy2 = 385

                            gmx12 = 350
                            gmy12 = 175

                            gmx13 = 100
                            gmy13 = 220

                            gm_Daily_Ex_root1 = tkinter.Toplevel()
                            gm_Daily_Ex_root1.geometry("700x400")
                            gm_Daily_Ex_root1.title("Ежедневные задания")
                            gm_Daily_Ex_root1.iconbitmap(r"Logotipe.ico")
                            gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root1, width=700, height=400, bg="white")
                            gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                            gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700",
                                                                outline="#FFA500")

                            gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2, fill="#FFD700",
                                                                outline="#FFA500")

                            gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root1, width=55, font="Arial, 13",
                                                                 textvariable=Daily_Ex_ansver_input_get)
                            gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                            gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root1, text="Ответить", width=23,
                                                                   command=Daily_Ex_answer_check_2)
                            gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                            if Person_Info[5]== "8":
                                random_question1 = random.randint(1, 7)

                                if random_question1 == 1:
                                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=al_practic_image1)
                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root1,
                                                          text="При каком значении переменной равна нулю алгебраическая дробь",
                                                          background="#FFD700", font="Arial,19")
                                    Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                                elif random_question1 == 2:
                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image2)
                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="Найти корень уравнения",
                                                          background="#FFD700", font="Arial,25")
                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                                elif random_question1 == 3:
                                    gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image3)
                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="Найти корень уравнения",
                                                          background="#FFD700", font="Arial,25")
                                    Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                                elif random_question1 == 4:
                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                    A1 = random.randint(3, 12)
                                    B1 = random.randint(5, 15)
                                    Ex_text_1.config(
                                        text=f'Высота параллелограмма равна {A1}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                    Ex_text_2.config(text=f'прилегает высота равна {B1}')

                                elif random_question1 == 5:

                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                    A1 = random.randint(3, 12)
                                    B1 = random.randint(5, 15)
                                    Ex_text_1.config(
                                        text=f'Высота треугольника равна {A1}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                    Ex_text_2.config(text=f'прилегает высота равна {B1}')

                                elif random_question1 == 6:

                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                    A1 = random.randint(8, 12)
                                    B1 = random.randint(10, 13)
                                    C1 = random.randint(3, 6)
                                    Ex_text_1.config(
                                        text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A1}, {B1}, {C1}')

                                elif random_question1 == 7:
                                    Ex_text_1 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                    Ex_text_2 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                    Ex_text_3 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                                    Ex_text_4 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                                    Ex_text_5 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                                    Ex_text_6 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                                    Ex_text_7 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                                    Ex_text_8 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                                    Ex_text_9 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                                    Ex_text_10 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                                    Ex_text_11 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                                    Ex_text_12 = ttk.Label(gm_Daily_Ex_root1, text="", width=110, background="#FFD700")
                                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                                    A1 = random.randint(3, 12)
                                    B1 = random.randint(5, 15)
                                    C1 = random.randint(3, 10)
                                    Ex_text_1.config(
                                        text=f'Вычислите площадь трапеции, если её основания равны {A1} и {B1}, а высота равна {C1}')

                    gmx11 = 340
                    gmy11 = 200

                    gmx1 = 10
                    gmy1 = 10
                    gmx2 = 690
                    gmy2 = 320

                    gmxx1 = 10
                    gmyy1 = 340
                    gmxx2 = 690
                    gmyy2 = 385

                    gmx12 = 350
                    gmy12 = 175

                    gmx13 = 100
                    gmy13 = 220

                    gm_Daily_Ex_root = tkinter.Toplevel()
                    gm_Daily_Ex_root.geometry("700x400")
                    gm_Daily_Ex_root.title("Ежедневные задания")
                    gm_Daily_Ex_root.iconbitmap(r"Logotipe.ico")
                    gm_Daily_Ex_canvas = Canvas(gm_Daily_Ex_root, width=700, height=400, bg="white")
                    gm_Daily_Ex_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                    gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                    gm_Daily_Ex_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700", outline="#FFA500")

                    gm_Daily_Ex_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2, fill="#FFD700", outline="#FFA500")

                    gm_Daily_Ex_ansver_input = ttk.Entry(gm_Daily_Ex_root, width=55, font="Arial, 13",
                                                         textvariable=Daily_Ex_ansver_input_get)
                    gm_Daily_Ex_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                    gm_Daily_Ex_ansver_Button = ttk.Button(gm_Daily_Ex_root, text="Ответить", width=23,
                                                           command=Daily_Ex_answer_check_1)
                    gm_Daily_Ex_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                    if Person_Info[5] == "8":
                        random_question = random.randint(1, 7)

                        if random_question == 1:
                            gm_Daily_Ex_canvas.create_image(gmx11, gmy11, image=al_practic_image1)
                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root,
                                                  text="При каком значении переменной равна нулю алгебраическая дробь",
                                                  background="#FFD700", font="Arial,19")
                            Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                        elif random_question == 2:
                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image2)
                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="Найти корень уравнения", background="#FFD700",
                                                  font="Arial,25")
                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                        elif random_question == 3:
                            gm_Daily_Ex_canvas.create_image(gmx12, gmy12, image=al_practic_image3)
                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="Найти корень уравнения", background="#FFD700",
                                                  font="Arial,25")
                            Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                        elif random_question == 4:
                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                            A = random.randint(3, 12)
                            B = random.randint(5, 15)
                            Ex_text_1.config(
                                text=f'Высота параллелограмма равна {A}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                            Ex_text_2.config(text=f'прилегает высота равна {B}')

                        elif random_question == 5:

                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                            A = random.randint(3, 12)
                            B = random.randint(5, 15)
                            Ex_text_1.config(
                                text=f'Высота треугольника равна {A}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                            Ex_text_2.config(text=f'прилегает высота равна {B}')

                        elif random_question == 6:

                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                            A = random.randint(8, 12)
                            B = random.randint(10, 13)
                            C = random.randint(3, 6)
                            Ex_text_1.config(
                                text=f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A}, {B}, {C}')

                        elif random_question == 7:
                            Ex_text_1 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                            Ex_text_2 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                            Ex_text_3 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                            Ex_text_4 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                            Ex_text_5 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                            Ex_text_6 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                            Ex_text_7 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                            Ex_text_8 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                            Ex_text_9 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                            Ex_text_10 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                            Ex_text_11 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                            Ex_text_12 = ttk.Label(gm_Daily_Ex_root, text="", width=110, background="#FFD700")
                            Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                            A = random.randint(3, 12)
                            B = random.randint(5, 15)
                            C = random.randint(3, 10)
                            Ex_text_1.config(
                                text=f'Вычислите площадь трапеции, если её основания равны {A} и {B}, а высота равна {C}')

                else:
                    messagebox.showinfo("Ежедневные задания",f"Ежедневные задания недоступны. Ежедневные задания можно выполнить 1 раз в 24 часа")
            global Points_Counter

            global Person_Info

            p7 = 0
            Competitions_root2 = tkinter.Toplevel()
            Competitions_root2.title("Let's Math Соревнования")
            Competitions_root2.geometry("700x1000")
            Competitions_root2.iconbitmap(r"Logotipe.ico")

            Cp_Label_1 = ttk.Label()
            Cp_Label_2 = ttk.Label()
            Cp_Label_3 = ttk.Label()
            Cp_Label_4 = ttk.Label()
            Cp_Label_5 = ttk.Label()
            Cp_Label_6 = ttk.Label()
            Cp_Label_7 = ttk.Label()
            Cp_Label_8 = ttk.Label()
            Cp_Label_9 = ttk.Label()
            Cp_Label_10 = ttk.Label()
            Cp_Label_11 = ttk.Label()
            Cp_Label_12 = ttk.Label()

            Competitions_numbers_massive_1 = [Cp_Label_1, Cp_Label_2, Cp_Label_3, Cp_Label_4, Cp_Label_5, Cp_Label_6
                , Cp_Label_7, Cp_Label_8, Cp_Label_9, Cp_Label_10, Cp_Label_11, Cp_Label_12]

            Cp_Label1_1 = ttk.Label()
            Cp_Label1_2 = ttk.Label()
            Cp_Label1_3 = ttk.Label()
            Cp_Label1_4 = ttk.Label()
            Cp_Label1_5 = ttk.Label()
            Cp_Label1_6 = ttk.Label()
            Cp_Label1_7 = ttk.Label()
            Cp_Label1_8 = ttk.Label()
            Cp_Label1_9 = ttk.Label()
            Cp_Label1_10 = ttk.Label()
            Cp_Label1_11 = ttk.Label()
            Cp_Label1_12 = ttk.Label()

            Competitions_numbers_massive_2 = [Cp_Label1_1, Cp_Label1_2, Cp_Label1_3, Cp_Label1_4, Cp_Label1_5,
                                              Cp_Label1_6, Cp_Label1_7, Cp_Label1_8, Cp_Label1_9, Cp_Label1_10,
                                              Cp_Label1_11, Cp_Label1_12]

            Cp_Label2_1 = ttk.Label()
            Cp_Label2_2 = ttk.Label()
            Cp_Label2_3 = ttk.Label()
            Cp_Label2_4 = ttk.Label()
            Cp_Label2_5 = ttk.Label()
            Cp_Label2_6 = ttk.Label()
            Cp_Label2_7 = ttk.Label()
            Cp_Label2_8 = ttk.Label()
            Cp_Label2_9 = ttk.Label()
            Cp_Label2_10 = ttk.Label()
            Cp_Label2_11 = ttk.Label()
            Cp_Label2_12 = ttk.Label()

            Competitions_numbers_massive_3 = [Cp_Label2_1, Cp_Label2_2, Cp_Label2_3, Cp_Label2_4, Cp_Label2_5,
                                              Cp_Label2_6, Cp_Label2_7, Cp_Label2_8, Cp_Label2_9, Cp_Label2_10,
                                              Cp_Label2_11, Cp_Label2_12]

            Cp_Label3_1 = ttk.Label()
            Cp_Label3_2 = ttk.Label()
            Cp_Label3_3 = ttk.Label()
            Cp_Label3_4 = ttk.Label()
            Cp_Label3_5 = ttk.Label()
            Cp_Label3_6 = ttk.Label()
            Cp_Label3_7 = ttk.Label()
            Cp_Label3_8 = ttk.Label()
            Cp_Label3_9 = ttk.Label()
            Cp_Label3_10 = ttk.Label()
            Cp_Label3_11 = ttk.Label()
            Cp_Label3_12 = ttk.Label()

            Competitions_numbers_massive_4 = [Cp_Label3_1, Cp_Label3_2, Cp_Label3_3, Cp_Label3_4, Cp_Label3_5,
                                              Cp_Label3_6, Cp_Label3_7, Cp_Label3_8, Cp_Label3_9, Cp_Label3_10,
                                              Cp_Label3_11, Cp_Label3_12]

            Competitions_number = 0

            Cpx = 350
            Cpy = 500

            Cpx1 = 350
            Cpy1 = 600

            Cpx2 = 352
            Cpy2 = 100

            Pcx = 90
            Pcy = 60

            Pcx1 = 100
            Pcy1 = 62

            data_base_assitent.execute("SELECT * FROM data_base_LM")
            Person_Massive = data_base_assitent.fetchall()
            Person_Info = 0
            for l in Person_Massive:
                if Login.get() in l:
                    Person_Info = l

            data_base_assitent.execute("SELECT points FROM data_base_LM WHERE login = ?", (Person_Info[1],))
            point_assistent = data_base_assitent.fetchone()

            Competitions_root_Canvas = Canvas(Competitions_root2, width=700, height=1000, bg="white")
            Competitions_root_Canvas.place(relx=.5, rely=.5, anchor=CENTER)
            Competitions_root_Canvas.create_image(Cpx, Cpy, image=Competitions_image)

            Competitions_root_Canvas.create_image(Cpx1, Cpy1, image=Competitions_image_2)

            Competitions_root_Canvas.create_image(Cpx2, Cpy2, image=Competitions_image_3)

            Competitions_Label_1 = ttk.Label(Competitions_root2, text="Ежедневные Задания", background="#FFD700",
                                             font="Arial, 20")
            Competitions_Label_1.place(relx=.5, rely=.06, anchor=CENTER)

            Competitions_root_Canvas.create_image(Pcx, Pcy, image=Competitions_image_4)

            Competitions_root_Canvas.create_text(Pcx1, Pcy1, text=f"{int(point_assistent[0])}", font="Arial, 13")

            def point_uplouder():
                global Person_Info
                data_base_assitent.execute("SELECT points FROM data_base_LM WHERE login = ?",
                                           (Person_Info[1],))
                point_assistent = data_base_assitent.fetchone()

                Competitions_root_Canvas.create_image(Pcx, Pcy, image=Competitions_image_4)

                Competitions_root_Canvas.create_text(Pcx1, Pcy1, text=f"{int(point_assistent[0])}",
                                                     font="Arial, 13")


            def table_uplouder():
                data_base_assitent.execute("SELECT * FROM data_base_LM")
                tabl_massive = data_base_assitent.fetchall()
                tabl_massive_points = []
                tabl_massive_points2 = []
                tabl_massive_surnames = []
                tabl_massive_names = []
                tabl_massive_classes = []

                for n2 in tabl_massive:
                    tabl_massive_points.append(n2[6])
                    tabl_massive_points2.append(n2[6])
                    tabl_massive_surnames.append(n2[3])
                    tabl_massive_names.append(n2[4])
                    tabl_massive_classes.append(n2[5])

                tabl_massive_points.sort()

                p7 = 0

                index_count1 = -1

                for n3 in tabl_massive:
                    index_count1 += 1
                    p7 += 1

                    Competitions_numbers_massive_4[index_count1].config(
                        text=f"{tabl_massive_points[len(tabl_massive_points) - p7]}")

                    Competitions_numbers_massive_1[index_count1].config(
                        text=f"{tabl_massive_surnames[tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points) - p7])]}")

                    Competitions_numbers_massive_2[index_count1].config(
                        text=f"{tabl_massive_names[tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points) - p7])]}")

                    Competitions_numbers_massive_3[index_count1].config(
                        text=f"{tabl_massive_classes[tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points) - p7])]}")

                    tabl_massive_surnames.pop(
                        tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points) - p7]))

                    tabl_massive_names.pop(
                        tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points) - p7]))

                    tabl_massive_classes.pop(
                        tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points) - p7]))

                    tabl_massive_points2.pop(
                        tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points) - p7]))

            p7 = 0

            Competitions_Button_point_uploud = ttk.Button(Competitions_root2, text="Обновить", command=point_uplouder)
            Competitions_Button_point_uploud.place(relx=.14, rely=.1, anchor=CENTER)

            Competitions_Button_table_uploud = ttk.Button(Competitions_root2, text="Обновить", command=table_uplouder,width=20)
            Competitions_Button_table_uploud.place(relx=.88, rely=.2, anchor=CENTER)

            Competitions_Button = ttk.Button(Competitions_root2, text="Начать", width=107, command=Daily_Ex)
            Competitions_Button.place(relx=.5, rely=.145, anchor=CENTER)

            for i in range(12):
                Competitions_Label = ttk.Label(Competitions_root2, text=f"#{i + 1}", font="Arial, 20",
                                               background="white")
                Competitions_Label.place(relx=.1, rely=.305 + Competitions_number, anchor=CENTER)

                Competitions_numbers_massive_1[i] = ttk.Label(Competitions_root2, text="", background="white",
                                                              font="Arial, 15")
                Competitions_numbers_massive_1[i].place(relx=.317, rely=.305 + Competitions_number, anchor=CENTER)

                Competitions_numbers_massive_2[i] = ttk.Label(Competitions_root2, text="", background="white",
                                                              font="Arial, 15")
                Competitions_numbers_massive_2[i].place(relx=.525, rely=.305 + Competitions_number, anchor=CENTER)

                Competitions_numbers_massive_3[i] = ttk.Label(Competitions_root2, text="", background="white",
                                                              font="Arial, 15")
                Competitions_numbers_massive_3[i].place(relx=.7, rely=.305 + Competitions_number, anchor=CENTER)

                Competitions_numbers_massive_4[i] = ttk.Label(Competitions_root2, text="", background="white",
                                                              font="Arial, 15")
                Competitions_numbers_massive_4[i].place(relx=.88, rely=.305 + Competitions_number, anchor=CENTER)

                Competitions_number += 0.05845

            data_base_assitent.execute("SELECT * FROM data_base_LM")
            tabl_massive = data_base_assitent.fetchall()
            tabl_massive_points = []
            tabl_massive_points2 = []
            tabl_massive_surnames = []
            tabl_massive_names = []
            tabl_massive_classes = []

            for n2 in tabl_massive:
                tabl_massive_points.append(n2[6])
                tabl_massive_points2.append(n2[6])
                tabl_massive_surnames.append(n2[3])
                tabl_massive_names.append(n2[4])
                tabl_massive_classes.append(n2[5])


            tabl_massive_points.sort()

            p7 = 0

            index_count1 = -1

            for n3 in tabl_massive:
                index_count1 += 1
                p7 += 1

                Competitions_numbers_massive_4[index_count1].config(text = f"{tabl_massive_points[len(tabl_massive_points)-p7]}")

                Competitions_numbers_massive_1[index_count1].config(text=f"{tabl_massive_surnames[tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points)-p7])]}")

                Competitions_numbers_massive_2[index_count1].config(text=f"{tabl_massive_names[tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points)-p7])]}")

                Competitions_numbers_massive_3[index_count1].config(text=f"{tabl_massive_classes[tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points)-p7])]}")

                tabl_massive_surnames.pop(tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points)-p7]))

                tabl_massive_names.pop(tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points)-p7]))

                tabl_massive_classes.pop(tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points)-p7]))

                tabl_massive_points2.pop(tabl_massive_points2.index(tabl_massive_points[len(tabl_massive_points)-p7]))
    p7 = 0

    Log_root = tkinter.Toplevel()
    Log_root.title("Login/Registration")
    Log_root.geometry("350x350")
    Log_root.iconbitmap(r"Logotipe.ico")

    Log_label = ttk.Label(Log_root, text = "Авторизация", font=("Arial", 25))
    Log_label.place(relx = 0.5, rely = 0.1, anchor = CENTER)
    Log_label_1 = ttk.Label(Log_root,text = "Войдите в свою учётную запись", font=("Arial", 11))
    Log_label_1.place(relx = 0.5, rely = 0.2, anchor = CENTER)

    Login_Input = ttk.Entry(Log_root, width = 40, textvariable = Login)
    Login_Input.place(relx = 0.5, rely = 0.4, anchor = CENTER)
    Login_Input.delete(0, END)
    Login_Input.insert(0, "Логин")

    Password_Input = ttk.Entry(Log_root, width = 40, textvariable = Password)
    Password_Input.place(relx = 0.5, rely = 0.5, anchor = CENTER)
    Password_Input.delete(0, END)
    Password_Input.insert(0, "Пароль")

    Login_Button = ttk.Button(Log_root, text = "Войти", width = 40, command = login)
    Login_Button.place(relx = 0.5, rely = 0.6, anchor = CENTER)

    Register_Label = ttk.Label(Log_root, text = "Нет учётной записи?", font=("Arial", 11))
    Register_Label.place(relx = 0.5, rely = 0.8, anchor = CENTER)

    Register_Button = ttk.Button(Log_root, text = "Регистрация", width = 21, command = registration)
    Register_Button.place(relx = 0.5, rely = 0.9, anchor = CENTER)


def References():
    messagebox.showinfo("Справка","Let's Math - проект, созданный для популяризации точных наук, таких как геометрия и алгебра, "
                                  "чтобы дети смогли подключиться к процессу изучения этих наук не только с теоритической части, но и с практической,"
                                  "с возможностью выпольнять ежедневные задания и бороться за места в таблицах лидеров. Проект подготовил Ковригин Данил")




def main_lobby():

    def subject_choice_Algebra():
        Subject_input.delete(0, END)
        Subject_input.insert(0,"Алгебра")

    def subject_choice_Geometry():
        Subject_input.delete(0, END)
        Subject_input.insert(0,"Геометрия")

    def themes():

        main_root.destroy()

        if Class_number.get() not in Classes:
            messagebox.showinfo("Ошбика","Выберите класс от 5 до 11")

        else:

            if  subject_choose.get() == "Алгебра":
                themes_algebra_root = tkinter.Toplevel()
                themes_algebra_root.geometry("300x500")
                themes_algebra_root.iconbitmap(r"Logotipe.ico")
                themes_algebra_root.title("Алгбера")

                def algebra_teoretic():

                    if algebra_theme_choice.get() not in All_theme_algebra:
                        messagebox.showinfo("Ошибка", "Выберите тему из списка")

                    else:
                        if algebra_theme_choice.get() == "Натуральные числа":
                            al_teoretic_root1 = tkinter.Toplevel()
                            al_teoretic_root1.geometry("800x800")
                            al_teoretic_root1.title("Геометрия Алгбера")
                            al_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(al_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=al_teory_image1)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(al_teoretic_root1 , orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))

                        if algebra_theme_choice.get() == "Отношения, пропорции, проценты":
                            al_teoretic_root1 = tkinter.Toplevel()
                            al_teoretic_root1.geometry("800x800")
                            al_teoretic_root1.title("Геометрия Алгбера")
                            al_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(al_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=al_teory_image2)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(al_teoretic_root1, orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))

                        if algebra_theme_choice.get() == "Математические модели":
                            al_teoretic_root1 = tkinter.Toplevel()
                            al_teoretic_root1.geometry("800x800")
                            al_teoretic_root1.title("Геометрия Алгбера")
                            al_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(al_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=al_teory_image3)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(al_teoretic_root1, orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))

                        if algebra_theme_choice.get() == "Алгебраические дроби. Арифметические операции над алгебраическими дробями":
                            al_teoretic_root1 = tkinter.Toplevel()
                            al_teoretic_root1.geometry("800x800")
                            al_teoretic_root1.title("Геометрия Алгбера")
                            al_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(al_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=al_teory_image4)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(al_teoretic_root1, orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))

                        if algebra_theme_choice.get() == "Неравенства и системы неравенств":
                            al_teoretic_root1 = tkinter.Toplevel()
                            al_teoretic_root1.geometry("800x800")
                            al_teoretic_root1.title("Геометрия Алгбера")
                            al_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(al_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=al_teory_image5)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(al_teoretic_root1, orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))

                def geometry_practic():

                    def algebra_answer_check():
                        if Class_number.get() == "8":
                            if algebra_theme_choice.get() == "Алгебраические дроби. Арифметические операции над алгебраическими дробями":
                                if random_question == 1:
                                    if al_practic_ansver_input_get.get() == "-0,125" or al_practic_ansver_input_get.get() == "-0.125":
                                        messagebox.showinfo("Проверка","Правильный ответ!")

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")

                                elif random_question == 2:
                                    if al_practic_ansver_input_get.get() == "54":
                                        messagebox.showinfo("Проверка", "Правильный ответ!")

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")

                                elif random_question == 3:
                                    if al_practic_ansver_input_get.get() == "-6":
                                        messagebox.showinfo("Проверка", "Правильный ответ!")

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")

                        elif Class_number.get() == "7":
                            if algebra_theme_choice.get() == "Математические модели":

                                if random_question == 1:
                                    if al_practic_ansver_input_get.get() == "2":
                                        messagebox.showinfo("Проверка", "Правильный ответ!")

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")

                                elif random_question == 2:
                                    if al_practic_ansver_input_get.get() == "2":
                                        messagebox.showinfo("Проверка", "Правильный ответ!")

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")

                        elif Class_number.get() == "6":
                            if algebra_theme_choice.get() == "Отношения, пропорции, проценты":

                                if random_question == 1:
                                    if al_practic_ansver_input_get.get() == "1/1.2":
                                        messagebox.showinfo("Проверка", "Правильный ответ!")

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")

                                elif random_question == 2:
                                    if al_practic_ansver_input_get.get() == "12288":
                                        messagebox.showinfo("Проверка", "Правильный ответ!")

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")


                        elif Class_number.get() == "5":
                            if algebra_theme_choice.get() == "Натуральные числа":

                                if random_question == 1:

                                    if al_practic_ansver_input_get.get() == "1":
                                        messagebox.showinfo("Проверка", "Правильный ответ!")

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")

                                elif random_question == 2:

                                    if al_practic_ansver_input_get.get() == "2":
                                        messagebox.showinfo("Проверка", "Правильный ответ!")

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")

                    gmx11 = 340
                    gmy11 = 200

                    gmx1 = 10
                    gmy1 = 10
                    gmx2 = 690
                    gmy2 = 320

                    gmxx1 = 10
                    gmyy1 = 340
                    gmxx2 = 690
                    gmyy2 = 385

                    gmx12 = 350
                    gmy12 = 175

                    gmx13 = 100
                    gmy13 = 220

                    gm_pactic_root = tkinter.Toplevel()
                    gm_pactic_root.geometry("700x400")
                    gm_pactic_root.title("Алгебра Практика")
                    gm_pactic_root.iconbitmap(r"Logotipe.ico")
                    gm_practic_canvas = Canvas(gm_pactic_root, width=700, height=400, bg="white")
                    gm_practic_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                    gm_practic_canvas.create_image(gmx11, gmy11, image=gm_practic_image)
                    gm_practic_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700", outline="#FFA500")

                    gm_practic_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2, fill="#FFD700", outline="#FFA500")

                    gm_practic_ansver_input = ttk.Entry(gm_pactic_root, width=55, font="Arial, 13",textvariable=al_practic_ansver_input_get)
                    gm_practic_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                    gm_practic_ansver_Button = ttk.Button(gm_pactic_root, text="Ответить", width=23,command=algebra_answer_check)
                    gm_practic_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                    if Class_number.get() == "8":
                        if algebra_theme_choice.get() == "Алгебраические дроби. Арифметические операции над алгебраическими дробями":
                            random_question = random.randint(1,3)

                            if random_question == 1:
                                gm_practic_canvas.create_image(gmx11, gmy11, image = al_practic_image1)
                                Ex_text_2 = ttk.Label(gm_pactic_root, text="При каком значении переменной равна нулю алгебраическая дробь", background="#FFD700", font = "Arial,19")
                                Ex_text_2.place(relx=.5, rely=.2, anchor=CENTER)

                            elif random_question == 2:
                                gm_practic_canvas.create_image(gmx12, gmy12, image = al_practic_image2)
                                Ex_text_4 = ttk.Label(gm_pactic_root, text="Найти корень уравнения", background="#FFD700", font = "Arial,25")
                                Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)

                            elif random_question == 3:
                                gm_practic_canvas.create_image(gmx12, gmy12, image=al_practic_image3)
                                Ex_text_4 = ttk.Label(gm_pactic_root, text="Найти корень уравнения",background="#FFD700", font="Arial,25")
                                Ex_text_4.place(relx=.5, rely=.2, anchor=CENTER)


                    elif Class_number.get() == "7":
                        if algebra_theme_choice.get() == "Математические модели":
                            random_question = random.randint(1, 2)

                            if random_question == 1:
                                Ex_text_2 = ttk.Label(gm_pactic_root, text="Перейти от словесной модели к математической:", background="#FFD700",font = "Arial, 13")
                                Ex_text_2.place(relx=.3, rely=.15, anchor=CENTER)

                                Ex_text_3 = ttk.Label(gm_pactic_root, text="Произведение чисел p и q равно 9", background="#FFD700",font = "Arial, 11")
                                Ex_text_3.place(relx=.2, rely=.25, anchor=CENTER)

                                gm_practic_canvas.create_image(gmx13, gmy13, image=al_practic_image4)


                            elif random_question == 2:
                                Ex_text_2 = ttk.Label(gm_pactic_root, text="Определить, какая графическая модель соответствует ситуации:", background="#FFD700",font = "Arial, 13")
                                Ex_text_2.place(relx=.4, rely=.15, anchor=CENTER)

                                Ex_text_3 = ttk.Label(gm_pactic_root, text="На координатной прямой точка А расположена правее точки B", background="#FFD700",font = "Arial, 11")
                                Ex_text_3.place(relx=.35, rely=.25, anchor=CENTER)

                                gm_practic_canvas.create_image(gmx13, gmy13, image=al_practic_image5)

                    elif Class_number.get() == "6":
                        if algebra_theme_choice.get() == "Отношения, пропорции, проценты":
                            random_question = random.randint(1, 2)

                            if random_question == 1:
                                Ex_text_1 = ttk.Label(gm_pactic_root, text="Для приготовления сметанного крема использовали 1кг сахарного песка и 1.2кг сметаны. Запишите отношение", width=110, background="#FFD700")
                                Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                Ex_text_2 = ttk.Label(gm_pactic_root, text="массы сахарного песка к массе сметаны. Ответ дайте в виде обыкновенной дроби", width=110, background="#FFD700")
                                Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                                Ex_text_4 = ttk.Label(gm_pactic_root, text='Для выражения обыкновенной дроби используйте "/"', width=110, background="#FFD700")
                                Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)


                            elif random_question == 2:
                                Ex_text_1 = ttk.Label(gm_pactic_root, text="Банк начисляет 2.4% годовых по вкладам. Василий положил на счёт в банке 12000р.", width=110, background="#FFD700")
                                Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                                Ex_text_2 = ttk.Label(gm_pactic_root, text="Вычислите, какая сумма через год будет лежать на счёте у Василия", width=110, background="#FFD700")
                                Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                    elif Class_number.get() == "5":
                        if algebra_theme_choice.get() == "Натуральные числа":
                            random_question = random.randint(1, 2)

                            if random_question == 1:
                                Ex_text_2 = ttk.Label(gm_pactic_root,text="Какая математическая модель соответствует выражению, записанному на обычном языке",background="#FFD700", font="Arial, 11")
                                Ex_text_2.place(relx=.48, rely=.15, anchor=CENTER)

                                Ex_text_3 = ttk.Label(gm_pactic_root,text="Произведение чисел a и b равно 6",background="#FFD700", font="Arial, 11")
                                Ex_text_3.place(relx=.2, rely=.25, anchor=CENTER)

                                gm_practic_canvas.create_image(gmx13, gmy13, image=al_practic_image6)

                            elif random_question == 2:
                                Ex_text_2 = ttk.Label(gm_pactic_root, text="Перейти от словесной модели к математической:", background="#FFD700",font = "Arial, 13")
                                Ex_text_2.place(relx=.3, rely=.15, anchor=CENTER)

                                Ex_text_3 = ttk.Label(gm_pactic_root, text="Произведение чисел p и q равно 9", background="#FFD700",font = "Arial, 11")
                                Ex_text_3.place(relx=.2, rely=.25, anchor=CENTER)

                                gm_practic_canvas.create_image(gmx13, gmy13, image=al_practic_image4)


                themes_algebra_canvas = Canvas(themes_algebra_root, width=300, height=500, bg="white")
                themes_algebra_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                themes_algebra_canvas.create_image(bgx2, bgy2, image=background_1_image)
                themes_algebra_canvas.create_rectangle(tax1, tay1, tax2, tay2, fill="#FFD700", outline="#FFA500")

                def on_enter_Teory(event):
                    Teory.config(width=18)

                def on_leave_Teory(event):
                    Teory.config(width=16)

                Teory = ttk.Button(themes_algebra_root, text="Теория", width = 16, command = algebra_teoretic)
                Teory.place(relx=.3, rely=.58, anchor=CENTER)
                Teory.bind("<Enter>", on_enter_Teory)
                Teory.bind("<Leave>", on_leave_Teory)

                def on_enter_Practic(event):
                    Practic.config(width=18)

                def on_leave_Practic(event):
                    Practic.config(width=16)

                Practic = ttk.Button(themes_algebra_root, text="Практика", width = 16, command = geometry_practic)
                Practic.place(relx=.7, rely=.58, anchor=CENTER)
                Practic.bind("<Enter>", on_enter_Practic)
                Practic.bind("<Leave>", on_leave_Practic)

                if Class_number.get() == "5":
                    Class_five_combobox_algebra = ttk.Combobox(themes_algebra_root, values = Class_five_theme_algebra, width = 34, textvariable = algebra_theme_choice)
                    Class_five_combobox_algebra.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "6":
                    Class_six_combobox_algebra = ttk.Combobox(themes_algebra_root, values = Class_six_theme_algebra, width = 34, textvariable = algebra_theme_choice)
                    Class_six_combobox_algebra.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "7":
                    Class_seven_combobox_algebra = ttk.Combobox(themes_algebra_root, values = Class_seven_theme_algebra, width = 34, textvariable = algebra_theme_choice)
                    Class_seven_combobox_algebra.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "8":
                    Class_eight_combobox_algebra = ttk.Combobox(themes_algebra_root, values = Class_eight_theme_algebra, width = 34, textvariable = algebra_theme_choice)
                    Class_eight_combobox_algebra.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "9":
                    Class_nine_combobox_algebra = ttk.Combobox(themes_algebra_root, values = Class_nine_theme_algebra, width = 34, textvariable = algebra_theme_choice)
                    Class_nine_combobox_algebra.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "10":
                    Class_ten_combobox_algebra = ttk.Combobox(themes_algebra_root, values = Class_ten_theme_algebra, width = 34, textvariable = algebra_theme_choice)
                    Class_ten_combobox_algebra.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "11":
                    Class_eleven_combobox_algebra = ttk.Combobox(themes_algebra_root, values = Class_eleven_theme_algebra, width = 34, textvariable = algebra_theme_choice)
                    Class_eleven_combobox_algebra.place(relx=.5, rely=.5, anchor=CENTER)

            elif subject_choose.get() == "Геометрия":
                teory_geometry_root = tkinter.Toplevel()
                teory_geometry_root.geometry("300x500")
                teory_geometry_root.iconbitmap(r"Logotipe.ico")
                teory_geometry_root.title("Геометрия")

                def geometry_teoretic():

                    if geometry_theme_choice.get() not in All_theme_geometry:
                        messagebox.showinfo("Ошибка","Выберите тему из списка")

                    else:
                        if geometry_theme_choice.get() == "Признаки равенства треугольников":
                            gm_teoretic_root1 = tkinter.Toplevel()
                            gm_teoretic_root1.geometry("800x800")
                            gm_teoretic_root1.title("Геометрия Теория")
                            gm_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(gm_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=gm_teory_image4)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(gm_teoretic_root1, orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))

                        if geometry_theme_choice.get() == "Окружность и круг. Число Пи. Длина окружности. Площадь круга":
                            gm_teoretic_root1 = tkinter.Toplevel()
                            gm_teoretic_root1.geometry("800x800")
                            gm_teoretic_root1.title("Геометрия Теория")
                            gm_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(gm_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=gm_teory_image3)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(gm_teoretic_root1, orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))


                        if geometry_theme_choice.get() == "Измерение углов треугольников":
                            gm_teoretic_root1 = tkinter.Toplevel()
                            gm_teoretic_root1.geometry("800x800")
                            gm_teoretic_root1.title("Геометрия Теория")
                            gm_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(gm_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=gm_teory_image2)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(gm_teoretic_root1, orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))


                        if geometry_theme_choice.get() == "Площади геометрических фигур":
                            gm_teoretic_root1 = tkinter.Toplevel()
                            gm_teoretic_root1.geometry("800x800")
                            gm_teoretic_root1.title("Геометрия Теория")
                            gm_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(gm_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=gm_teory_image1)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(gm_teoretic_root1, orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))

                        if geometry_theme_choice.get() == "Векторы":
                            gm_teoretic_root1 = tkinter.Toplevel()
                            gm_teoretic_root1.geometry("800x800")
                            gm_teoretic_root1.title("Геометрия Теория")
                            gm_teoretic_root1.iconbitmap(r"Logotipe.ico")

                            x = 150
                            y = 100

                            frame = ttk.Frame(gm_teoretic_root1, width=800, height=800)
                            frame.place(relx=.5, rely=.5, anchor=CENTER)

                            canvas = Canvas(frame, width=800, height=800)
                            canvas.create_image(x, y, image=gm_teory_image5)
                            canvas.pack(side=LEFT)

                            scrollbar = ttk.Scrollbar(gm_teoretic_root1, orient='vertical', command=canvas.yview)
                            scrollbar.pack(side=RIGHT, fill=Y)

                            canvas.configure(yscrollcommand=scrollbar.set)

                            text_frame = ttk.Frame(canvas)
                            canvas.create_window((0, 0), window=text_frame, anchor='nw')

                            text_frame.update_idletasks()
                            canvas.config(scrollregion=canvas.bbox('all'))

                def geometry_practic():

                    def geometry_answer_check():
                        if Class_number.get() == "8":
                            if geometry_theme_choice.get() == "Площади геометрических фигур":
                                if random_question == 1:
                                    formula = A * B
                                    if int(gm_practic_ansver_input_get.get()) == formula:
                                         messagebox.showinfo('Проверка','Правильный ответ!')

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")

                                elif random_question == 2:
                                    formula = A * B / 2
                                    if int(gm_practic_ansver_input_get.get()) == formula:
                                        messagebox.showinfo('Проверка', 'Правильный ответ!')

                                    else:
                                        messagebox.showinfo("Проверка",
                                                            "Неправильный ответ!")

                                elif random_question == 3:
                                    formula1 = (A + B + C)/2
                                    formula = formula1*(formula1 - A)*(formula1 - B)*(formula1 - C)
                                    if int(gm_practic_ansver_input_get.get()) == formula:
                                        messagebox.showinfo('Проверка', 'Правильный ответ!')

                                    else:
                                        messagebox.showinfo("Проверка","Неправильный ответ!")

                                elif random_question == 4:
                                    formula = (A+B) * C / 2
                                    if int(gm_practic_ansver_input_get.get()) == formula:
                                        messagebox.showinfo('Проверка', 'Правильный ответ!')

                                    else:
                                        messagebox.showinfo("Проверка","Неправильный ответ!")

                        if Class_number.get() == "5":
                            if geometry_theme_choice.get() == "Измерение углов треугольников":
                                formula = 180 - A - B
                                if int(gm_practic_ansver_input_get.get()) == formula:
                                    messagebox.showinfo('Проверка', 'Правильный ответ!')

                                else:
                                    messagebox.showinfo("Проверка","Неправильный ответ!")
                        if Class_number.get() == "6":
                            if geometry_theme_choice.get() == "Окружность и круг. Число Пи. Длина окружности. Площадь круга":
                                if random_question == 1:
                                    formula = 2*3.14*R
                                    if float(gm_practic_ansver_input_get.get()) == formula:
                                        messagebox.showinfo('Проверка', 'Правильный ответ!')

                                    else:
                                        messagebox.showinfo("Проверка","Неправильный ответ!")
                                        print(formula)

                                if random_question == 2:
                                    formula = 3.14*R*R
                                    if float(gm_practic_ansver_input_get.get()) == formula:
                                        messagebox.showinfo('Проверка', 'Правильный ответ!')

                                    else:
                                        messagebox.showinfo("Проверка", "Неправильный ответ!")
                                        print(formula)
                        if Class_number.get() == "7":
                            if geometry_theme_choice.get() == "Признаки равенства треугольников":
                                if random_question == 1:
                                    if gm_practic_ansver_input_get.get() == 'Да':
                                        messagebox.showinfo('Проверка', 'Правильный ответ!')

                                    else:
                                        messagebox.showinfo("Проверка","Неправильный ответ!")

                                elif random_question == 2:
                                    if gm_practic_ansver_input_get.get() == 'Нет':
                                        messagebox.showinfo('Проверка', 'Правильный ответ!')

                                    else:
                                        messagebox.showinfo("Проверка","Неправильный ответ!")

                                elif random_question == 3:
                                    if gm_practic_ansver_input_get.get() == 'Да':
                                        messagebox.showinfo('Проверка', 'Правильный ответ!')

                                    else:
                                        messagebox.showinfo("Проверка","Неправильный ответ!")


                    gmx11 = 350
                    gmy11 = 200

                    gmx1 = 10
                    gmy1 = 10
                    gmx2 = 690
                    gmy2 = 320

                    gmxx1 = 10
                    gmyy1 = 340
                    gmxx2 = 690
                    gmyy2 = 385

                    gm_pactic_root = tkinter.Toplevel()
                    gm_pactic_root.geometry("700x400")
                    gm_pactic_root.title("Геометрия Практика")
                    gm_pactic_root.iconbitmap(r"Logotipe.ico")
                    gm_practic_canvas = Canvas(gm_pactic_root, width = 700, height = 400, bg = "white")
                    gm_practic_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                    gm_practic_canvas.create_image(gmx11, gmy11, image = gm_practic_image)
                    gm_practic_canvas.create_rectangle(gmx1, gmy1, gmx2, gmy2, fill="#FFD700", outline="#FFA500")

                    gm_practic_canvas.create_rectangle(gmxx1, gmyy1, gmxx2, gmyy2, fill="#FFD700", outline="#FFA500")

                    gm_practic_ansver_input = ttk.Entry(gm_pactic_root, width = 55, font = "Arial, 13", textvariable = gm_practic_ansver_input_get)
                    gm_practic_ansver_input.place(relx=.38, rely=.9, anchor=CENTER)

                    gm_practic_ansver_Button = ttk.Button(gm_pactic_root, text = "Ответить", width = 23, command = geometry_answer_check)
                    gm_practic_ansver_Button.place(relx=.87, rely=.9, anchor=CENTER)

                    Ex_text_1 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_1.place(relx=.5, rely=.1, anchor=CENTER)

                    Ex_text_2 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_2.place(relx=.5, rely=.15, anchor=CENTER)

                    Ex_text_3 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_3.place(relx=.5, rely=.2, anchor=CENTER)

                    Ex_text_4 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_4.place(relx=.5, rely=.25, anchor=CENTER)

                    Ex_text_5 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_5.place(relx=.5, rely=.3, anchor=CENTER)

                    Ex_text_6 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_6.place(relx=.5, rely=.35, anchor=CENTER)

                    Ex_text_7 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_7.place(relx=.5, rely=.4, anchor=CENTER)

                    Ex_text_8 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_8.place(relx=.5, rely=.45, anchor=CENTER)

                    Ex_text_9 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_9.place(relx=.5, rely=.5, anchor=CENTER)

                    Ex_text_10 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_10.place(relx=.5, rely=.55, anchor=CENTER)

                    Ex_text_11 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_11.place(relx=.5, rely=.6, anchor=CENTER)

                    Ex_text_12 = ttk.Label(gm_pactic_root, text = "", width = 110, background = "#FFD700")
                    Ex_text_12.place(relx=.5, rely=.65, anchor=CENTER)

                    if Class_number.get() == "8":
                        if geometry_theme_choice.get() == "Площади геометрических фигур":
                            random_question = random.randint(1,4)
                            if random_question == 1:
                                A = random.randint(3,12)
                                B = random.randint(5,15)
                                Ex_text_1.config(text = f'Высота параллелограмма равна {A}, чему равна площадь данной фигуры, если известно что сторона,к которой')
                                Ex_text_2.config(text = f'прилегает высота равна {B}')

                            elif random_question == 2:
                                A = random.randint(3,12)
                                B = random.randint(5,15)
                                Ex_text_1.config(text = f'Высота треугольника равна {A}, чему равна площадь данного треугольника, если изветсно что сторона,к которой')
                                Ex_text_2.config(text = f'прилегает высота равна {B}')

                            elif random_question == 3:
                                A = random.randint(8,12)
                                B = random.randint(10,13)
                                C = random.randint(3,6)
                                Ex_text_1.config(text = f'Вычислите площадь прямоугольного треугольника, если его стороны равны {A}, {B}, {C}')

                            elif random_question == 4:
                                A = random.randint(3,12)
                                B = random.randint(5,15)
                                C = random.randint(3,10)
                                Ex_text_1.config(text = f'Вычислите площадь трапеции, если её основания равны {A} и {B}, а высота равна {C}')

                    if Class_number.get() == "5":
                        if geometry_theme_choice.get() == "Измерение углов треугольников":
                            A = random.randint(30,60)
                            B = random.randint(40,80)
                            Ex_text_1.config(text = f'Два угла треугольника равны {A} и {B}, чему равен 3 угол?')

                    if Class_number.get() == "6":
                        if geometry_theme_choice.get() == "Окружность и круг. Число Пи. Длина окружности. Площадь круга":
                            random_question = random.randint(1, 2)
                            R = random.randint(5,12)

                            if random_question == 1:
                                Ex_text_1.config(text =f'Радиус окружности равен {R}, найдите длину этой окружности')

                            if random_question == 2:
                                Ex_text_1.config(text =f'Радиус окружности равен {R}, найдите площадь этой окружности')

                    if Class_number.get() == "7":
                        if geometry_theme_choice.get() == "Признаки равенства треугольников":
                            random_question = random.randint(1, 3)
                            if random_question == 1:
                                Ex_text_1.config(text = "Если катеты одного равнобедренного треугольника равны двум катетам другого равнобедренного,")
                                Ex_text_2.config(text='эти треугольники равны?(Да или Нет)')
                            elif random_question == 2:
                                Ex_text_1.config(text = "Если два угла одного треугольника, равны двум углам другого треугольника, эти треугольники")
                                Ex_text_2.config(text='равны?(Да или Нет)')
                            elif random_question == 3:
                                Ex_text_1.config(text = "Если соответственные углы двух прямоугольных треугольников равны 45 градусов, эти треугольники")
                                Ex_text_2.config(text='равны?(Да или Нет)')


                teory_geometry_canvas = Canvas(teory_geometry_root, width=300, height=500, bg="white")
                teory_geometry_canvas.place(relx=.5, rely=.5, anchor=CENTER)
                teory_geometry_canvas.create_image(bgx2, bgy2, image=background_1_image)
                teory_geometry_canvas.create_rectangle(tax1, tay1, tax2, tay2, fill="#FFD700", outline="#FFA500")

                def on_enter_Teory(event):
                    Teory.config(width=18)

                def on_leave_Teory(event):
                    Teory.config(width=16)

                Teory = ttk.Button(teory_geometry_root, text="Теория", width = 16, command = geometry_teoretic)
                Teory.place(relx=.3, rely=.58, anchor=CENTER)
                Teory.bind("<Enter>", on_enter_Teory)
                Teory.bind("<Leave>", on_leave_Teory)

                def on_enter_Practic(event):
                    Practic.config(width=18)

                def on_leave_Practic(event):
                    Practic.config(width=16)


                Practic = ttk.Button(teory_geometry_root, text="Практика", width = 16, command = geometry_practic)
                Practic.place(relx=.7, rely=.58, anchor=CENTER)
                Practic.bind("<Enter>", on_enter_Practic)
                Practic.bind("<Leave>", on_leave_Practic)

                if Class_number.get() == "5":
                    Class_five_combobox_geometry = ttk.Combobox(teory_geometry_root, values = Class_five_theme_geometry, width = 34, textvariable = geometry_theme_choice)
                    Class_five_combobox_geometry.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "6":
                    Class_six_combobox_geometry = ttk.Combobox(teory_geometry_root, values = Class_six_theme_geometry, width = 34, textvariable = geometry_theme_choice)
                    Class_six_combobox_geometry.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "7":
                    Class_seven_combobox_geometry = ttk.Combobox(teory_geometry_root, values = Class_seven_theme_geometry, width = 34, textvariable = geometry_theme_choice)
                    Class_seven_combobox_geometry.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "8":
                    Class_eight_combobox_geometry = ttk.Combobox(teory_geometry_root, values = Class_eight_theme_geometry, width = 34, textvariable = geometry_theme_choice)
                    Class_eight_combobox_geometry.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "9":
                    Class_nine_combobox_geometry = ttk.Combobox(teory_geometry_root, values = Class_nine_theme_geometry, width = 34, textvariable = geometry_theme_choice)
                    Class_nine_combobox_geometry.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "10":
                    Class_ten_combobox_geometry = ttk.Combobox(teory_geometry_root, values = Class_ten_theme_geometry, width = 34, textvariable = geometry_theme_choice)
                    Class_ten_combobox_geometry.place(relx=.5, rely=.5, anchor=CENTER)

                elif Class_number.get() == "11":
                    Class_eleven_combobox_geometry = ttk.Combobox(teory_geometry_root, values = Class_eleven_theme_geometry, width = 34, textvariable = geometry_theme_choice)
                    Class_eleven_combobox_geometry.place(relx=.5, rely=.5, anchor=CENTER)


    x1 = 75
    y1 = 100
    x2 = 280
    y2 = 280

    mbx1 = 175
    mby1 = 175


    main_root = tkinter.Toplevel()
    main_root.iconbitmap(r"Logotipe.ico")
    main_root.title("Выбор предмета")
    main_root.geometry("350x350")

    Main_Lobby_Canvas = Canvas(main_root, width = 350, height = 350, background="white")
    Main_Lobby_Canvas.place(relx = .5, rely = .5, anchor = CENTER)
    Main_Lobby_Canvas.create_image(mbx1, mby1, image = lobby_image)
    Main_Lobby_Canvas.create_rectangle(x1, y1, x2, y2, fill="#FFD700", outline="#FFA500")

    Subject_input = ttk.Entry(main_root, width = 29, textvariable = subject_choose)
    Subject_input.place(relx = .5, rely = .35, anchor = CENTER)

    Class_choice = ttk.Combobox(main_root, values=Classes, width = 26, textvariable=Class_number)
    Class_choice.place(relx=.5, rely=.44, anchor=CENTER)
    Class_choice.delete(0, END)
    Class_choice.insert(0,"Выберите класс")


    def on_enter_Geometry(event):
        Geometry.config(width=31)

    def on_leave_Geometry(event):
        Geometry.config(width=29)

    Geometry = ttk.Button(main_root, text = "Геометрия", width = 29, command = subject_choice_Geometry)
    Geometry.place(relx = .5, rely = .53, anchor = CENTER)
    Geometry.bind("<Enter>", on_enter_Geometry)
    Geometry.bind("<Leave>", on_leave_Geometry)

    def on_enter_Algebra(event):
        Algebra.config(width=31)

    def on_leave_Algebra(event):
        Algebra.config(width=29)

    Algebra = ttk.Button(main_root, text = "Алгебра", width = 29, command = subject_choice_Algebra)
    Algebra.place(relx = .5, rely = .63, anchor = CENTER)
    Algebra.bind("<Enter>", on_enter_Algebra)
    Algebra.bind("<Leave>", on_leave_Algebra)

    def on_enter_Continue(event):
        Continue.config(width=31)

    def on_leave_Continue(event):
        Continue.config(width=29)

    Continue = ttk.Button(main_root, text = "Продолжить",width = 29, command = themes)
    Continue.place(relx = .5, rely = .73, anchor = CENTER)
    Continue.bind("<Enter>", on_enter_Continue)
    Continue.bind("<Leave>", on_leave_Continue)



Lobby_Canvas = Canvas(root, width = 300, height = 500, bg = "white")
Lobby_Canvas.place(relx = .5, rely = .5, anchor = CENTER)
Lobby_Canvas.create_image(bgx2,bgy2, image=background_1_image)
Lobby_Canvas.create_rectangle(x1, y1, x2, y2, fill = "#FFD700", outline = "#FFA500")
Lobby_Canvas.create_rectangle(x11, y11, x22, y22, fill = "#FFD700", outline = "#FFA500")

def on_enter_Start(event):
    Start.config(width=26)

def on_leave_Start(event):
    Start.config(width=24)

Start = ttk.Button(root, text="Начать", width = 24, command = main_lobby)
Start.place(relx = .5, rely = .5, anchor = CENTER)
Start.bind("<Enter>", on_enter_Start)
Start.bind("<Leave>", on_leave_Start)

def on_enter_Competitions_Bt(event):
    Competitions_Bt.config(width=26)

def on_leave_Competitions_Bt(event):
    Competitions_Bt.config(width=24)

Competitions_Bt = ttk.Button(root, text="Ежедневные задания", command = Login_Registr, width = 24)
Competitions_Bt.place(relx = .5, rely = .6, anchor = CENTER)
Competitions_Bt.bind("<Enter>", on_enter_Competitions_Bt)
Competitions_Bt.bind("<Leave>", on_leave_Competitions_Bt)

def on_enter_Reference(event):
    Reference.config(width=26)

def on_leave_Reference(event):
    Reference.config(width=24)

Reference = ttk.Button(root, text="Справка", command=References, width = 24)
Reference.place(relx = .5, rely = .7 , anchor = CENTER)
Reference.bind("<Enter>", on_enter_Reference)
Reference.bind("<Leave>", on_leave_Reference)

def on_enter_Exite(event):
    Exite.config(width=26)

def on_leave_Exite(event):
    Exite.config(width=24)

Exite = ttk.Button(root, text="Выход", command = exit, width = 24)
Exite.place(relx = .5, rely = .8 , anchor = CENTER)
Exite.bind("<Enter>", on_enter_Exite)
Exite.bind("<Leave>", on_leave_Exite)

Lobby_Canvas.create_text(lb1mx1, lb1my1, text = "Let's Math - проект, созданный для", font = "Arial, 9")
Lobby_Canvas.create_text(lb2mx2, lb2my2, text = "популяризации точных наук", font = "Arial, 9")


root.mainloop()