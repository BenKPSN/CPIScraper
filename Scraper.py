import requests
import buetifulsoup


URL = "https://ca.indeed.com/jobs?q=Actuarial&l=Burnaby%2C+BC"
page = requests.get(URL)

print(page)