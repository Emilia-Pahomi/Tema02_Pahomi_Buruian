import pandas as pd
import seaborn as sns

def incarca_date_tips():
    #Încarcă dataset-ul tips ca o copie
    return sns.load_dataset('tips').copy()

def statistici_generale(date):
    #Afișează dimensiunea, tipurile de date și statisticile descriptiv
    print("1. Statistici Generale")
    print(f"\nDimensiune: {date.shape}")
    print("\nTipuri de date:\n", date.dtypes)
    print("\nStatistici descriptive:\n", date.describe())

def bacsis_mediu(date):
    #Calculează bacșișul mediu per zi și per sex
    print("\n2. Bacșiș mediu per zi și sex")
    # numeric_only=True asigură că operăm doar pe coloane cu numere
    rezultat = date.groupby(['day', 'sex'], observed=True)['tip'].mean()
    print(rezultat)
    return rezultat

def adauga_procent(date):
    #Creează o coloană nouă procent_bacsis
    date['procent_bacsis'] = (date['tip'] / date['total_bill']) * 100
    print("\n3. Coloana 'procent_bacsis' a fost calculată")
    print(date)
    return date

def top_generozitate(date):
    #Identifică cele mai generoase 5 mese.
    print("\n4. Cele mai generoase 5 mese")
    top_5 = date.nlargest(5, 'procent_bacsis')
    print(top_5[['total_bill', 'tip', 'procent_bacsis']])
    return top_5

def numar_mese_categorie(date):
    #Află numărul de mese per zi și per smoker
    print("\n5. Număr mese per zi și fumători")
    rezultat = date.groupby(['day', 'smoker'], observed=True).size()
    print(rezultat)
    return rezultat