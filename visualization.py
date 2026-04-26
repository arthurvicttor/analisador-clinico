import matplotlib.pyplot as plt
import os  

PASTA_OUTPUT = "output"

def criar_pasta_output():
    """Cria a pasta 'output' se ela ainda não existir."""

    if not os.path.exists(PASTA_OUTPUT):
        os.makedirs(PASTA_OUTPUT)
        print(f"Pasta '{PASTA_OUTPUT}' criada.")

def grafico_distribuicao_risco(dados):
    """
    Gráfico de barras mostrando quantos pacientes
    estão em cada nível de risco (Baixo, Moderado, Alto).
    """

    print("Gerando gráfico de distribuição de risco...")

    # Conta quantos pacientes há em cada categoria de risco
    contagem = dados["risco_classificado"].value_counts()

    # Define uma cor para cada nível de risco
    cores = {
        "Baixo":     "#2ecc71",  # verde
        "Moderado":  "#f39c12",  # laranja
        "Alto":      "#e74c3c",  # vermelho
        "Indefinido":"#95a5a6",  # cinza
    }

    # Pega as cores na ordem em que os dados aparecem
    lista_cores = [cores.get(nivel, "#aaaaaa") for nivel in contagem.index]

    # Cria a figura (tamanho em polegadas)
    plt.figure(figsize=(8, 5))

    # Desenha o gráfico de barras
    plt.bar(contagem.index, contagem.values, color=lista_cores, edgecolor="white", width=0.5)

    # Adiciona o número em cima de cada barra
    for i, valor in enumerate(contagem.values):
        plt.text(i, valor + 1, str(valor), ha="center", fontsize=11, fontweight="bold")

    # Títulos e labels
    plt.title("Distribuição de Risco Cardíaco", fontsize=14, fontweight="bold", pad=15)
    plt.xlabel("Nível de Risco", fontsize=12)
    plt.ylabel("Número de Pacientes", fontsize=12)

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    plt.tight_layout() 

    # Salva o arquivo PNG
    caminho = os.path.join(PASTA_OUTPUT, "distribuicao_risco.png")
    plt.savefig(caminho, dpi=150)
    plt.close()

    print(f"Salvo em: {caminho}")

def grafico_histograma_idade(dados):
    """
    Histograma mostrando como as idades dos pacientes
    estão distribuídas (quantos em cada faixa etária).
    """

    print("Gerando histograma de idade...")

    plt.figure(figsize=(8, 5))

    plt.hist(dados["idade"], bins=10, color="#3498db", edgecolor="white")

    media = dados["idade"].mean()
    plt.axvline(media, color="#e74c3c", linestyle="--", linewidth=1.5,
                label=f"Média: {media:.1f} anos")

    plt.title("Distribuição de Idade dos Pacientes", fontsize=14, fontweight="bold", pad=15)
    plt.xlabel("Idade (anos)", fontsize=12)
    plt.ylabel("Quantidade de Pacientes", fontsize=12)
    plt.legend(fontsize=11)

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    plt.tight_layout()

    caminho = os.path.join(PASTA_OUTPUT, "histograma_idade.png")
    plt.savefig(caminho, dpi=150)
    plt.close()

    print(f"Salvo em: {caminho}")

def grafico_scatter_pressao_colesterol(dados):
    """
    Gráfico de dispersão (scatter) relacionando
    pressão sistólica com colesterol.
    Cada ponto é colorido pelo nível de risco do paciente.
    """

    print("Gerando scatter de pressão vs colesterol...")

    plt.figure(figsize=(9, 6))

    # Cores por nível de risco
    cores = {
        "Baixo":      "#2ecc71",
        "Moderado":   "#f39c12",
        "Alto":       "#e74c3c",
        "Indefinido": "#95a5a6",
    }

    # Plota cada grupo de risco separadamente para gerar a legenda corretamente
    for nivel, cor in cores.items():
        grupo = dados[dados["risco_classificado"] == nivel]  
        if len(grupo) == 0:
            continue 
        plt.scatter(
            grupo["pressao_sistolica"],  # eixo X
            grupo["colesterol"],          # eixo Y
            color=cor,
            label=nivel,
            alpha=0.7,        
            s=60,             
            edgecolors="white",
            linewidths=0.5
        )

    # Linhas de referência clínica
    plt.axvline(130, color="gray", linestyle="--", linewidth=1, alpha=0.6, label="Pressão 130")
    plt.axvline(160, color="gray", linestyle=":",  linewidth=1, alpha=0.6, label="Pressão 160")

    # Colesterol >= 200 
    plt.axhline(200, color="gray", linestyle="--", linewidth=1, alpha=0.6, label="Colesterol 200")
    plt.axhline(240, color="gray", linestyle=":",  linewidth=1, alpha=0.6, label="Colesterol 240")

    plt.title("Pressão Sistólica vs Colesterol por Nível de Risco",
              fontsize=13, fontweight="bold", pad=15)
    plt.xlabel("Pressão Sistólica (mmHg)", fontsize=12)
    plt.ylabel("Colesterol (mg/dL)", fontsize=12)
    plt.legend(fontsize=10, loc="upper left")

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    plt.tight_layout()

    caminho = os.path.join(PASTA_OUTPUT, "scatter_pressao_colesterol.png")
    plt.savefig(caminho, dpi=150)
    plt.close()

    print(f"Salvo em: {caminho}")

def gerar_todos_graficos(df):
    """Cria a pasta output e gera os 3 gráficos."""

    print("Gerando gráficos...\n")
    criar_pasta_output()
    grafico_distribuicao_risco(df)
    grafico_histograma_idade(df)
    grafico_scatter_pressao_colesterol(df)
    print("\nTodos os gráficos foram salvos na pasta 'output/'.\n")