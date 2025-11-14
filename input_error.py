from functools import wraps
from typing import Callable, Dict, List, Tuple


def input_error(func: Callable) -> Callable:
    """
    Декоратор для обробки типових помилок введення користувача.

    Обробляємо:
    - ValueError  -> "Give me name and phone please."
    - IndexError  -> "Enter user name."
    - KeyError    -> "No such contact. Please try again."
    """

    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter user name."
        except KeyError:
            return "No such contact. Please try again."

    return inner


def parse_command(user_input: str) -> Tuple[str, List[str]]:
    """
    Парсимо введений рядок:
    перше слово — команда, решта — аргументи.
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []

    command = parts[0].lower()
    args = parts[1:]
    return command, args


@input_error
def add_contact(args: List[str], contacts: Dict[str, str]) -> str:
    """
    Додаємо новий контакт.
    Очікуємо два аргументи: ім'я та телефон.
    """
    name, phone = args  # якщо аргументів не 2 -> ValueError
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: List[str], contacts: Dict[str, str]) -> str:
    """
    Змінюємо телефон існуючого контакту.
    Очікуємо два аргументи: ім'я та новий телефон.
    """
    name, phone = args  # ValueError, якщо не 2 аргументи

    if name not in contacts:
        # Тоді викличе обробку KeyError у декораторі
        raise KeyError(name)

    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args: List[str], contacts: Dict[str, str]) -> str:
    """
    Повертаємо телефон для вказаного контакту.
    """
    name = args[0]          # якщо немає імені -> IndexError
    phone = contacts[name]  # якщо немає такого контакту -> KeyError
    return phone


@input_error
def show_all(args: List[str], contacts: Dict[str, str]) -> str:
    """
    Повертаємо рядок з усіма контактами.
    """
    if not contacts:
        return "No contacts yet."

    lines = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(lines)


def main() -> None:
    contacts: Dict[str, str] = {}

    print("Bot is ready. Type 'hello' to start, 'exit' or 'close' to quit.")

    while True:
        user_input = input("Enter a command: ")

        command, args = parse_command(user_input)

        if not command:
            # Якщо порожній ввід — просто просимо ще раз
            continue

        if command in ("close", "exit", "good_bye", "goodbye"):
            print("Good bye!")
            break

        if command == "hello":
            print("How can I help you?")
            continue

        # А це мапа команд на обробники
        handlers: Dict[str, Callable] = {
            "add": add_contact,
            "change": change_contact,
            "phone": show_phone,
            "all": show_all,
        }

        handler = handlers.get(command)

        if handler is None:
            print("Unknown command. Try again.")
            continue

        result = handler(args, contacts)

        if result:
            print(result)


if __name__ == "__main__":
    main()
