from rich import print
import random

word = "ludovic"
my_date = "08121986"

word_lower_hex = [bytes(i, "utf-8").hex() for i in word.lower()]
word_upper_hex = [bytes(i, "utf-8").hex() for i in word.upper()]

my_date_list_str = [my_date[i:i+2] for i in range(0, len(my_date), 2)]
my_date_list_int = [int(my_date[i:i+2]) for i in range(0, len(my_date), 2)]
total_date = sum(my_date_list_int)

print(f"[{'#00FF86'}]{word_lower_hex}[/]")
print(f"[{'#00FF86'}]{word_lower_ascii}[/]")

"""date_mixed = []
error = 0

while len(date_mixed) < (len(my_date_list_str)*6):
    mixed = ""
    while len(mixed) < 6:
        choiced = random.choice(my_date_list_str)
        if choiced not in mixed:
            mixed += choiced
    if mixed not in date_mixed:
        date_mixed.append(mixed)
    else:
        error += 1

index = 0

for i in sorted(date_mixed):
    index += 1
    print(f"[{'#00FF86'}]{index} : {i}[/]")
    
print(f"[{'#00FF86'}]{error}[/]")"""

