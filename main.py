import requests
from twilio.rest import Client

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
stock_API_Key="STOCK_API_KEY"
news_API_KEY="NEWS_API_KEY"

twilio_account_sid = "twilio_account_sid"
twilio_auth_token = "twilio_auth_token"

'''Please Run the next Day to actually finish the code, there is a limit to the amount of requests one can make per day ans add up or down arrows'''
# stock_params={
#     "function":"TIME_SERIES_DAILY",
#     "symbol":STOCK,
#     "apikey":stock_API_Key
# }
# stock_response=requests.get(url='https://www.alphavantage.co/query',params=stock_params)
# stock_response.raise_for_status()
# data=stock_response.json()

# stock_data=[value for (key,value) in data.items()]
# yesterday_close=float(stock_data[0]["4. close"])
# day_before_yesterday_day_close=float(stock_data[1]["4. close"])

#up_down=None
# difference=yesterday_close - day_before_yesterday_day_close
#if difference>0:
    #up_down="📈"
#else:
    #up_down="📉"

# change=round(( difference / day_before_yesterday_day_close) * 100)
# if  abs(change)>5:
#     print("Get news") Put news

'''News Request Stuff'''

news_params={
    "apiKey":news_API_KEY,
    "q":COMPANY_NAME,
    "from":"2025-08-23",
    "to":"2025-08-24",
    "sortBy":"relevancy"
}

news_response=requests.get(url="https://newsapi.org/v2/everything",params=news_params)
news_response.raise_for_status()

tester=news_response.json()
news_data=news_response.json()['articles']
articles=news_data[:3]

#Note add into a message the companyname,up_down variable and change and add a percentage
message_articles=[f"Headline:{article['title']} \nBrief:{article['description']} \nLink:{article['url']}" for article in articles]

client = Client(twilio_account_sid, twilio_auth_token)
for article in message_articles:
    message = client.messages.create(
        from_='whatsapp:+YOUR_NUMBER',
        body=article,
        to='whatsapp:+ANOTHER_NUMBER'
        )
    print(message.status)


