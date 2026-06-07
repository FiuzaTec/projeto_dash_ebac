import pandas as pd
from dash import Dash, dcc, html
import plotly.express as px

df = pd.read_csv("ecommerce_estatistica (1).csv")

grafico_histograma = px.histogram(df, x="Nota", title="Distribuição das Notas")

grafico_dispersao = px.scatter(
    df,
    x="Preço",
    y="Nota",
    title="Relação entre Preço e Nota"
)

grafico_barras = px.bar(
    df["Marca"].value_counts().head(10).reset_index(),
    x="Marca",
    y="count",
    title="Top 10 Marcas com Mais Produtos"
)

grafico_pizza = px.pie(
    df,
    names="Temporada",
    title="Distribuição por Temporada"
)

grafico_boxplot = px.box(
    df,
    x="Gênero",
    y="Preço",
    title="Preço por Gênero"
)

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Dashboard Ecommerce - EBAC"),

    html.H2("Histograma"),
    dcc.Graph(figure=grafico_histograma),

    html.H2("Gráfico de Dispersão"),
    dcc.Graph(figure=grafico_dispersao),

    html.H2("Gráfico de Barras"),
    dcc.Graph(figure=grafico_barras),

    html.H2("Gráfico de Pizza"),
    dcc.Graph(figure=grafico_pizza),

    html.H2("Boxplot"),
    dcc.Graph(figure=grafico_boxplot),
])

if __name__ == "__main__":
    app.run(debug=True)