from bs4 import BeautifulSoup as bs
import requests 
url="https://www.scrapethissite.com/pages/simple/"
response=requests.get(url)#collecting data from site
#print(response)
soup=bs(response.text)#defining soup
# print(type(soup))
# print(soup.find('title').text)#find text inside title tag
data=soup.find_all('div',class_="col-md-4 country")#find base4d in division
# print(data[:2])#print only first two contry
#country_1=data[0]#taking data from first country

country_list=[]

for country_1 in data: #printing all data

    country_name=country_1.find('h3',class_="country-name").text.strip()
    #print(country_name)#print first country name
    capital_name=country_1.find('span',class_="country-capital").text
    #print(capital_name)#print first country capital name
    population=country_1.find('span',class_="country-population").text
    #print(population)
    area=country_1.find('span',class_="country-area").text
    #print(area)
    country_list.append((country_name,capital_name,population,area))
    print(country_list) #appending to list