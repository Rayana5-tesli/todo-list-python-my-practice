tasks = ["тренировка","экзамен", "прогулка"]
# tasks = []
def show_tasks():
        if tasks:
            for i in range(len(tasks)):#for i in range (0,1,2)
                print(f"{i+1} , {tasks[i]} " )

            # number = 1
            # for task in tasks:
            #     print(f"{number}) {task}")
            #     number = number + 1
        elif not tasks:
            print("Список пуст")
def add_task():
    task = input("Какую задачу вы бы хотели добавить?")
    tasks.append(task)
    print("Задача добавлена")

def remove_task_text():
    task = input("Какую задачу вы бы хотели удалить?")
    if task in tasks:
        tasks.remove(task)
        print(f"Задача{task} была удалена")
    else:
        print("Такой задачи нет")
def delete_by_index():
    number = input(f"Удалить задачу от 1 до {len(tasks)}:")
    # number= int(number)
    # number= number - 1
    # tasks.pop(number)
    try:
        deleted_task = tasks.pop(int(number) - 1)
        print(f"Задача {deleted_task} удалена")
    except ValueError:
        print("Вводите только цифры")
    except IndexError:
        print("Задача с таким номером нет")

def add_tasks():
    morning_routine = ["Завтра" , "Одеться"]
    tasks.extend(morning_routine)
    print(f"Добавлено {len(morning_routine)}")
while True:
    print("Меню:1. Показать задачи, 2. Добавить задачу (через append), 3. Удалить задачу по тексту,"
          "4. Удалить задачу по номеру ,5. Выйти (через break) 6.Очистить список 7.Автозаполнение")

    answer = input("Меню:")

    if answer == "5":
        break
    elif answer == "1":
        show_tasks()
    elif answer == "2":
        show_tasks()
        add_task()
    elif answer == "3":
        remove_task_text()
    elif answer == "4":
        delete_by_index()
    elif answer == "6":
        show_tasks()
        tasks.clear()
        print("Список очищен")
    elif answer == "7":
        add_tasks()