import requests
from bs4 import BeautifulSoup
from datetime import datetime    
now=datetime.now()
dollar_url = "https://www.tgju.org/profile/price_dollar_rl"
dollar_response=requests.get(dollar_url)
doller_soup=BeautifulSoup(dollar_response.text,'html.parser')
price_dtag=doller_soup.find('span',{'data-col':"info.last_trade.PDrCotVal"})
if price_dtag:
    print('1 USD:',price_dtag.text.strip(),'Rial','--',now)
else:
     print('invalide')   
    
Euro_url="https://www.tgju.org/profile/price_eur"     
Euro_response=requests.get(Euro_url)
Euro_soup=BeautifulSoup(Euro_response.text,'html.parser')
price_etag=Euro_soup.find('span',{'data-col':'info.last_trade.PDrCotVal'})
if price_etag:
    print('1 Euro: ',price_etag.text.strip(),'Rial','--',now)
else:
    print('invalide')   

gold_url="https://www.tgju.org/profile/sekeb"
gold_response=requests.get(gold_url)
gold_soup=BeautifulSoup(gold_response.text,'html.parser')
price_gtag=gold_soup.find('span',{'data-col':'info.last_trade.PDrCotVal'})
if price_gtag:
    print('Bahar Azadi:',price_gtag.text.strip(),'Rial','--',now)
else:
    print('Invalid!')    
    

