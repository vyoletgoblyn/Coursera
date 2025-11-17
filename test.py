import pandas as pd
import plotly.graph_objects as go
from bs4 import BeautifulSoup
from plotly.subplots import make_subplots
import IPython
import requests
import plotly.io as pio
import yfinance as yf
pio.renderers.default = "iframe"
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

#Question1
#loads YFinance Ticket for TSLA, maximum period, prints first 5 rows
tsla = yf.Ticker("TSLA")
tsla_info = tsla.info
tsla_data = tsla.history(period="max")
tsla_data.reset_index(inplace=True)
print(tsla_data.head())