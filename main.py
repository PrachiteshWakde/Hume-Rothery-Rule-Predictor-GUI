from Data import elements, colors
import turtle
import pandas
import time







def check_valency(element_1, element_2):
    status = True
    element_1_oxidation = element_1
    # print(element_1_oxidation)
    element_2_oxidation = element_2
    # print(element_2_oxidation)
    for oxi in element_1_oxidation:
        for oxidize in element_2_oxidation:
            if oxi == oxidize:
                print(f"Valancy {oxi} matches substitiutional Alloy Formation is Favorable")
                writer.goto(0, -30)
                writer.pencolor(colors["ice_teal"])
                writer.write(f"Valency Match Found {oxi}", align="center", font=("Arial", 20, "normal"))
                writer.goto(0, -60)
                writer.pencolor(colors["neon_mint"])
                writer.write(f"PASS", align="center", font=("Arial", 20, "bold"))
                status = False
    if status:
        print(f"No Valancy matches in {element_1_name} and {element_2_name}, So substitiutional Alloy Formation is NOT Favorable")
        writer.goto(0, -30)
        writer.pencolor(colors["ice_teal"])
        writer.write(f"No Valency Match Found", align="center", font=("Arial", 20, "normal"))
        writer.goto(0, -60)
        writer.pencolor(colors["alert_crimson"])
        writer.write(f"FAIL", align="center", font=("Arial", 20, "bold"))

def check_lattice_structure(element_1, element_2):
    element_1_cs = element_1
    # print(element_1_cs)
    element_2_cs = element_2
    # print(element_2_cs)
    if element_1_cs == element_2_cs:
        print(f"Substitutional Alloy Formation is Favorable with same crystal structure of {element_1_cs}")
    else:
        print(f"Substitutional Alloy Formation is not Favorable with different crystal structure of {element_1_name} {element_1_cs} and {element_2_name} {element_2_cs}")



screen = turtle.Screen()
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()
screen.colormode(255)
screen.bgcolor(colors["void_black"])
screen.tracer(0)
screen.title("Hume Rothery Rule Predictor")
screen.setup(width=800, height=600)
y_cor = 200
for color in colors.values():
    writer.goto(0, y_cor)
    writer.pencolor(color)
    writer.write("Welcome to Hume Rothery Rule Predictor", align="center", font=("Arial", 28, "bold"))
    y_cor = y_cor - 50
screen.update()
time.sleep(1)
element_1 = screen.textinput("Select Element", "Please enter Atomic Number (Z) for First Element" )
element_1 = int(element_1)
element_2 = screen.textinput("Select Element", "Please enter Atomic Number (Z) for Second Element" )
element_2 = int(element_2)

element_1_name = elements[element_1]["name"]
element_1_symbol = elements[element_1]["symbol"]
element_1_cs = elements[element_1]["lattice_structure"]
element_1_en_pauling = elements[element_1]["en_pauling"]
element_1_metallic_radius_c12 = elements[element_1]["metallic_radius_c12"]
element_1_oxistates = elements[element_1]["oxistates"]

element_2_name = elements[element_2]["name"]
element_2_symbol = elements[element_2]["symbol"]
element_2_cs = elements[element_2]["lattice_structure"]
element_2_en_pauling = elements[element_2]["en_pauling"]
element_2_metallic_radius_c12 = elements[element_2]["metallic_radius_c12"]
element_2_oxistates = elements[element_2]["oxistates"]

writer.clear()
writer.goto(0, 0)
writer.pencolor(colors["ice_teal"])
writer.write(f"You have selected {element_1_name}({element_1_symbol}) and {element_2_name}({element_2_symbol})", align="center", font=("Arial", 24, "bold"))
screen.update()

time.sleep(2)

writer.clear()
writer.goto(0, 260)
writer.pencolor(colors["arc_reactor_blue"])
writer.write(f"{element_1_name}({element_1_symbol}) & {element_2_name}({element_2_symbol})", align="center", font=("Arial", 24, "bold"))

