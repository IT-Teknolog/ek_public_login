import requests
import datetime

headers = {}
headers['Accept'] = 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7'
headers['Accept-Language'] = 'da-DK,da;q=0.9,en-GB;q=0.8,en-US;q=0.7,en;q=0.6'
headers['Cache-Control'] = 'max-age=0'
headers['Connection'] = 'keep-alive'
headers['Content-Type'] = 'application/x-www-form-urlencoded'
headers['Origin'] = 'http://192.168.200.1:8002'
headers['Referer'] = 'http://192.168.200.1:8002/index.php?zone=guest&redirurl=http%3A%2F%2Fwww.msftconnecttest.com%2Fredirect'
headers['Upgrade-Insecure-Requests'] = '1'
headers['User-Agent'] = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0'

data = {}
data['redirurl'] = 'http%3A%2F%2Fkea.dk'
data['accept'] = 'Login'

url = 'http://192.168.200.1:8002/index.php?zone=guest'

def log_data(msg):
        with open("python_log.txt", "a") as file:
                    file.write(f"{datetime.datetime.now()}: {msg} \n")

try:
    res = requests.post(url, data=data, headers=headers)
    print(f"status code: {res.status_code}")
    if not res.status_code == 200:
        msg = "You might not have any internet"
        print(msg)
        log_data(msg)
    else:
        msg = 'You should have internet access now'
        print(msg)
        log_data(msg)
except Exception as e:
        print(e)
        log_data(e)
