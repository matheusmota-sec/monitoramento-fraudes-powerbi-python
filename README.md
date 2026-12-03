# 🛡️ Monitoramento de Fraudes & Backtest de Regras Transacionais

Projeto de **Análise de Dados e Prevenção a Fraudes (PLD/Fraude Transacional)** desenvolvido com **Python** e **Power BI**, simulando o monitoramento operacional de transações financeiras (PIX, Cartão Virtual e Transferências) e o impacto de regras de bloqueio preventivo.

---

## 🎯 Contexto e Objetivo de Negócio

Em operações bancárias digitais, o time de Prevenção a Fraudes precisa equilibrar dois indicadores conflitantes:
1. **Mitigar perdas financeiras** bloqueando transações fraudulentas antes da liquidação.
2. **Reduzir o atrito com clientes legítimos** evitando falsos positivos (bloqueios indevidos que geram chamados no atendimento e churn).

Este projeto resolve esse problema em duas frentes:
* **Engenharia e Simulação de Dados (Python):** Geração de logs transacionais realistas com padrões de ataque (madrugada, canais digitais, tickets elevados e scores de risco).
* **Dashboard Executivo e Simulador (Power BI):** Painel gerencial em duas camadas para acompanhamento de KPIs e teste de sensibilidade da nota de corte (*Score de Risco*).

---
## 📁 Estrutura do Repositório

```text
monitoramento-fraudes-powerbi-python/
├── dashboard/
│   └── monitoramento_fraudes.pbix    # Arquivo do Power BI
├── data/
│   └── transacoes_bancarias.csv      # Base transacional gerada (25.000 linhas)
├── images/
│   ├── 01_visao_executiva.png        # Print da Página 1 do dashboard
│   └── 02_backtest_regras.png        # Print da Página 2 do dashboard
├── src/
│   └── gerar_dados.py                # Script Python gerador da base
└── README.md                         # Documentação do projeto
````
## 📊 Estrutura do Dashboard

### 1. Visão Executiva (Monitoramento Operacional)
Focada no diagnóstico rápido da operação, identificando **onde, quando e em qual faixa de valor** os ataques ocorrem:
- **KPIs Principais:** Volume Transacionado, Volume Fraudado, Total de Fraudes Detectadas e Taxa de Fraude (`%`).
- **Evolução Diária:** Acompanhamento temporal para identificar picos anômalos de ataque.
- **Canais Críticos:** Comparativo de exposição financeira por canal (*App - PIX*, *Cartão Virtual*, etc.).
- **Mapa de Calor (Dia x Hora):** Identificação da janela crítica de atuação fraudulenta (concentração nas primeiras horas da madrugada).

![Visão Executiva](images/01_visao_executiva.png)

---

### 2. Estratégia & Backtest de Regras (Simulador de Score)
Focada na tomada de decisão da equipe de Risco, avaliando a eficiência do motor de regras atual:
- **Prejuízo Evitado vs. Perda Líquida:** Quanto dinheiro foi salvo pelos bloqueios automáticos frente às fraudes que passaram aprovadas.
- **Falsos Positivos:** Quantidade de clientes legítimos barrados preventivamente pela regra.
- **Simulador Interativo (`score_risco`):** Segmentação dinâmica que permite testar diferentes pontos de corte e observar em tempo real o *trade-off* entre segurança e experiência do cliente.
- **Principais Gatilhos de Alerta:** Ranking das regras mais acionadas na operação.

![Estratégia e Backtest](images/02_backtest_regras.png)

---

## 🛠️ Tecnologias e Técnicas Utilizadas

**Python:** Engenharia e geração da base transacional sintética (`csv`, `random`, `datetime`).
- **Power BI:** Modelagem visual, filtros avançados por contexto (`flag_fraude`, `status_regra`), formatação condicional dinâmica (Heatmap) e design de interface focado em hierarquia visual.

---

## 🚀 Como Executar Localmente

1. Clone este repositório:
   ```bash
   git clone https://github.com/matheusmota-sec/monitoramento-fraudes-powerbi-python.git
   python src/gerar_dados.py
