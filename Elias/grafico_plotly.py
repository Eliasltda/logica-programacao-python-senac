import pandas as pd
import plotly.express as plx

dados = {
    'Cidades': ['Campo Grande','Dorados','Corumbá','Três Lagoas','Paranaíba','Nova Andradina'],
    'Alunos':[120,90,60,75,89,57]
}

#mostrar dados em formato de tabela
df = pd.DataFrame(dados)

#Criar grafico de barras
grafico = plx.bar(
    df,
    x = 'Cidades',
    y = 'Alunos',
    title = "Quantidade de alunos por cidade",
    color = 'Cidades'
    )

grafico.show()
