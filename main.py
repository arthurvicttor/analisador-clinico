import analysis       
import visualization 

CAMINHO_CSV = "pacientes.csv"

def main():
    print("=" * 50)
    print("ANALISADOR DE DADOS CLÍNICOS")
    print("=" * 50)
    print()

    dados = analysis.carregar_dados(CAMINHO_CSV)
    dados = analysis.limpar_dados(dados)
    dados = analysis.classificar_risco(dados)
    analysis.calcular_estatisticas(dados)
    visualization.gerar_todos_graficos(dados)

    print("=" * 50)
    print("ANÁLISE CONCLUÍDA COM SUCESSO!")
    print("=" * 50)

if __name__ == "__main__":
    main()