import flet as ft

except_icon = ["OUTLINED", "ROUNDED", "FILL", "SHARP"]
        
rest = []

for i in ft.Icons:
    inside = True
    for e in except_icon:
        if e in i.name:
            inside = False
            break
    if inside:
        rest.append(i)

for r in range(10): 
    print (rest[r].name)