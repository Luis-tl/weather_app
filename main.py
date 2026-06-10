import os
import sys
import requests
from dotenv import load_dotenv
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap

load_dotenv()


#from http.client import responses
#from mimetypes import inited
#from requests import HTTPError

class WeatherApp(QWidget):
    WEATHER_EMOJIS = {
        200: "⛈",
        201: "⛈",
        202: "⛈",
        210: "🌩",
        211: "🌩",
        212: "🌩",
        221: "⚡",
        230: "⛈",

        300: "🌦",
        301: "🌦",
        302: "🌧",

        500: "🌦",
        501: "🌧",
        502: "🌧",
        503: "🌧",
        504: "🌧",

        600: "🌨",
        601: "❄",
        602: "❄",

        701: "🌫",
        711: "💨",
        721: "🌫",
        731: "🌪",

        800: "☀",
        801: "🌤",
        802: "⛅",
        803: "☁",
        804: "☁",
    }


    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter city name:", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get weather", self)
        self.temperature_label = QLabel(self)
        self.icon_label = QLabel(self)
        self.description_label = QLabel (self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.icon_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.icon_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.icon_label.setObjectName("icon_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
            QWidget {
                background-color: #dde5ed;
            }

            QLabel, QPushButton, QLineEdit {
                font-family: Calibri;
            }

            QLabel#city_label {
                font-size: 28px;
                font-style: italic;
                color: #555;
            }

            QLineEdit#city_input {
                font-size: 25px;
                padding: 8px;
                border: 2px solid #d0d7de;
                border-radius: 8px;
                background-color: white;
            }

            QPushButton#get_weather_button {
                font-size: 24px;
                font-weight: bold;
                padding: 10px;
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 8px;
            }

            QPushButton#get_weather_button:hover {
                background-color: #2980b9;
            }

            QPushButton#get_weather_button:pressed {
                background-color: #21618c;
            }

            QLabel#temperature_label {
                font-size: 90px;
                font-weight: bold;
                color: #2c3e50;
            }

            QLabel#icon_label {
                font-size: 100px;
            }

            QLabel#description_label {
                font-size: 28px;
                color: #34495e;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key = os.getenv("OPENWEATHER_API_KEY")
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API key")
                case 403:
                    self.display_error("Forbidden:\nAccess is denied")
                case 404:
                    self.display_error("Not found:\nCity not found")
                case 500:
                    self.display_error("Internal Server Error:\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway:\nInvalid response from the server")
                case 503:
                    self.display_error("Service Unavailable:\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout:\nNo response from the server")
                case _:
                    self.display_error(f"HTTP error occurred:\n{http_error}")


        except requests.exceptions.ConnectionError:
            print("Connection Error")
        except requests.exceptions.Timeout:
            print("Timeout Error")
        except requests.exceptions.TooManyRedirects:
            print("Too many redirects")
        except requests.exceptions.RequestException as req_error:
            print(f"Request error:\n{req_error}")




    def display_error(self,message):
        self.temperature_label.setStyleSheet("font-size: 30px;")
        self.temperature_label.setText(message)
        self.icon_label.clear()
        self.description_label.clear()

    def display_weather(self,data):
        temperature_c = data ["main"]["temp"]
        weather_description = data["weather"][0]["description"]
        icon_code = data["weather"][0]["icon"]
        icon_url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url)
        pixmap = QPixmap()
        pixmap.loadFromData(icon_response.content)
        self.temperature_label.setStyleSheet("font-size: 75px;")
        self.temperature_label.setText(f"{temperature_c:.0f}°C")
        self.description_label.setText(weather_description)
        self.icon_label.setPixmap(pixmap)


    @staticmethod
    def get_weather_emoji(weather_id):
        return WeatherApp.WEATHER_EMOJIS.get(weather_id, "❓")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
