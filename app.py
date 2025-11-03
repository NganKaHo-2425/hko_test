from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route("/")
def index():
    # 呼叫 HKO API
    url = "https://data.weather.gov.hk/weatherAPI/opendata/weather.php?dataType=rhrread&lang=tc"
    response = requests.get(url)
    data = response.json()

    # 擷取所需資料
    temperature = data["temperature"]["data"][0]["value"]
    humidity = data["humidity"]["data"][0]["value"]
    rainfall = data["rainfall"]["data"][0]["max"]

    return render_template("index.html", temperature=temperature, humidity=humidity, rainfall=rainfall)

if __name__ == "__main__":
    app.run(debug=True)
