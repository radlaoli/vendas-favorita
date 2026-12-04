# Previsão de vendas da loja 44

Projeto da disciplina de Ciência de Dados, na trilha B de modelagem preditiva.

## Pergunta de pesquisa

Uma regressão linear com vendas de 1 e 7 dias antes e dia da semana prevê as vendas do dia seguinte da família GROCERY I na loja 44 com menor erro que repetir as vendas do mesmo dia da semana anterior?

O recorte corresponde à loja de Quito, Pichincha, no Equador. O alvo `sales` representa quantidades vendidas. O experimento simula previsões após o fechamento da véspera, quando pressupomos que suas vendas já estejam registradas.

## Leitura dos resultados

Abra `resultados/relatorio.html` no navegador para ler a análise executada, com gráficos e tabelas. O notebook `notebooks/analise.ipynb` possui o código, as explicações e as saídas da execução. Os indicadores numéricos estão em `resultados/resumo.json`, `metricas_validacao.csv` e `metricas_teste.csv`.

## Dados e aquisição

Fonte oficial e condições de acesso e uso na página [Store Sales – Time Series Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting/data).

O histórico `train.csv` fornece os dados de modelagem. O `stores.csv` contextualiza a loja. Os outros arquivos são inventariados para explicar seu papel no conjunto de dados. O `test.csv` da competição contém 16 datas, de 16 a 31/08/2017, sem vendas observadas. Nosso teste usa um período reservado do histórico com vendas conhecidas.

## Organização

- `notebooks/analise.ipynb` possui a análise canônica, do início ao fim.
- `executar.py` executa o notebook e exporta o relatório HTML.
- `figures/` contém os gráficos gerados pela análise (01 a 03 e 06 a 11 na exploração, 04 e 05 no teste, 12 a 15 na análise dos erros).
- `resultados/` contém tabelas, previsões e o relatório de leitura.
- `data/README.md` explica como obter os dados originais.
- `requirements.txt` fixa as versões das bibliotecas principais.

## Reprodução

Execute os comandos a partir da pasta do projeto. As versões das bibliotecas utilizadas constam em `requirements.txt` e `resultados/resumo.json`.

```powershell
py -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe executar.py --data-dir data
```

Se os arquivos já estiverem em outra pasta, informe-a em `--data-dir`. O leitor aceita tanto `train.csv` como `train.csv/train.csv`, e o mesmo vale para os demais nomes. A execução atualiza o notebook e os resultados gerados. Para trabalhar interativamente, abra o notebook em um editor com suporte a Jupyter e selecione o ambiente com as dependências instaladas.

O código usa somente operações determinísticas, sem amostragem aleatória ou busca aleatória de parâmetros. Cada execução calcula novamente as duas avaliações usando o protocolo fixado neste README. Mudanças de método após consultar o teste exigem registrar um novo experimento e reservar outro período final para uma avaliação independente.

## Decisões metodológicas

Reservamos os últimos 56 dias de calendário para teste e os 28 dias anteriores para validação. A exploração usa o treino. A validação compara os dois métodos definidos na proposta pelo MAE. Em seguida, a regressão é reajustada com treino e validação juntos. Seus coeficientes permanecem fixos durante o teste.

Reindexamos o calendário diário antes de calcular as defasagens. Mantemos as vendas zeradas e os picos. As datas sem alvo ou sem uma das vendas históricas necessárias ficam fora da modelagem, com a cobertura informada por período. Os dois métodos são avaliados nas mesmas datas.

Codificamos o dia da semana em seis indicadores, com segunda-feira como referência. Os preditores da regressão são esses indicadores e as vendas de 1 e 7 dias antes. Limitamos previsões negativas a zero. A referência semanal usa diretamente as vendas de sete dias antes.

O MAE é a métrica principal. Reportamos também o RMSE, o R², o viés médio e os erros por dia da semana. A análise é descritiva e preditiva, com limites de generalização explícitos.

## Principais resultados

No teste de 21/06/2017 a 15/08/2017, com 56 previsões de um dia à frente, a referência semanal apresentou MAE de 1420.34 e a regressão linear, 852.67, na escala de `sales`. A redução relativa do MAE foi de 39.97%. A validação já havia selecionado a regressão pelo menor MAE. O R² no teste foi de 0.79 para a regressão e 0.54 para a referência. A regressão tende a prever abaixo do real, em grande parte porque as vendas cresceram ao longo dos anos e seus coeficientes são fixos, e erra mais nas sextas e perto dos dias de pagamento.

O recorte tem 1.684 registros e quatro datas sem registro, todas em 25 de dezembro. As cinco vendas zeradas ocorrem em 1° de janeiro. Preservamos esses zeros, sem atribuir causa confirmada. A modelagem utiliza 1.585 dias de treino, 28 de validação e 56 de teste, após remover dias sem alvo ou sem os históricos exigidos. A tabela de cobertura no relatório documenta as exclusões.

## Limitações

O experimento avalia uma família em uma loja e uma janela final de oito semanas. Vendas registradas podem refletir restrições de estoque. As quantidades da família podem agregar produtos com unidades distintas. Eventos e promoções não fazem parte dos preditores atuais. Os resultados pressupõem acesso as vendas reais até a véspera, necessário para a previsão de um dia a frente.

## Contribuições do grupo

- Hanna Vitória — preparação e exploração
- Letícia Ribeiro — implementação dos modelos
- Sandrihelly e Radila — avaliação e análise dos erros
- Todas as integrantes revisaram e compreenderam as decisões centrais.

## Referências técnicas

- [Regressão linear no scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html)
- [Erro absoluto médio no scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_absolute_error.html)
