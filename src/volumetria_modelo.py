import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error


ANOS_ATIPICOS = (2020, 2021, 2022)
FEATURES = ["ano", "mes_sin", "mes_cos", "lag_12", "lag_24"]


def preparar_dados_modelo(mensal):
    """Cria sazonalidade e lags a partir da série mensal agregada."""
    mensal = mensal.copy().sort_values(["ano", "mes_num"]).reset_index(drop=True)

    quantidade_meses_esperada = (
        mensal["ano"].max() - mensal["ano"].min() + 1
    ) * 12
    if len(mensal) != quantidade_meses_esperada:
        raise ValueError(
            "A série precisa conter todos os meses, sem lacunas, para criar os lags."
        )

    mensal["mes_sin"] = np.sin(2 * np.pi * mensal["mes_num"] / 12)
    mensal["mes_cos"] = np.cos(2 * np.pi * mensal["mes_num"] / 12)
    mensal["lag_12"] = mensal["chegadas"].shift(12)
    mensal["lag_24"] = mensal["chegadas"].shift(24)
    return mensal.dropna(subset=FEATURES + ["chegadas"])


def treinar_modelo(dados_treino):
    """Treina a regressão linear com os dados preparados recebidos."""
    if dados_treino.empty:
        raise ValueError("Não há dados para treinar o modelo.")

    modelo = LinearRegression()
    modelo.fit(dados_treino[FEATURES], dados_treino["chegadas"])
    return modelo


def validar_modelo(mensal, ano_teste=2025, anos_atipicos=()):
    """Treina antes do ano de teste e devolve previsão, dados reais e MAE."""
    dados = preparar_dados_modelo(mensal)
    treino = dados[
        (dados["ano"] < ano_teste)
        & (~dados["ano"].isin(anos_atipicos))
    ]
    teste = dados[dados["ano"] == ano_teste].sort_values("mes_num").copy()

    if treino.empty or len(teste) != 12:
        raise ValueError(
            f"A validação requer dados de treino e os 12 meses de {ano_teste}."
        )

    modelo = treinar_modelo(treino)
    previsao = np.maximum(modelo.predict(teste[FEATURES]), 0)
    teste["previsao"] = previsao
    mae = mean_absolute_error(teste["chegadas"], previsao)
    return {"teste": teste, "previsao": previsao, "mae": mae}


def prever_ano(mensal, ano_alvo=2026, anos_atipicos=ANOS_ATIPICOS):
    """Treina com o histórico disponível e prevê os 12 meses do ano-alvo."""
    dados = preparar_dados_modelo(mensal)
    treino = dados[
        (dados["ano"] < ano_alvo)
        & (~dados["ano"].isin(anos_atipicos))
    ]
    modelo = treinar_modelo(treino)

    historico_ano_anterior = mensal[
        mensal["ano"] == ano_alvo - 1
    ].sort_values("mes_num")
    historico_dois_anos_antes = mensal[
        mensal["ano"] == ano_alvo - 2
    ].sort_values("mes_num")
    if len(historico_ano_anterior) != 12 or len(historico_dois_anos_antes) != 12:
        raise ValueError(
            f"A previsão de {ano_alvo} requer 12 meses dos dois anos anteriores."
        )

    futuro = pd.DataFrame({"ano": ano_alvo, "mes_num": range(1, 13)})
    futuro["mes_sin"] = np.sin(2 * np.pi * futuro["mes_num"] / 12)
    futuro["mes_cos"] = np.cos(2 * np.pi * futuro["mes_num"] / 12)
    futuro["lag_12"] = historico_ano_anterior["chegadas"].to_numpy()
    futuro["lag_24"] = historico_dois_anos_antes["chegadas"].to_numpy()
    futuro["previsao"] = np.maximum(
        modelo.predict(futuro[FEATURES]), 0
    ).round().astype(int)
    return futuro
