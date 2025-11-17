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

#Question4
url =  "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"
html_data = requests.get(url).text
soup = BeautifulSoup(html_data,"html.parser")
tables = soup.find_all('table')
gme_revenue = pd.DataFrame(columns=["Date", "Revenue"])

for index,table in enumerate(tables):
    if ("Quarterly" in str(table)):
        table_index = index
        for row in tables[table_index].tbody.find_all("tr"):
           col = row.find_all("td")
           if col:
               date = col[0].text.strip()
               revenue = col[1].text.strip()
               new_row = pd.DataFrame([{"Date": date, "Revenue": revenue}])
               gme_revenue = pd.concat([gme_revenue, new_row], ignore_index=True)
               gme_revenue["Revenue"] = gme_revenue['Revenue'].str.replace(r',|\$',"",regex=True)
               gme_revenue.dropna(inplace=True)
               gme_revenue = gme_revenue[gme_revenue['Revenue'] != ""]
print(gme_revenue.tail())