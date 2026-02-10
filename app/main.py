import sys


def main():
    builtin_commands = ["echo", "exit", "type"]
    while True:
        sys.stdout.write("$ ")
        input_command = input()
        if input_command.startswith("echo"):
            value = input_command[5:]

            print(f"{value}")
        elif input_command.startswith("type"):
            command = input_command[5:].strip()
            if command in builtin_commands:
                print(f"{command} is a shell builtin")
            else:
                print(f"{command}: not found")
        elif input_command == "exit":
            return
        else:
            print(f"{input_command}: command not found")


if __name__ == "__main__":
    main()
