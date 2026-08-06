# 🩺 Analisador Clínico

Analisador clínico desenvolvido em **Python** para processamento, validação, análise e visualização de dados de pacientes. O sistema realiza o tratamento de dados estruturados, calcula estatísticas relevantes e gera gráficos que auxiliam na interpretação das informações clínicas.

## 📌 Funcionalidades

* Leitura de dados em formato CSV.
* Validação e tratamento dos dados.
* Análise estatística dos pacientes.
* Classificação de risco clínico.
* Geração automática de gráficos.
* Organização dos resultados em uma pasta de saída.

## 📂 Estrutura do Projeto

```text
analisador-clinico/
│── output/                 # Resultados e gráficos gerados
│── analysis.py             # Funções de análise dos dados
│── visualization.py        # Geração das visualizações
│── main.py                 # Arquivo principal
│── pacientes.csv           # Base de dados de exemplo
│── .gitignore
│── README.md
```

## 📊 Visualizações

O projeto gera automaticamente gráficos para facilitar a análise dos dados, como:

* Distribuição dos níveis de risco;
* Histograma da idade dos pacientes;
* Distribuição dos diagnósticos;
* Estatísticas descritivas.

Os gráficos gerados são salvos na pasta `output/`.

## 🚀 Tecnologias Utilizadas

* Python 3
* Pandas
* NumPy
* Matplotlib

## ⚙️ Instalação

Clone o repositório:

```bash
git clone https://github.com/arthurvicttor/analisador-clinico.git
```

Acesse o diretório do projeto:

```bash
cd analisador-clinico
```

Instale as dependências:

```bash
pip install pandas numpy matplotlib
```

## ▶️ Execução

Execute o projeto com:

```bash
python main.py
```

Após a execução, os resultados da análise e os gráficos serão gerados automaticamente na pasta `output/`.

## 📈 Objetivo

Este projeto foi desenvolvido para demonstrar conceitos de:

* Manipulação de dados;
* Análise exploratória de dados (EDA);
* Visualização de dados;
* Programação modular em Python;
* Aplicação de técnicas de análise de dados na área da saúde.

## 👨‍💻 Autor

**Arthur Victor**

GitHub: https://github.com/arthurvicttor
