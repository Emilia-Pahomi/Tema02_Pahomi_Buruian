from src.FunctiiPan import *
from src.FunctiiFig import *


def main():
    # Încărcăm datele inițiale
    date_tips = incarca_date_tips()
    fig, axes = setup_dashboard()

    statistici_generale(date_tips)
    bacsis_mediu(date_tips)
    adauga_procent(date_tips)
    top_generozitate(date_tips)
    numar_mese_categorie(date_tips)

    # 2. Apelăm fiecare funcție pe subplot-ul său (ax)
    scatter(axes[0, 0],date_tips) # Stânga sus
    boxplot(axes[0, 1], date_tips) # Dreapta sus
    histograma(axes[1, 0], date_tips) # Stânga jos
    barplot(axes[1, 1], date_tips) # Dreapta jos

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()

if __name__ == "__main__":
    main()