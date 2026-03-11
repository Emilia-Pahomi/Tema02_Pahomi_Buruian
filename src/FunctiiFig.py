import matplotlib.pyplot as plt
import seaborn as sns

def setup_dashboard():
    #Configurează figura și grila de 2x2
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('Dashboard Analiză Dataset Tips', fontsize=20, fontweight='bold')
    return fig, axes

def scatter(ax, date):
    #1. Scatter Plot: total_bill vs tip colorat manual după sex.
    culori = {'Male': '#1f77b4', 'Female': '#FFC0CB'}
    for sex, color in culori.items():
        subset = date[date['sex'] == sex]
        ax.scatter(subset['total_bill'], subset['tip'], 
                   label=sex, color=color, alpha=0.6, edgecolors='w', s=50)
    
    ax.set_title('Total Bill vs Tip (Colorat după Sex)')
    ax.set_xlabel('Total Bill ($)')
    ax.set_ylabel('Tip ($)')
    ax.legend(title="Sex")

def boxplot(ax, date):
    #2. Boxplot: distribuția total_bill per day (Thur -> Sun)
    ordinea = ['Thur', 'Fri', 'Sat', 'Sun']
    sns.boxplot(ax=ax, data=date, x='day', y='total_bill', order=ordinea, palette='Set2')
    ax.set_title('Distribuția Notei de Plată per Zi')
    ax.set_xlabel('Ziua Săptămânii')
    ax.set_ylabel('Total Bill ($)')

def histograma(ax, date):
    #3. Histograme: distribuția tip cu hue='time' și KDE
    sns.histplot(ax=ax, data=date, x='tip', hue='time', kde=True, 
                 multiple="stack", palette='viridis', edgecolor='white')
    ax.set_title('Distribuția Bacșișului (Lunch vs Dinner)')
    ax.set_xlabel('Valoare Bacșiș ($)')



def barplot(ax, date):
    #4. Barplot: bacșiș mediu per zi cu interval de încredere
    ordinea = ['Thur', 'Fri', 'Sat', 'Sun']
    sns.barplot(ax=ax, data=date, x='day', y='tip', order=ordinea, 
                errorbar='ci', palette='muted', capsize=.1)
    ax.set_title('Bacșiș Mediu per Zi (cu Error Bars)')
    ax.set_xlabel('Ziua Săptămânii')
    ax.set_ylabel('Medie Bacșiș ($)')