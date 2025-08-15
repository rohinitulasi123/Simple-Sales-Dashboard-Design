import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# Load dataset
df = pd.read_csv("Superstore_Sales.csv")

# Convert Order Date to datetime and extract Month-Year
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month-Year'] = df['Order Date'].dt.to_period('M').astype(str)

# Create app
app = Dash(__name__)

# Layout
app.layout = html.Div([
    html.H1("Sales Dashboard", style={'textAlign': 'center'}),

    # Filter
    html.Label("Select Region:"),
    dcc.Dropdown(
        id='region_filter',
        options=[{'label': r, 'value': r} for r in df['Region'].unique()],
        value=None,
        placeholder="All Regions",
        multi=False
    ),

    # Charts
    dcc.Graph(id='line_chart'),
    dcc.Graph(id='bar_chart'),
    dcc.Graph(id='donut_chart')
])

# Callback for updating charts
@app.callback(
    [Output('line_chart', 'figure'),
     Output('bar_chart', 'figure'),
     Output('donut_chart', 'figure')],
    [Input('region_filter', 'value')]
)
def update_charts(selected_region):
    filtered_df = df if not selected_region else df[df['Region'] == selected_region]

    # Line Chart
    line_fig = px.line(filtered_df.groupby('Month-Year')['Sales'].sum().reset_index(),
                       x='Month-Year', y='Sales',
                       title="Sales Over Months")

    # Bar Chart
    bar_fig = px.bar(filtered_df.groupby('Region')['Sales'].sum().reset_index(),
                     x='Region', y='Sales',
                     title="Sales by Region",
                     color='Sales')

    # Donut Chart
    donut_fig = px.pie(filtered_df.groupby('Category')['Sales'].sum().reset_index(),
                       names='Category', values='Sales',
                       title="Sales by Category",
                       hole=0.4)

    return line_fig, bar_fig, donut_fig

if __name__ == '__main__':
    app.run(debug=True)
