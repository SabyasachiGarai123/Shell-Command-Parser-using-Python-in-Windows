import subprocess
import shlex
import os

def run_shell():
    while True:
        command = input("pyshell> ")

        # Exit command
        if command.strip() == "exit":
            break

        # Built-in cd command
        if command.startswith("cd"):
            try:
                path = command.split(" ", 1)[1]
                os.chdir(path)
            except:
                print("Invalid directory")
            continue

        try:
            # Parse command safely
            args = shlex.split(command)

            # Execute command
            subprocess.run(args, shell=True)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    run_shell()
