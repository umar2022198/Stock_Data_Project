# Question 1 - Extracting Tesla Stock Data Using yfinance - 2 Points
# Question 2 - Extracting Tesla Revenue Data Using Webscraping - 1 Points
# Question 3 - Extracting GameStop Stock Data Using yfinance - 2 Points
# Question 4 - Extracting GameStop Revenue Data Using Webscraping - 1 Points
# Question 5 - Tesla Stock and Revenue Dashboard - 2 Points
# Question 6 - GameStop Stock and Revenue Dashboard- 2 Points
# Question 7 - Sharing your Assignment Notebook - 2 Points

import yfinance as yf

tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max")
tesla_data.reset_index(inplace=True)
tesla_data.head()


import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.macrotrends.net/stocks/charts/TSLA/tesla/revenue"
html_data = requests.get(url).text
soup = BeautifulSoup(html_data, "html.parser")

tables = soup.find_all("table")
for table in tables:
    if "Tesla Quarterly Revenue" in table.text:
        tesla_revenue = pd.read_html(str(table))[0]

tesla_revenue.columns = ["Date", "Revenue"]
tesla_revenue["Revenue"] = tesla_revenue["Revenue"].replace({'\$':'', ',':''}, regex=True)
tesla_revenue.dropna(inplace=True)
tesla_revenue.head()


gme = yf.Ticker("GME")
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)
gme_data.head()
url = "https://www.macrotrends.net/stocks/charts/GME/gamestop/revenue"
html_data = requests.get(url).text
soup = BeautifulSoup(html_data, "html.parser")

tables = soup.find_all("table")
for table in tables:
    if "GameStop Quarterly Revenue" in table.text:
        gme_revenue = pd.read_html(str(table))[0]

gme_revenue.columns = ["Date", "Revenue"]
gme_revenue["Revenue"] = gme_revenue["Revenue"].replace({'\$':'', ',':''}, regex=True)
gme_revenue.dropna(inplace=True)
gme_revenue.head()

import plotly.graph_objects as go

fig = go.Figure()
fig.add_trace(go.Scatter(x=tesla_data['Date'], y=tesla_data['Close'], name="Tesla Stock Price"))
fig.add_trace(go.Bar(x=tesla_revenue['Date'], y=tesla_revenue['Revenue'], name="Tesla Revenue"))
fig.update_layout(title="Tesla Stock and Revenue", xaxis_title="Date", yaxis_title="USD ($)")
fig.show()

fig = go.Figure()
fig.add_trace(go.Scatter(x=gme_data['Date'], y=gme_data['Close'], name="GameStop Stock Price"))
fig.add_trace(go.Bar(x=gme_revenue['Date'], y=gme_revenue['Revenue'], name="GameStop Revenue"))
fig.update_layout(title="GameStop Stock and Revenue", xaxis_title="Date", yaxis_title="USD ($)")
fig.show()
tesla_revenue.tail(5)
gme_data.head()
# Import libraries
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: URL of the website
url = "https://www.macrotrends.net/stocks/charts/GME/gamestop/revenue"

# Step 2: Download the HTML content
html_data = requests.get(url).text

# Step 3: Parse HTML using BeautifulSoup
soup = BeautifulSoup(html_data, "html.parser")

# Step 4: Find all tables in the HTML
tables = soup.find_all("table")

# Step 5: Extract the revenue table
for table in tables:
    if "GameStop Quarterly Revenue" in table.text:
        gme_revenue = pd.read_html(str(table))[0]
        break

# Step 6: Clean and format the data
gme_revenue.columns = ["Date", "Revenue"]
gme_revenue["Revenue"] = gme_revenue["Revenue"].replace({'\$':'', ',':''}, regex=True)
gme_revenue.dropna(inplace=True)

# Step 7: Display the first few rows
print("📊 GameStop Revenue Data (Extracted):")
print(gme_revenue.head())

# Optional: Save to CSV
gme_revenue.to_csv("GME_Revenue.csv", index=False)
print("\n💾 Data saved to 'GME_Revenue.csv' successfully!")

import plotly.graph_objects as go

# Define the function
def make_graph(stock_data, revenue_data, stock_name):
    fig = go.Figure()

    # Line chart for stock closing prices
    fig.add_trace(go.Scatter(
        x=stock_data['Date'],
        y=stock_data['Close'],
        name='Stock Price'
    ))

    # Bar chart for revenue
    fig.add_trace(go.Bar(
        x=revenue_data['Date'],
        y=revenue_data['Revenue'],
        name='Revenue'
    ))

    # Update layout and title
    fig.update_layout(
        title=f"{stock_name} Stock Price and Revenue Over Time",
        xaxis_title="Date",
        yaxis_title="USD ($)",
        legend_title="Legend"
    )

    fig.show()

# 🧠 Now call the function for Tesla
make_graph(tesla_data, tesla_revenue, "Tesla")
# Using the same make_graph() function defined earlier

make_graph(gme_data, gme_revenue, "GameStop")
