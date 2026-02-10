import os
import shutil
import subprocess
import sys


def main():
    builtin_commands = ["echo", "exit", "type"]
    while True:
        sys.stdout.write("$ ")
        input_command = input()
        if input_command.startswith("echo"):
            value = input_command[5:]

            print(f"{value}")
        elif input_command == "pwd":
            print(os.getcwd())
        elif input_command.startswith("type"):
            command = input_command[5:].strip()
            if command in builtin_commands:
                print(f"{command} is a shell builtin")
            else:
                path_string = os.environ.get("PATH")
                if path_string:
                    paths = path_string.split(os.pathsep)
                    found = False
                    for path in paths:
                        if os.access(path + f"/{command}", os.X_OK):
                            print(f"{command} is {path}/{command}")
                            found = True
                            break
                    if not found:
                        print(f"{command}: not found")
                else:
                    return
        elif input_command == "exit":
            return
        else:
            shell_command = input_command.split(" ")[0]
            if shutil.which(shell_command):
                args = input_command.split(" ")[1:]
                subprocess.run([shell_command, *args])
            else:
                print(f"{shell_command}: command not found")


if __name__ == "__main__":
    main()
