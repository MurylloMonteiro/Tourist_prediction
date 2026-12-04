# Volumetria de turistas

Projeto acadêmico desenvolvido para a disciplina de **Machine Learning** da faculdade. O objetivo é praticar análise de dados e regressão com série temporal, usando o histórico de chegadas de turistas internacionais ao Brasil para estimar valores futuros.

O conjunto consolidado reúne chegadas por país de origem, estado, via de acesso, ano e mês. O projeto também explora como organizar, visualizar e avaliar dados antes de interpretar as previsões.

## O que o projeto faz

- Analisa o fluxo de turistas por estado, país de origem e via de acesso ao longo dos anos.
- Compara a previsão mensal de 2025 com os valores reais de 2025 e calcula o erro médio absoluto (MAE).
- Treina uma regressão linear de série temporal e estima as chegadas mensais para 2026.
- Salva os gráficos produzidos na pasta `graficos/`.

## Estrutura

```text
Datasets/
  chegadas_limpo.csv.gz       # Dados consolidados
  dataset/                    # Arquivos CSV separados por ano
src/
  EDA/
    analise_exploratoria.py   # Análise exploratória e contexto histórico
  volumetria.py               # Entrada principal: carrega dados e coordena o fluxo
  volumetria_modelo.py        # Preparação das variáveis, treinamento e previsão
  volumetria_graficos.py      # Funções para montar e salvar os gráficos
graficos/                     # Imagens geradas ao executar os scripts
```

O CSV consolidado está comprimido como `chegadas_limpo.csv.gz` para reduzir o tamanho armazenado no Git. O pandas lê esse arquivo diretamente com `read_csv`.

As colunas do consolidado são `continente`, `pais`, `uf`, `via_acesso`, `ano`, `mes`, `mes_num` e `chegadas`. `chegadas` é a quantidade registrada para a combinação dos demais campos; os scripts somam esses registros para obter totais mensais, anuais e por categoria.

## Requisitos

- Python 3.10 ou superior
- pandas
- NumPy
- scikit-learn
- Matplotlib

## Instalação

Na pasta raiz do projeto, crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate
```

No Windows PowerShell, ative com:

```powershell
venv\Scripts\Activate.ps1
```

Instale as bibliotecas necessárias:

```bash
python -m pip install pandas numpy scikit-learn matplotlib
```

## Executar a análise exploratória

```bash
python src/EDA/analise_exploratoria.py
```

A análise imprime os cinco estados com maior fluxo, os cinco países de origem com maior fluxo e um contexto histórico por ano. Também abre e salva a figura completa em:

```text
graficos/analise_exploratoria.png
```

A figura contém séries anuais dos cinco principais estados, dos cinco principais países de origem e das vias de acesso (sem a categoria fluvial), além da tabela com fatos históricos e média mensal de chegadas.

## Executar o modelo de série temporal

```bash
python src/volumetria.py
```

O programa agrega as chegadas por mês e passa essa série para `volumetria_modelo.py`. O modelo usa:

- ano, para representar a tendência temporal;
- seno e cosseno do mês, para representar a sazonalidade anual;
- chegadas do mesmo mês de 12 e 24 meses antes.

O teste de 2025 treina com os anos disponíveis até 2024 e compara a previsão com os dados reais de 2025. Em seguida, o modelo é ajustado para estimar 2026. Para essa previsão, os anos 2020, 2021 e 2022 são excluídos do treinamento por serem atípicos durante a pandemia.

O MAE da validação de 2025 aparece no título do gráfico de previsão. A estimativa mensal e o total de 2026 aparecem nos gráficos gerados pelo módulo `volumetria_graficos.py`.

## Gráficos gerados

Ao executar `src/volumetria.py`, a pasta `graficos/` recebe a figura completa e os gráficos individuais:

- `volumetria_completa.png`
- `chegadas_anuais.png`
- `valores_reais_2025.png`
- `previsao_2025.png`
- `previsao_2026.png`
- `paises_origem_2025.png`

## Observação sobre os resultados

As previsões são estimativas baseadas nos padrões históricos e nas variáveis incluídas no modelo. Mudanças econômicas, eventos, regras de visto, oferta de voos ou outras situações inesperadas podem alterar o fluxo real. A coincidência entre um evento histórico e uma mudança nas chegadas não comprova, por si só, que o evento causou essa mudança.
