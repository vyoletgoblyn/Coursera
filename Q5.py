import pandas as pd
import plotly.graph_objects as go
from bs4 import BeautifulSoup
from plotly.subplots import make_subplots
import IPython
import requests
import plotly.io as pio
import yfinance as yf

from Q3 import gme_data
from Q4 import gme_revenue

pio.renderers.default = "browser"
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def make_graph(stock_data, revenue_data, stock):
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        subplot_titles=("Historical Share Price", "Historical Revenue"),
        vertical_spacing=0.3
    )

    stock_data_specific = stock_data[stock_data['Date'] <= '2021-06-14'].copy()
    revenue_data_specific = revenue_data[revenue_data['Date'] <= '2021-04-30'].copy()

    stock_data_specific['Date'] = pd.to_datetime(stock_data_specific['Date'])
    revenue_data_specific['Date'] = pd.to_datetime(revenue_data_specific['Date'])

    fig.add_trace(
        go.Scatter(
            x=stock_data_specific['Date'],
            y=stock_data_specific['Close'].astype("float"),
            name="Share Price"
        ),
        row=1, col=1
    )

    fig.add_trace(
        go.Scatter(
            x=revenue_data_specific['Date'],
            y=revenue_data_specific['Revenue'].astype("float"),
            name="Revenue"
        ),
        row=2, col=1
    )

    fig.update_xaxes(title_text="Date", row=1, col=1)
    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Price ($US)", row=1, col=1)
    fig.update_yaxes(title_text="Revenue ($US Millions)", row=2, col=1)

    fig.update_layout(
        showlegend=False,
        height=900,
        title=stock,
        xaxis_rangeslider_visible=True
    )

    fig.show(renderer="browser")

make_graph(gme_data, gme_revenue, "GME")