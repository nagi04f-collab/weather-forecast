#ローマ字1文字目は大文字で入力した都市の12時間ごとの天気
#元のプログラムが3時間ごとの天気を取得しているため求めていた時間帯の天気を取得できない場合がある。

import requests

API_KEY = ""

city = input("場所を入力するえ＞")

#入力した都市の緯度と経度を取得するAPI
geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
geo_res = requests.get(geo_url).json()

if not geo_res:
    print("都市が見つかりませんでした。")
    exit()

lat_in = geo_res[0]["lat"]
lon_in = geo_res[0]["lon"]

print(f"都市: {city}")
print(f"緯度: {lat_in}, 経度: {lon_in}")

#openweatherから天気を受け取るapiとurl
URL = "https://openweathermap.org/data/2.5/"
place = "Tokyo"
data_forecast = requests.get(f"https://api.openweathermap.org/data/2.5/forecast?lat={lat_in}&lon={lon_in}&appid={API_KEY}&lang=ja&units=metric").json()

i = 0
forecast = "6時間ごとの天気を教えてやるえ\n"

#3時間ごとの天気を6時間ごとに変換して出力
if "list" in data_forecast:
    for d in data_forecast["list"]:
        if (i+1)%2==0:
            date = d["dt_txt"]
            weather_1 = d["weather"][0]["description"]
            temp = d["main"]["temp"] 
            
            forecast += date + "\n" \
                        + weather_1 + "\n"\
                        + str(temp) + "℃" + "\n"
                                   
        i = i + 1

print(forecast)