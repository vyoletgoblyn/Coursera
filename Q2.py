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

#Question2
url =  "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"
tsla_data = requests.get(url).text
soup = BeautifulSoup(tsla_data,"html.parser")
tables = soup.find_all('table')
tsla_revenue_data = pd.DataFrame(columns=["Date", "Revenue"])

for index,table in enumerate(tables):
    if ("Quarterly" in str(table)):
        table_index = index
        for row in tables[table_index].tbody.find_all("tr"):
           col = row.find_all("td")
           if col:
               date = col[0].text.strip()
               revenue = col[1].text.strip()
               new_row = pd.DataFrame([{"Date": date, "Revenue": revenue}])
               tsla_revenue_data = pd.concat([tsla_revenue_data, new_row], ignore_index=True)
               tsla_revenue_data["Revenue"] = tsla_revenue_data['Revenue'].str.replace(r',|\$',"",regex=True)
               tsla_revenue_data.dropna(inplace=True)
               tsla_revenue_data = tsla_revenue_data[tsla_revenue_data['Revenue'] != ""]
print(tsla_revenue_data.tail())