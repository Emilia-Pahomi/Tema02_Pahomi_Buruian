from src.FunctiiNum import *


def main():
   # Apelăm funcția și salvăm rezultatele în variabile locale
    A, B = genereaza_matrice_aleatoare()
    
    print("Matricea A (4x3)")
    print(A)
    
    print("\nMatricea B (3x5)")
    print(B)

    C = inmultire(A,B)
    print("\nMatricea C (inmultirea A@B)")
    print(C)

    calcul = calculeaza_S_MC_MG(C)
    print(f"\nSuma tuturor elementelor din C: {calcul['suma']}")
    print(f"Media pe fiecare coloană: {calcul['media_pe_coloane']}")
    print(f"Valoarea maximă globală în C: {calcul['maxim_global']}")
    
    

if __name__ == "__main__":
    main()