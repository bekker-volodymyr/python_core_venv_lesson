from rich.console import Console
from rich.table import Table

console = Console()

table = Table(title='Список студентів')
table.add_column("Ім'я", style='cyan')
table.add_column("Курсовий проєкт", style='magenta')

table.add_row('Антон', 'Чат-бот')
table.add_row('Марія', 'Гра на Python')

console.print(table)

# import cowsay

# from art import *

# # tprint('Hello')

# art_text = text2art("Hello", font='block', chr_ignore=False)
# # print(art_text)

# tprint("test","rnd-xlarge")

# randart()

# cowsay.cow("Hello!")
# cowsay.dragon("Hello, I am dragon!")
# cowsay.octopus("Hello, I am octopus!") # type: ignore
# cowsay.trex("RAAAAAAAAAAAAAAAAAAAA")
# cowsay.stegosaurus("SDLKFJSLK:DJFLK:S")
