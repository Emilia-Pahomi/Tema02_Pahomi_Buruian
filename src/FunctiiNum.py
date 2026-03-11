import numpy as np

def genereaza_matrice_aleatoare(seed=42):

    #Generează două matrice A (4x3) și B (3x5) cu valori între 1 și 10.
    # Setăm seed-ul în interiorul funcției sau înainte de apelare
    np.random.seed(seed)
    
    # Generăm matricele (high=11 pentru a include valoarea 10)
    A = np.random.randint(1, 11, size=(4, 3))
    B = np.random.randint(1, 11, size=(3, 5))
    
    return A, B

def inmultire(A, B):

    #Realizează înmulțirea celor două matrice folosind operatorul @
    return A@B

def calculeaza_S_MC_MG(C):

    #Calculează suma totală, media pe coloane și maximul global.
    #Returnează un dicționar cu aceste valori.

    suma = np.sum(C)
    media_coloane = np.mean(C, axis = 0) #axis=0 reprezintă coloanele
    maxim = np.max(C)

    return{
        "suma": suma,
        "media_pe_coloane": media_coloane,
        "maxim_global": maxim
    }
