from pathlib import Path

import matplotlib.pyplot as plt


def grafico_anual(ax, anual, previsao_2026):
    """Desenha o histórico anual e o total previsto para 2026."""
    ax.plot(anual.index, anual.values, marker="o", label="Real (1989–2025)")
    ax.scatter(
        [2026],
        [previsao_2026["previsao"].sum() / 1e6],
        color="red",
        marker="D",
        label="Previsão do modelo para 2026",
        zorder=3,
    )
    ax.set_title("Chegadas anuais de turistas ao Brasil", pad=14)
    ax.set_ylabel("Milhões de chegadas", labelpad=10)
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)


def grafico_previsao_2025(ax, teste_2025, mae):
    """Mostra a previsão mensal do modelo para 2025."""
    ano_teste = int(teste_2025["ano"].iloc[0])
    ax.plot(
        teste_2025["mes_num"],
        teste_2025["previsao"] / 1e3,
        "r--o",
        label=f"Previsão mensal para {ano_teste}",
    )
    ax.set_title(
        f"Previsão do modelo para {ano_teste}\nErro médio: {mae:,.0f} chegadas/mês",
        pad=14,
    )
    ax.set_xticks(range(1, 13))
    ax.set_xlabel("Mês", labelpad=8)
    ax.set_ylabel("Milhares de chegadas", labelpad=10)
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)


def grafico_real_2025(ax, teste_2025):
    """Mostra abaixo os valores reais mensais do ano de teste."""
    ax.plot(
        teste_2025["mes_num"],
        teste_2025["chegadas"] / 1e3,
        color="seagreen",
        marker="o",
        label="Valor real",
    )
    ano_teste = int(teste_2025["ano"].iloc[0])
    ax.set_title(f"Valores reais de chegadas em {ano_teste}", pad=14)
    ax.set_xticks(range(1, 13))
    ax.set_xlabel("Mês", labelpad=8)
    ax.set_ylabel("Milhares de chegadas", labelpad=10)
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)


def grafico_previsao_2026(ax, previsao_2026):
    """Mostra a previsão mensal para 2026."""
    ax.plot(
        previsao_2026["mes_num"],
        previsao_2026["previsao"] / 1e3,
        "r--o",
        label="Previsão 2026",
    )
    ax.set_title("Previsão mensal de chegadas para 2026", pad=14)
    ax.set_xticks(range(1, 13))
    ax.set_xlabel("Mês", labelpad=8)
    ax.set_ylabel("Milhares de chegadas", labelpad=10)
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)


def grafico_paises(ax, top_paises):
    """Desenha os dez principais países de origem em 2025."""
    top_paises.sort_values().plot(kind="barh", ax=ax, color="steelblue")
    ax.set_title("10 principais países de origem em 2025", pad=14)
    ax.set_xlabel("Milhões de chegadas", labelpad=8)
    ax.grid(True, axis="x", alpha=0.3)


def _salvar_grafico_individual(nome_arquivo, funcao_grafico, *dados):
    """Desenha e salva um gráfico individual dentro da pasta graficos."""
    figura, eixo = plt.subplots(figsize=(12, 6))
    funcao_grafico(eixo, *dados)
    figura.tight_layout(pad=2)
    figura.savefig(Path("graficos") / nome_arquivo, dpi=150)
    plt.close(figura)


def mostrar_graficos_volumetria(
    anual,
    teste_2025,
    mae,
    previsao_2026,
    top_paises,
    caminho_saida="graficos/volumetria_completa.png",
):
    """Cria os gráficos de volumetria, salva a imagem e a exibe."""
    pasta_graficos = Path("graficos")
    pasta_graficos.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(5, 1, figsize=(13, 22))

    grafico_anual(axes[0], anual, previsao_2026)
    grafico_real_2025(axes[1], teste_2025)
    grafico_previsao_2025(axes[2], teste_2025, mae)
    grafico_previsao_2026(axes[3], previsao_2026)
    grafico_paises(axes[4], top_paises)

    fig.tight_layout(pad=2.0, h_pad=2.8, w_pad=1.5)
    fig.savefig(caminho_saida, dpi=150)

    _salvar_grafico_individual(
        "chegadas_anuais.png", grafico_anual, anual, previsao_2026
    )
    _salvar_grafico_individual(
        "valores_reais_2025.png", grafico_real_2025, teste_2025
    )
    _salvar_grafico_individual(
        "previsao_2025.png", grafico_previsao_2025, teste_2025, mae
    )
    _salvar_grafico_individual(
        "previsao_2026.png", grafico_previsao_2026, previsao_2026
    )
    _salvar_grafico_individual(
        "paises_origem_2025.png", grafico_paises, top_paises
    )

    plt.show()
