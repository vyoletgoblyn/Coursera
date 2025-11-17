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

#Question3
gme = yf.Ticker("GME")
gme_info = gme.info
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)
print(gme_data.head())