screen.tracer(1)
screen.update()

writer.goto(0, 200)
writer.pencolor(colors["ice_teal"])
writer.write(f"Atomic Difference", align="center", font=("Arial", 20, "bold"))
atomic_difference = abs(element_1_metallic_radius_c12 - element_2_metallic_radius_c12) / max(element_1_metallic_radius_c12, element_2_metallic_radius_c12) * 100
atomic_difference = round(atomic_difference, 2)
if atomic_difference < 15:
    print(
        f"Atomic Size difference is {atomic_difference} which is favaorable for Substitunal Alloy Formation with Atomic Difference of {atomic_difference} which is less than 15%")
    writer.goto(0, 170)
    writer.pencolor(colors["ice_teal"])
    writer.write(f"Atomic Difference = {atomic_difference} %", align="center", font=("Arial", 20, "normal"))
    writer.goto(0, 140)
    writer.pencolor(colors["neon_mint"])
    writer.write(f"PASS", align="center", font=("Arial", 20, "bold"))
else:
    print(
        f"Atomic Size difference is {atomic_difference} which is not favaorable for Substitunal Alloy Formation with Atomic Difference of {atomic_difference}which is greater than 15%")
    writer.goto(0, 170)
    writer.pencolor(colors["ice_teal"])
    writer.write(f"Atomic Difference = {atomic_difference} %", align="center", font=("Arial", 20, "normal"))
    writer.goto(0, 140)
    writer.pencolor(colors["alert_crimson"])
    writer.write(f"FAIL", align="center", font=("Arial", 20, "bold"))


writer.goto(0, 100)
writer.pencolor(colors["system_amber"])
writer.write(f"Electronegativity", align="center", font=("Arial", 20, "bold"))
en_diff = round(abs(element_1_en_pauling - element_2_en_pauling), 2)
if en_diff < 0.4:
    print(f"Electronegativity is Favorable for Substitutional Alloy Formation with {en_diff} which is Less than 0.4")
    writer.goto(0, 70)
    writer.write(f"Electronegativity = {en_diff}", align="center", font=("Arial", 20, "normal"))
    writer.goto(0, 40)
    writer.pencolor(colors["neon_mint"])
    writer.write(f"PASS", align="center", font=("Arial", 20, "bold"))
else:
    print(f"Electronegativity is not Favorable for Substitutional Alloy Formation with {en_diff} which is Greater than 0.4")
    writer.goto(0, 70)
    writer.write(f"Electronegativity = {en_diff}", align="center", font=("Arial", 20, "normal"))
    writer.goto(0, 40)
    writer.pencolor(colors["alert_crimson"])
    writer.write(f"FAIL", align="center", font=("Arial", 20, "bold"))

writer.goto(0, 0)
writer.pencolor(colors["ice_teal"])
writer.write(f"Valency", align="center", font=("Arial", 20, "bold"))
check_valency(element_1_oxistates, element_2_oxistates)

writer.goto(0, -100)
writer.pencolor(colors["system_amber"])
writer.write(f"Lattice Structure", align="center", font=("Arial", 20, "bold"))
if element_1_cs == element_2_cs:
    print(f"Substitutional Alloy Formation is Favorable with same crystal structure of {element_1_cs}")
    writer.goto(0, -130)
    writer.write(f"{element_1_cs} Match Found", align="center", font=("Arial", 20, "normal"))
    writer.goto(0, -160)
    writer.pencolor(colors["neon_mint"])
    writer.write(f"PASS", align="center", font=("Arial", 20, "bold"))
else:
    print(f"Substitutional Alloy Formation is not Favorable with different crystal structure of {element_1_name} {element_1_cs} and {element_2_name} {element_2_cs}")
    writer.goto(0, -130)
    writer.write(f"No Match Found", align="center", font=("Arial", 20, "normal"))
    writer.goto(0, -160)
    writer.pencolor(colors["alert_crimson"])
    writer.write(f"FAIL", align="center", font=("Arial", 20, "bold"))
screen.exitonclick()
