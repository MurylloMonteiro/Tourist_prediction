import pandas as pd
from volumetria_graficos import mostrar_graficos_volumetria
from volumetria_modelo import prever_ano, validar_modelo

# Lê apenas os campos necessários e agrega o fluxo do país por mês.
df = pd.read_csv("Datasets/chegadas_limpo.csv.gz", sep=";")
df = df.dropna(subset=["ano", "mes_num", "chegadas"])

mensal = (
    df.groupby(["ano", "mes_num"], as_index=False)["chegadas"]
    .sum()
    .sort_values(["ano", "mes_num"])
    .reset_index(drop=True)
)

# Valida o modelo em 2025 e gera a previsão para 2026. O módulo de modelo
# recebe a série mensal e devolve os resultados prontos para exibir.
resultado_validacao = validar_modelo(mensal, ano_teste=2025, anos_atipicos=())
teste = resultado_validacao["teste"]

futuro_2026 = prever_ano(mensal, ano_alvo=2026)


# Prepara os dados usados pelos gráficos. A criação dos gráficos fica em
# volumetria_graficos.py.
anual = df.groupby("ano")["chegadas"].sum() / 1e6
top_paises = df[df["ano"] == 2025].groupby("pais")["chegadas"].sum().nlargest(10) / 1e6

mostrar_graficos_volumetria(
    anual=anual,
    teste_2025=teste,
    mae=resultado_validacao["mae"],
    previsao_2026=futuro_2026,
    top_paises=top_paises,
)
