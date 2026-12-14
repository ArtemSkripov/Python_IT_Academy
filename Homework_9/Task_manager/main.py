from Python_IT_Academy.Homework_9.Task_manager.database import init_db

from Python_IT_Academy.Homework_9.Task_manager.crud import (
    create_user,
    get_all_users,
    get_user_by_id,
    update_user,
    delete_user,
    create_task,
    get_all_tasks,
    get_user_tasks,
    update_task_status,
    update_task,
    delete_task
)


def show_menu():
    print("1. Создать пользователя")
    print("2. Показать всех пользователей")
    print("3. Найти пользователя")
    print("4. Изменить данные пользователя")
    print("5. Удалить пользователя")
    print("6. Создать задачу")
    print("7. Показать все задачи")
    print("8. Показать задачи пользователя")
    print("9. Изменить статус задачи")
    print("10. Изменить задачу")
    print("11. Удалить задачу")
    print("0. Выход")


def main():

    init_db()

    while True:

        show_menu()

        choice = input("Выберите действие: ")

        if choice == "1":

            name = input("Введите имя пользователя: ")
            email = input("Введите email: ")

            user = create_user(name, email)

            if user:
                print(f"Пользователь {user.name} успешно создан!")
            else:
                print("Ошибка! Такой email уже существует.")

        elif choice == "2":

            users = get_all_users()

            if not users:
                print("Пользователей пока нет.")

            for user in users:
                print(f"ID: {user.id} Имя: {user.name} Email: {user.email}")

        elif choice == "3":

            user_id = int(input("Введите ID пользователя: "))

            user = get_user_by_id(user_id)

            if user:
                print(f"ID: {user.id}")
                print(f"Имя: {user.name}")
                print(f"Email: {user.email}")
            else:
                print("Пользователь не найден.")

        elif choice == "4":

            user_id = int(input("Введите ID пользователя: "))

            name = input("Введите новое имя: ")
            email = input("Введите новый email: ")

            result = update_user(user_id, name, email)

            if result:
                print("Данные пользователя успешно изменены.")
            else:
                print("Не удалось изменить пользователя.")

        elif choice == "5":

            user_id = int(input("Введите ID пользователя для удаления: "))

            result = delete_user(user_id)

            if result:
                print("Пользователь и его задачи удалены.")
            else:
                print("Пользователь не найден.")

        elif choice == "6":

            title = input("Введите название задачи: ")
            description = input("Введите описание задачи: ")
            user_id = int(input("Введите ID пользователя: "))

            task = create_task(title, description, user_id)

            if task:
                print("Задача успешно создана!")
            else:
                print("Пользователь с таким ID не найден.")

        elif choice == "7":

            tasks = get_all_tasks()

            if not tasks:
                print("Задач пока нет.")

            for task in tasks:
                print(f"\nID: {task.id}")
                print(f"Название: {task.title}")
                print(f"Описание: {task.description}")
                print(f"Статус: {task.status}")
                print(f"Пользователь: {task.user.name}")

        elif choice == "8":

            user_id = int(input("Введите ID пользователя: "))

            tasks = get_user_tasks(user_id)

            if not tasks:
                print("У этого пользователя нет задач.")

            for task in tasks:
                print(f"\nID: {task.id}")
                print(f"Название: {task.title}")
                print(f"Описание: {task.description}")
                print(f"Статус: {task.status}")

        elif choice == "9":

            task_id = int(input("Введите ID задачи: "))

            print("1. Новая")
            print("2. В работе")
            print("3. Выполнена")

            status_choice = input("Выберите новый статус: ")

            statuses = {
                "1": "Новая",
                "2": "В работе",
                "3": "Выполнена"
            }

            if status_choice not in statuses:
                print("Неверный статус.")
                continue

            result = update_task_status(task_id, statuses[status_choice])

            if result:
                print("Статус успешно изменён.")
            else:
                print("Задача не найдена.")

        elif choice == "10":

            task_id = int(input("Введите ID задачи: "))

            title = input("Введите новое название: ")
            description = input("Введите новое описание: ")

            result = update_task(task_id, title, description)

            if result:
                print("Задача успешно изменена.")
            else:
                print("Задача не найдена.")

        elif choice == "11":

            task_id = int(input("Введите ID задачи для удаления: "))

            result = delete_task(task_id)

            if result:
                print("Задача успешно удалена.")
            else:
                print("Задача не найдена.")

        elif choice == "0":

            print("Программа завершена.")
            break

        else:

            print("Неверная команда. Попробуйте ещё раз.")


if __name__ == "__main__":
    main()