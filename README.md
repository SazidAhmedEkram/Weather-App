# 🌤️ **Weather Forecast App (Python)**

A feature-rich **Python Weather Forecast Application** that uses the **OpenWeatherMap API** to fetch real-time weather data, view 7-day forecasts, manage bookmarks, store search history, and interact with a built-in AI Assistant.

This project is perfect for beginners and intermediate developers learning **API integration**, **JSON handling**, **file operations**, and **CLI application development**.

---

## 🚀 **Features**

### ✅ **Real-Time Weather Search**

* Shows:

  * Temperature
  * Weather condition
  * Description
  * Humidity
  * Wind speed
  * Country info

### ✅ **7-Day Weather Forecast**

* Daily:

  * Average temp
  * High & low temp
  * Average humidity
  * Average wind
  * Average pressure
  * Most common weather condition

### ✅ **Bookmarks System**

* Save favorite cities
* View bookmarks
* Delete bookmark entries

### ✅ **Search History Tracking**

* Automatically stores every search
* View formatted history
* Clear selective or all entries

### ✅ **AI Assistant Integration 🤖**

* Opens the custom assistant module
* Helps users interactively

### ✅ **Robust Error Handling**

* Invalid city input
* No internet connection
* Corrupt/missing JSON files
* Keyboard interruption safety

---

## 📂 **Project Structure**

```
Weather-Forecast-App/
│
├── main.py
├── Assistant.py
├── Bookmarks.json
├── Search_History.json
├── README.md
└── requirements.txt
```

---

## 🔧 **Technologies Used**

* **Python 3.x**
* **requests** (for API requests)
* **json** (for storing bookmarks & history)
* **datetime**
* **collections** (Counter, defaultdict)

---

## 📦 **Installation Guide**

### **1. Clone the Repository**

```
git clone https://github.com/USERNAME/Weather-Forecast-App.git
cd Weather-Forecast-App
```

### **2. Create a Virtual Environment (Optional but Recommended)**

**Windows**

```
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```
python3 -m venv venv
source venv/bin/activate
```

### **3. Install Required Libraries**

```
pip install requests
```

---

## 🔑 **Setup OpenWeatherMap API Key**

1. Go to: **[https://openweathermap.org/api](https://openweathermap.org/api)**
2. Create an account
3. Generate an API Key
4. Replace this line in your code:

```python
api_key = 'YOUR_API_KEY_HERE'
```

---

## ▶️ **How to Run the Application**

Run:

```
python main.py
```

You will see:

```
===========================================================
 🌤️  Weather App With AI Assistant - Main Menu 
===========================================================
 1. Enter a City Name to Search
 2. Set Bookmarks
  3. Show Bookmarks
 4. Delete Bookmarks
 5. Search History
 6. Clear Search History
 7. Daily Weather Forecast
 8. Your Personal AI Assistant 🤖
 9. Exit
===========================================================
```

Choose any option by entering a number.

---

## ⚙️ **How Weather Fetching Works**

### **Current Weather API**

```
https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric
```

### **7-Day Forecast API**

```
https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric
```

---

## 🛡️ **Error Handling Examples**

* Wrong city name
* API key errors
* Rate limits
* No internet
* Crashed or missing JSON files
* Unexpected failures

Your app continues running safely.

---

## 🗂️ **JSON Data Storage**

### **Bookmarks.json**

Stores all bookmarked cities.

### **Search_History.json**

Stores all search entries.

The app ensures:

* No duplicates
* File creation if missing
* Safe reading/writing

---

## 💡 **Future Improvements (Optional)**

* Add GUI using Tkinter / PyQt
* Convert into a Flask/Django web app
* Add colors to command-line output
* Auto-complete city names
* Add weather alerts
* Add unit tests

---

## ❤️ **Contributing**

Contributions, issues, and feature requests are welcome!
Feel free to fork this repository and submit pull requests.

---

## 📜 **License**

This project is open-source and available under the **MIT License**.

---

