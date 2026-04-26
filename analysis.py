import pandas as pd

def carregar_dados(caminho):
    """
    Carrega os dados do arquivo CSV e retorna um DataFrame do pandas.
    """

    dados = pd.read_csv(caminho)

    print(f"Dados carregados com sucesso! {len(dados)} registros encontrados.")

    return dados

def limpar_dados(dados):
    """
    Realiza a limpeza dos dados, padronizando colunas e removendo outliers e linhas com dados essenciais ausentes.
    """

    print("Iniciando limpeza dos dados...")
    total_antes = len(dados)

    def padronizar_sim_nao(valor):

        if pd.isna(valor):
            return None
        valor_str = str(valor).strip().lower()
        if valor_str in ['sim', 's', 'yes', 'y']:
            return True
        elif valor_str in ['não', 'nao', 'n', 'no']:
            return False
        else:
            return None
        
    dados["fumante"] = dados["fumante"].apply(padronizar_sim_nao)
    dados["diabetes"] = dados["diabetes"].apply(padronizar_sim_nao)

    print("Colunas 'fumante' e 'diabetes' padronizadas.")


    # Converter colunas numéricas, tratando erros como NaN
    colunas_numericas = [
        "pressao_sistolica", "pressao_diastolica",
        "colesterol", "glicemia", "idade", "peso_kg", "altura_cm"
    ]

    for coluna in colunas_numericas:
        dados[coluna] = pd.to_numeric(dados[coluna], errors="coerce")

    print("Colunas numéricas convertidas.")

    # Remover outliers de colesterol (> 350)
    outliers_col = dados["colesterol"] > 350
    quantidade_outliers = outliers_col.sum()
    dados.loc[outliers_col, "colesterol"] = None

    print(f"{quantidade_outliers} outlier(s) de colesterol removidos (> 350).")

    # Remover linhas com dados essenciais ausentes
    colunas_essenciais = ["pressao_sistolica", "colesterol", "idade"]
    dados = dados.dropna(subset=colunas_essenciais)

    total_depois = len(dados)
    removidos = total_antes - total_depois
    print(f"{removidos} linha(s) removida(s) por dados essenciais ausentes.")
    print(f"Total após limpeza: {total_depois} pacientes.\n")

    dados = dados.reset_index(drop=True)

    return dados

def calcular_estatisticas(dados):
    """
    Calcula e exibe estatísticas descritivas dos dados limpos.
    Retorna um dicionário com os principais números.
    """

    print("Calculando estatísticas...\n")

    # Médias das principais métricas clínicas
    media_idade      = dados["idade"].mean()
    media_pressao_s  = dados["pressao_sistolica"].mean()
    media_pressao_d  = dados["pressao_diastolica"].mean()
    media_colesterol = dados["colesterol"].mean()
    media_glicemia   = dados["glicemia"].mean()

    # value_counts() conta quantos de cada categoria existem
    dist_sexo  = dados["sexo"].value_counts()
    dist_risco = dados["risco_classificado"].value_counts()

    # Exibindo no terminal de forma organizada
    print(f"  Idade média:              {media_idade:.1f} anos")
    print(f"  Pressão sistólica média:  {media_pressao_s:.1f} mmHg")
    print(f"  Pressão diastólica média: {media_pressao_d:.1f} mmHg")
    print(f"  Colesterol médio:         {media_colesterol:.1f} mg/dL")
    print(f"  Glicemia média:           {media_glicemia:.1f} mg/dL")
    print(f"\n  Distribuição por sexo:\n{dist_sexo.to_string()}")
    print(f"\n  Distribuição por risco:\n{dist_risco.to_string()}\n")

    # Retorna tudo em um dicionário para usar em outros módulos se precisar
    estatisticas = {
        "media_idade":      media_idade,
        "media_pressao_s":  media_pressao_s,
        "media_pressao_d":  media_pressao_d,
        "media_colesterol": media_colesterol,
        "media_glicemia":   media_glicemia,
        "dist_sexo":        dist_sexo,
        "dist_risco":       dist_risco,
    }

    return estatisticas

def classificar_risco(dados):
    """
    Cria uma nova coluna 'risco_classificado' com base em:
      - Pressão sistólica
      - Colesterol

    Regras:
      Alto     → pressão >= 160  OU  colesterol >= 240
      Moderado → pressão >= 130  OU  colesterol >= 200
      Baixo    → todos os outros casos
    """

    print("Classificando risco cardíaco...")

    def calcular_risco_linha(linha):
        """Função aplicada linha a linha no DataFrame."""

        pressao    = linha["pressao_sistolica"]
        colesterol = linha["colesterol"]

        # Se qualquer valor for nulo, não conseguimos classificar
        if pd.isna(pressao) or pd.isna(colesterol):
            return "Indefinido"

        if pressao >= 160 or colesterol >= 240:
            return "Alto"
        elif pressao >= 130 or colesterol >= 200:
            return "Moderado"
        else:
            return "Baixo"

    # apply() percorre cada linha e aplica a função acima
    dados["risco_classificado"] = dados.apply(calcular_risco_linha, axis=1)

    # Resumo rápido no terminal
    contagem = dados["risco_classificado"].value_counts()
    print(f"Classificação concluída:")
    for nivel, qtd in contagem.items():
        print(f"     {nivel}: {qtd} pacientes")
    print()

    return dados