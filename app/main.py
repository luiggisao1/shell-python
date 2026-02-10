import sys


def main():
    # TODO: Uncomment the code below to pass the first stag
    condition = True
    while condition:
        sys.stdout.write("$ ")
        command = input()
        if command == "exit":
            condition = False
        elif command.startswith("echo"):
            print(f"{command.split('echo')[1].strip()}")
        else:
            print(f"{command}: command not found")


if __name__ == "__main__":
    main()
