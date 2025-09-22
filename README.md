# Previsor de Faixa Salarial 🇧🇷

Este projeto treina um modelo de Machine Learning para prever faixas salariais usando dados do Brasil sobre perfil profissional. Ele também disponibiliza uma interface web via Streamlit e utiliza MLflow para rastrear experimentos.

---

### 1. Fonte de Dados

- Dataset: **State of Data Brazil 2024-2025**
- Disponível no Kaggle: [https://www.kaggle.com/datasets/datahackers/state-of-data-brazil-20242025/data](https://www.kaggle.com/datasets/datahackers/state-of-data-brazil-20242025/data)
- Salve o arquivo como `data/dataset.csv`

---

### 2. Instalação

- Clone o repositório: `git clone https://github.com/seu-usuario/seu-repositorio.git`
- Entre na pasta: `cd seu-repositorio`
- Crie um ambiente virtual (opcional, mas recomendado)
- Instale as dependências: `pip install -r requirements.txt`

---

### 3. Treinar o modelo

- Executa `python train.py`

### O que acontece

- Carrega `data/dataset.csv`
- Seleciona variáveis/features e renomeia colunas
- Preenche valores faltantes, codifica variáveis, separa treino/teste
- Treina um modelo de Random Forest
- Usa **MLflow** para registrar experimento, métricas e parâmetros
- Gera `data/template.csv`, usado na aplicação Streamlit

---

### 4. Rodar a aplicação web

- Executa `streamlit run app.py`

---

### 5. Como Usar o MLflow

#### 5.1 Iniciar o servidor do MLflow

- Executa `mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns --host 127.0.0.1 --port 5000`
- `--backend-store-uri sqlite:///mlflow.db` cria/usa um banco SQLite local
- `--default-artifact-root ./mlruns` salva artefatos do experimento localmente
- `--host` e `--port` definem onde o servidor vai escutar
- O MLflow ficará disponível em [http://127.0.0.1:5000](http://127.0.0.1:5000)

#### 5.2 Executar o script de treino

- Executa `python train.py`
- Enquanto o servidor MLflow roda, seu treino aparecerá como um **run** no painel web

#### 5.3 Abrir a interface web do MLflow

- Acesse [http://127.0.0.1:5000](http://127.0.0.1:5000)
- Você verá:
  - **Experiments** (experimentos)
  - **Runs** (execuções)
  - Métricas (acurácia treino/teste)
  - Parâmetros do modelo
  - Artefatos salvos (se houver)

#### 5.4 Carregar modelo registrado no MLflow

- No `app.py` já usamos `model = mlflow.sklearn.load_model("models:///salario-model/1")`
- Ajuste o caminho se o nome/versionamento do modelo no MLflow for diferente
- Também é possível usar `mlflow.register_model` ou `mlflow.pyfunc.load_model` dependendo de como registrar

---

### 6. Exemplo do Dataset

- Template usado na aplicação (`data/template.csv`):

| idade | genero        | pcd       | ufOndeMora | cargoAtual       | nivel     | tempoDeExperienciaEmDados | tempoDeExperienciaEmTi |
|-------|---------------|-----------|------------|-----------------|-----------|---------------------------|------------------------|
| 25    | Feminino      | Não       | SP         | Analista        | Pleno     | 1-2 anos                  | 2-3 anos               |
| 30    | Masculino     | Sim       | RJ         | Cientista       | Sênior    | mais de 5 anos            | mais de 5 anos         |
| ...   | ...           | ...       | ...        | ...             | ...       | ...                       | ...                    |

---

### 7. Boas práticas

- Proteja dados sensíveis se subir no GitHub
- Mantenha `requirements.txt` atualizado
- Versione os modelos em `models/` se necessário
- Ajuste o MLflow `tracking_uri` para servidor remoto se quiser

---

### 8. Possíveis Melhorias

- Ajuste fino de hiperparâmetros
- Métricas além de acurácia (F1, recall, etc.)
- Deploy da aplicação em nuvem (Heroku, AWS, GCP)
- Logs e monitoramento contínuo
