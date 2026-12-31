try:
    Zahl1=int(input("1. Zahl: "))
    Zahl2=int(input("2.Zahl:"))
except ValueError:
    raise SystemExit("Bitte zwei ganze Zahlen eingeben.")
Rechenzeichen=input("Addieren? (+), Subtrahieren? (-), Mulitiplizieren? (*), Dividieren (/): ")


if Rechenzeichen=="+":
    Ergebnis=Zahl1+Zahl2
elif Rechenzeichen=="-":
    Ergebnis=Zahl1-Zahl2
elif Rechenzeichen=="*":
    Ergebnis=Zahl1*Zahl2
elif Rechenzeichen=="/":
    if Zahl2 == 0:
        raise SystemExit("Division durch null ist nicht möglich.")
    Ergebnis=Zahl1/Zahl2
else:
    raise SystemExit("Ungültiges Rechenzeichen.")

print("Das Ergebnis ist:", Ergebnis)

