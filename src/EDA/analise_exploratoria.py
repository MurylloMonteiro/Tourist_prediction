from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("Datasets/chegadas_limpo.csv.gz", sep=";").dropna()

# Soma o fluxo de chegadas por estado considerando todos os anos.
top_5_estados = df.groupby("uf")["chegadas"].sum().sort_values(ascending=False).head(5)

print("5 estados com maior fluxo de turistas (todos os anos):")
print(top_5_estados.to_string())

# Contexto histórico para interpretar o fluxo. Eventos não provam causalidade.
fatos_historicos = {
    1989: "Queda do Muro de Berlim, na Alemanha",
    1990: "Copa do Mundo na Itália",
    1991: "Dissolução da União Soviética",
    1992: "Conferência da ONU sobre meio ambiente no Rio; Olimpíadas em Barcelona",
    1993: "Início do mercado comum entre países da União Europeia",
    1994: "Copa do Mundo nos Estados Unidos",
    1995: "Criação da organização que define regras do comércio entre países",
    1996: "Jogos Olímpicos de Atlanta",
    1997: "Crise financeira asiática",
    1998: "Copa do Mundo na França",
    1999: "Lançamento do euro para transações financeiras na Europa",
    2000: "Jogos Olímpicos de Sydney",
    2001: "Ataques de 11 de setembro nos Estados Unidos; mais controles em voos",
    2002: "Copa do Mundo na Coreia do Sul e no Japão",
    2003: "Surto de SARS, uma doença respiratória que afetou viagens",
    2004: "Jogos Olímpicos de Atenas",
    2005: "Exposição internacional de tecnologia e cultura em Aichi, Japão",
    2006: "Copa do Mundo na Alemanha",
    2007: "Jogos Pan-Americanos no Rio de Janeiro",
    2008: "Jogos Olímpicos de Pequim; crise financeira global",
    2009: "Pandemia de gripe A (H1N1)",
    2010: "Copa do Mundo na África do Sul",
    2011: "Protestos e conflitos no Norte da África e Oriente Médio afetaram viagens",
    2012: "Conferência da ONU sobre desenvolvimento sustentável no Rio; Olimpíadas em Londres",
    2013: "Jornada Mundial da Juventude no Rio de Janeiro",
    2014: "Copa do Mundo no Brasil",
    2015: "Exposição internacional em Milão; início do surto de Zika nas Américas",
    2016: "Olimpíadas no Rio; visto temporariamente dispensado para quatro países; Zika",
    2017: "Nenhum grande evento internacional no Brasil registrado nesta lista",
    2018: "Copa do Mundo na Rússia",
    2019: "Visitantes de quatro países passaram a poder vir sem visto, a partir de junho",
    2020: "Pandemia de COVID-19 e restrições de viagens; Olimpíadas de Tóquio adiadas",
    2021: "Restrições por COVID-19; Olimpíadas de Tóquio sem visitantes estrangeiros",
    2022: "Retomada gradual das viagens internacionais; Copa do Mundo no Catar",
    2023: "Brasil anunciou que voltaria a exigir visto de visitantes de quatro países",
    2024: "Olimpíadas em Paris; reunião de líderes do G20 no Rio de Janeiro",
    2025: "Conferência do Clima da ONU em Belém; visto voltou a ser exigido de quatro países",
}

media_mensal_por_ano = (
    df.groupby(["ano", "mes_num"])["chegadas"].sum().groupby("ano").mean()
)

print("\nContexto histórico e média mensal de chegadas por ano:")
for ano in sorted(df["ano"].unique()):
    fato = fatos_historicos.get(
        int(ano),
        "Sem fato internacional de grande impacto no turismo brasileiro registrado nesta lista",
    )
    media = f"{media_mensal_por_ano.loc[ano]:,.0f}".replace(",", ".")
    print(f"{int(ano)}: {fato} | média mensal: {media} chegadas")

# Identifica os cinco principais países de origem no período inteiro.
top_5_paises = df.groupby("pais")["chegadas"].sum().sort_values(ascending=False).head(5)
print("\n5 principais países de origem (todos os anos):")
print(top_5_paises.to_string())

