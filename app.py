import streamlit as st
import mlflow
import pandas as pd

mlflow.set_tracking_uri("http://127.0.0.1:5000")
model = mlflow.sklearn.load_model("models:///salario-model/1")

data_template = pd.read_csv('data/template.csv')

st.dataframe(data_template.head(10))

st.markdown("# Data Salary")
col1, col2, col3 = st.columns(3)

with col1:

    idade = st.number_input('Idade', min_value=data_template["idade"].min(), max_value=data_template["idade"].max())
    genero = st.selectbox('Gênero', options=data_template["genero"].unique())
    pcd = st.selectbox('PCD', options=data_template["pcd"].unique())

    ufs = data_template["ufOndeMora"].sort_values().unique().tolist()
    ufOndeMora = st.selectbox('UF onde mora', options=ufs)

with col2:
    cargos = data_template["cargoAtual"].sort_values().unique().tolist()
    cargoAtual = st.selectbox('Cargo atual', options=cargos)

    niveis = data_template["nivel"].sort_values().unique().tolist()
    nivel = st.selectbox('Nível', options=niveis)

with col3:
    temp_dados = data_template["tempoDeExperienciaEmDados"].sort_values().unique().tolist()
    tempoDeExperienciaEmDados = st.selectbox('Tempo de experiência em dados', options=temp_dados)

    temp_ti = data_template["tempoDeExperienciaEmTi"].sort_values().unique().tolist()
    tempoDeExperienciaEmTi = st.selectbox('Tempo de experiência em TI', options=temp_ti)


ok = st.button('Predict Salary')
if ok:
    data = pd.DataFrame([{
        "idade": idade,
        "genero": genero,
        "pcd": pcd,
        "ufOndeMora": ufOndeMora,
        "cargoAtual": cargoAtual,
        "nivel": nivel,
        "tempoDeExperienciaEmDados": tempoDeExperienciaEmDados,
        "tempoDeExperienciaEmTi": tempoDeExperienciaEmTi
    }])


    salario = model.predict(data[model.feature_names_in_])[0]
    salario = salario.split("- ")[-1]
    st.markdown(f"## Salary: `{salario}`")