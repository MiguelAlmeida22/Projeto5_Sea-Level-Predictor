import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Carrega os dados do arquivo CSV com anos e nivel do mar, definindo x como anos e y como nivel do mar
    df = pd.read_csv("epa-sea-level.csv")
    x = df["Year"]
    y = df["CSIRO Adjusted Sea Level"]

    # Cria um grafico de dispersao mostrando os pontos reais
    plt.scatter(x, y)

    # Gera uma linha de regressao com os dados disponiveis que mostra a tendencia do aumento do nivel do mar desde o inicio dos dados, 
    # e estende até 2050 para prever o aumento futuro
    res_all = linregress(x, y)
    years_all = list(range(int(x.min()), 2051))
    y_all = [res_all.slope * yr + res_all.intercept for yr in years_all]
    plt.plot(years_all, y_all)

    # Gera outra linha de regressao só com dados a partir do ano 2000
    df_2000 = df[df["Year"] >= 2000]
    res_2000 = linregress(df_2000["Year"], df_2000["CSIRO Adjusted Sea Level"])
    years_2000 = list(range(2000, 2051))
    y_2000 = [res_2000.slope * yr + res_2000.intercept for yr in years_2000]
    plt.plot(years_2000, y_2000)

    # Define os nomes dos eixos, titulo e dos valores exibidos no eixo X
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.xticks([1850.0, 1875.0, 1900.0, 1925.0, 1950.0, 1975.0, 2000.0, 2025.0, 2050.0, 2075.0])

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()