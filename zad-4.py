
# Zadanie 1: Sprawdzenie pełnoletności

rok_urodzenia = int(input("Podaj rok urodzenia: "))

obecny_rok = 2025

wiek = obecny_rok - rok_urodzenia

print(f"Masz {wiek} lat.")

if wiek >= 18:
    print("Jesteś pełnoletni.")
else:
    print("Jesteś niepełnoletni.")

# Zadanie 2: Planer podróży

kilometry = float(input("\nIle kilometrów zamierzasz przejechać? "))
spalanie = float(input("Podaj średnie spalanie auta (l/100 km): "))
cena_paliwa = float(input("Podaj cenę paliwa za litr (zł): "))
pasażerowie = int(input("Podaj liczbę pasażerów (włącznie z tobą): "))

zuzycie_paliwa = (kilometry / 100) * spalanie
koszt_podrozy = zuzycie_paliwa * cena_paliwa
koszt_na_osobe = koszt_podrozy / pasażerowie

print("\n--- Podsumowanie podróży ---")
print(f"Zużycie paliwa: {zuzycie_paliwa:.2f} litrów")
print(f"Całkowity koszt podróży: {koszt_podrozy:.2f} zł")
print(f"Koszt na osobę: {koszt_na_osobe:.2f} zł")

if kilometry > 500:
    print("Długa trasa – zaplanuj przerwy na odpoczynek!")

print("\nDziękujemy za skorzystanie z planera podróży!")
