def parse_input(user_input):
    parts = user_input.split()
    if not parts:  # якщо рядок порожній
        return None, []
    cmd, *args = parts
    cmd = cmd.strip().lower()
    return cmd, args


def input_error(func):
    def inner(*args, **kwargs):
        try:
            if not args and not kwargs:
                return "No command entered. Please enter a command."
            contacts = None
            if "contacts" in kwargs and isinstance(kwargs["contacts"], dict):
                contacts = kwargs["contacts"]
            else:
                if len(args) >= 2 and isinstance(args[1], dict):
                    contacts = args[1]
                else:
                    for a in args:
                        if isinstance(a, dict):
                            contacts = a
                            break
            data = None
            if args:
                first = args[0]
                if isinstance(first, (list, tuple)):
                    data = first
                elif isinstance(first, str):
                    data = first.split()
            if contacts and data and len(data) >= 2:
                name, phone = data[0], data[1]
                for existing_name, existing_phone in contacts.items():
                    if phone == existing_phone and existing_name != name:
                        return f"This phone number belongs to {existing_name}."
                if func.__name__ == "add_contact" and name in contacts:
                    return f"Contact {name} already exists. If you want to change number please use 'change' command."
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact does not exist."
        except IndexError:
            return "Enter name and phone correctly."
        except TypeError:
            return "No command entered. Please enter a command."
    return inner


@input_error
def add_contact(args, contacts, filename="contacts.txt"):
    name, phone = args
    if name in contacts:
        raise ValueError("Contact already exists.")
    contacts[name] = phone
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{name},{phone}\n")
    return "Contact added."


@input_error
def change_contact(args, contacts, filename="contacts.txt"):
    name, phone = args
    if name not in contacts:
        raise KeyError(name)
    contacts[name] = phone
    with open(filename, "w", encoding="utf-8") as f:
        for n, p in contacts.items():
            f.write(f"{n},{p}\n")
    return "Contact changed."


def load_contacts(filename="contacts.txt"):
    contacts = {}
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                name, phone = line.strip().split(",")
                contacts[name] = phone
    except FileNotFoundError:
        pass
    return contacts


@input_error
def phone_contact(args, contacts):
    name = args[0]
    return f"{name}: {contacts[name]}"


def all_contacts(contacts):
    return [f"{n}: {p}" for n, p in contacts.items()]


def main():
    contacts = load_contacts()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command is None:  # порожній рядок
            print("No command entered. Please enter a command.")
            continue

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(phone_contact(args, contacts))
        elif command == "all":
            print("\n".join(all_contacts(contacts)))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()