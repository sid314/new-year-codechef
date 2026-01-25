import pyfiglet
from rich.console import Console
from rich.text import Text
from time import sleep
import os


def main():
    message = "Happy new year\nWishing you a new year full of\n lesser bugs, cleaner code \n and quicker deploys "
    console = Console()
    for i in range(len(message)):
        sub = Text(pyfiglet.figlet_format(message[:i]), style="bold magenta")
        console.print(sub)

        sleep(0.1)
        os.system("clear")

    console.print(Text(pyfiglet.figlet_format(message), style="bold magenta"))


if __name__ == "__main__":
    main()
