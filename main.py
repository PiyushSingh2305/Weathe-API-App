import sys
import requests
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QLabel, QLineEdit, QMainWindow, QPushButton, QVBoxLayout, QWidget,)
                                                      

class WeatherApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.city_lable = QLabel("Enter city name: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get weather", self)
        self.temperature_lable = QLabel(self)
        self.emoji_lable = QLabel(self)
        self.description_lable = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_lable)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_lable)
        vbox.addWidget(self.emoji_lable)
        vbox.addWidget(self.description_lable)

        central_widget = QWidget()
        central_widget.setLayout(vbox)
        self.setCentralWidget(central_widget)

        self.city_lable.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.get_weather_button.setStyleSheet("text-align: center;")
        self.temperature_lable.setAlignment(Qt.AlignCenter)
        self.emoji_lable.setAlignment(Qt.AlignCenter)
        self.description_lable.setAlignment(Qt.AlignCenter)

        self.city_lable.setObjectName("city_lable")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_lable.setObjectName("temperature_lable")
        self.emoji_lable.setObjectName("emoji_lable")
        self.description_lable.setObjectName("description_lable")

        self.setStyleSheet("""
            QLabel, QPushButton{
                font-family: calibri;         
            }
            QLabel#city_lable{
                font-size: 40px;
                font-style: italic;           
            }
            QLineEdit#city_input{
                font-size: 40px;            
            }
            QPushButton#get_weather_button{
                font-size: 30px;
            }
            QLabel#temperature_lable{
                font-size: 75px;
            }
            QLabel#emoji_lable{
                font-size: 100px;
                font-family: Segoe UI emoji;            
            }
            QLabel#description_lable{
                font-size: 120px;
            }
            """)

        self.get_weather_button.clicked.connect(self.get_weather)


    def get_weather(self):

        api_key = "a46e868c47a3e6ebd09ac91ae3eda3fc"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request.\n Please check the city name.")
                case 401:
                    self.display_error("Unauthorized.\n Please check the API key.")
                case 403:
                    self.display_error("Forbidden.\n Please check the API key.")
                case 404:
                    self.display_error("Not found.\n Please check the city name.")
                case 500:
                    self.display_error("Internal Server Error.\n Please try again later.")
                case 502:
                    self.display_error("Bad Gateway.\n Please try again later.")
                case 503:
                    self.display_error("Service Unavailable.\n Please try again later.")
                case 504:
                    self.display_error("Gateway Timeout.\n Please try again later.")
                case _:
                    self.display_error(f"HTTP error occured\n{http_error}") 

        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error\nCheck your internet.")  
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error") 
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects")               
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error:\n{req_error}")  

        

    def display_error(self, message):
        self.temperature_lable.setStyleSheet("font-size: 30px;")
        self.temperature_lable.setText(message)
        self.emoji_lable.clear()
        self.description_lable.clear()


    def display_weather(self, data):
        self.temperature_lable.setStyleSheet("font-size: 75px;")
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]


        self.temperature_lable.setText(f"{temperature_c:.1f}°C")
        self.emoji_lable.setText(self.get_weather_emoji(weather_id))
        self.description_lable.setText(weather_description)

    @staticmethod
    def get_weather_emoji(weather_id):

        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "☁️"    
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 701 <= weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "🌨️"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return  "🌥️"
        else:
            return ""

        
if __name__=="__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
