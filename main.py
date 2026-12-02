tempc = float(input("Temperatura em CELSIUS: "))
tempf = float(input("Temperatura em FAHRENHEIT: "))

tempfc = (tempc * 1.8) + 32
tempcf = (tempf - 32) / 1.8

print(f"\nCelsisu Para Fahrenheit = {tempfc}")
print(f"Fahrenheit Para Celsisu = {tempcf}")