# Prepara séries anuais: estados de entrada, países de origem e via de acesso.
serie_estados = (
    df[df["uf"].isin(top_5_estados.index)]
    .groupby(["ano", "uf"])["chegadas"]
    .sum()
    .unstack("uf", fill_value=0)
    .sort_index()
)
serie_origens = (
    df[df["pais"].isin(top_5_paises.index)]
    .groupby(["ano", "pais"])["chegadas"]
    .sum()
    .unstack("pais", fill_value=0)
    .sort_index()
)
serie_vias = (
    df[df["via_acesso"].str.casefold() != "fluvial"]
    .groupby(["ano", "via_acesso"])["chegadas"]
    .sum()
    .unstack("via_acesso", fill_value=0)
    .sort_index()
)

fig, axes = plt.subplots(
    4,
    1,
    figsize=(17, 29),
    sharex=True,
    gridspec_kw={"height_ratios": [1, 1, 1, 3]},
)
graficos = [
    (
        axes[0],
        serie_estados,
        "Fluxo anual nos 5 principais estados de entrada",
        "Estado",
    ),
    (
        axes[1],
        serie_origens,
        "Fluxo anual dos turistas por país de origem (5 principais)",
        "País de origem",
    ),
    (
        axes[2],
        serie_vias,
        "Como os turistas chegam: fluxo anual por via de acesso",
        "Via de acesso",
    ),
]

for ax, serie, titulo, titulo_legenda in graficos:
    serie.plot(ax=ax, marker="o", markersize=3)
    ax.set_title(titulo)
    ax.set_ylabel("Chegadas de turistas")
    ax.grid(True, alpha=0.3)
    ax.axvline(x=2019, color="red", linestyle="--", linewidth=1.5)
    ax.axvline(x=2022, color="darkred", linestyle="--", linewidth=1.5)
    ax.text(
        2020.5,
        0.96,
        "Pandemia",
        transform=ax.get_xaxis_transform(),
        ha="center",
        va="top",
        color="darkred",
        fontweight="bold",
        bbox={"facecolor": "white", "alpha": 0.7, "edgecolor": "none"},
    )
    ax.legend(title=titulo_legenda)

# Tabela legível com um evento (ou observação) e a média mensal de cada ano.
ax_contexto = axes[3]
ax_contexto.axis("off")
anos = sorted(int(ano) for ano in df["ano"].unique())
linhas_contexto = []
for ano in anos:
    evento = fatos_historicos.get(
        ano, "Nenhum grande evento internacional no Brasil registrado nesta lista"
    )
    media = f"{media_mensal_por_ano.loc[ano]:,.0f}".replace(",", ".")
    linhas_contexto.append([str(ano), evento, media])

tabela = ax_contexto.table(
    cellText=linhas_contexto,
    colLabels=["Ano", "Fato histórico (contexto)", "Média mensal de chegadas"],
    colWidths=[0.08, 0.68, 0.24],
    cellLoc="left",
    colLoc="left",
    bbox=[0.02, 0, 0.96, 0.95],
)
tabela.auto_set_font_size(False)
tabela.set_fontsize(8)
for (linha, coluna), celula in tabela.get_celld().items():
    if linha == 0:
        celula.set_text_props(weight="bold", color="white")
        celula.set_facecolor("steelblue")
    elif linha % 2 == 0:
        celula.set_facecolor("#eef3f8")

ax_contexto.set_title(
    "Contexto histórico e média mensal de chegadas por ano\n"
    "(a coincidência com um evento não comprova que ele causou a variação)",
    pad=10,
)
axes[2].set_xlabel("Ano")
axes[2].tick_params(axis="x", labelbottom=True)
fig.suptitle(
    "Origem, entrada e via de acesso dos turistas — todos os anos", fontsize=15
)
fig.tight_layout()
Path("graficos").mkdir(parents=True, exist_ok=True)
fig.savefig("graficos/analise_exploratoria.png", dpi=150, bbox_inches="tight")
plt.show()
