import requests

def get_environment_data():

    lat = -19.9167
    lon = -43.9345
    date = "20240115"

    url = (
        "https://power.larc.nasa.gov/api/temporal/daily/point?"
        f"parameters=T2M,RH2M,ALLSKY_SFC_SW_DWN,WS2M,PS"
        f"&community=SB"
        f"&longitude={lon}"
        f"&latitude={lat}"
        f"&start={date}"
        f"&end={date}"
        f"&format=JSON"
    )

    response = requests.get(url)
    data = response.json()

    params = data["properties"]["parameter"]

    # pega automaticamente a data retornada
    key = list(params["T2M"].keys())[0]

    temperature = params["T2M"][key]
    humidity = params["RH2M"][key]
    solar_radiation = params["ALLSKY_SFC_SW_DWN"][key]
    wind_speed = params["WS2M"][key]
    pressure = params["PS"][key]

    return temperature, humidity, solar_radiation, wind_speed, pressure