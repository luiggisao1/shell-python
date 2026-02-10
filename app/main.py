import sys


def main():
    # TODO: Uncomment the code below to pass the first stag
    condition = True
    builtin_commands = ["echo", "exit", "type"]
    while condition:
        sys.stdout.write("$ ")
        command = input().split(" ")[1].strip()

        if command in builtin_commands:
            print(f"{command} is a shell builtin")
        else:
            print(f"{command}: command not found")


if __name__ == "__main__":
    main()
