# Previsor de Faixa Salarial 🇧🇷

Este projeto treina um modelo de Machine Learning para prever faixas salariais usando dados do Brasil sobre perfil profissional. Ele também disponibiliza uma interface web simples via Streamlit para fazer previsões interativas e utiliza o **MLflow** para rastrear experimentos, métricas e parâmetros do modelo.

---

## 📚 Fonte de Dados

O projeto utiliza o dataset **State of Data Brazil 2024-2025**, disponível no Kaggle:  
[DataHackers: State of Data Brazil 2024-2025](https://www.kaggle.com/datasets/datahackers/state-of-data-brazil-20242025/data)

Baixe o arquivo no Kaggle e salve como `data/dataset.csv`.

---

## 🔍 Estrutura do Projeto

app-salario/
│
├── app.py # Aplicação web (Streamlit) para previsão interativa
├── train.py # Script para treino do modelo, preparação de dados e experimentos MLflow
├── requirements.txt # Dependências do Python
├── README.md # Este arquivo
├── .gitignore # Arquivos/pastas ignoradas no Git
├── data/
│ ├── dataset.csv # Dataset original baixado do Kaggle
│ └── template.csv # Template de dados usado pela aplicação (gerado pelo train.py)


---

## ⚙️ Instalação

1. Clone o repositório:

    ```bash
    git clone https://github.com/seu-usuario/seu-repositorio.git
    cd seu-repositorio
    ```

2. Crie um ambiente virtual (recomendado):

    ```bash
    python3 -m venv venv
    source venv/bin/activate     # Linux / macOS
    venv\Scripts\activate        # Windows
    ```

3. Instale as dependências:

    ```bash
    pip install -r requirements.txt
    ```

4. Baixe o dataset no Kaggle e coloque em `data/dataset.csv`.

---

## 🚀 Como Executar

### 1. Treinar o modelo

```bash
python train.py

O que acontece:

Carrega data/dataset.csv

Seleciona variáveis/features e renomeia colunas

Preenche valores faltantes, codifica variáveis, separa treino/teste

Treina um modelo de Random Forest

Usa MLflow para registrar experimento, métricas e parâmetros

Gera data/template.csv, usado na aplicação Streamlit

2. Rodar a aplicação web
streamlit run app.py

🧠 Como Usar o MLflow

O projeto já está configurado para registrar experimentos no MLflow.
Basta iniciar um servidor MLflow local para visualizar os resultados.

1. Iniciar o servidor do MLflow

No terminal, dentro do seu projeto:

mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns --host 127.0.0.1 --port 5000


Explicando:

--backend-store-uri sqlite:///mlflow.db cria/usa um banco SQLite local.

--default-artifact-root ./mlruns salva artefatos do experimento localmente.

--host e --port definem onde o servidor vai escutar.

O MLflow ficará disponível em: http://127.0.0.1:5000

2. Executar o script de treino
python train.py


Enquanto o servidor MLflow roda, seu treino aparecerá como um run no painel web.

3. Abrir a interface web do MLflow

Acesse no navegador:
http://127.0.0.1:5000

Você verá:

Experiments (experimentos)

Runs (execuções)

Métricas (acurácia treino/teste)

Parâmetros do modelo

Artefatos salvos (se houver)

4. Carregar modelo registrado no MLflow

No app.py já usamos:

model = mlflow.sklearn.load_model("models:///salario-model/1")


Ajuste o caminho se o nome/versionamento do modelo no MLflow for diferente.
Se preferir, você pode usar mlflow.register_model ou mlflow.pyfunc.load_model dependendo de como registrar.
