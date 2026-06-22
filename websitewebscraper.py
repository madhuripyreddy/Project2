from flask import Flask, request, render_template_string
import requests #Imported required libraries

app = Flask(__name__) #Flask app creation
#Below is HTML template rendered by Flask
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Weather App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 700px;
            margin: 40px auto;
            text-align: center;
            background: #f4f4f4;
        }

        h1 {
            color: #333;
        }

        form {
            margin-bottom: 20px;
        }

        input {
            padding: 10px;
            width: 250px;
            font-size: 16px;
        }

        button {
            padding: 10px 15px;
            font-size: 16px;
            cursor: pointer;
        }

        .weather {
            background: white;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0px 2px 10px rgba(0,0,0,0.1);
        }

        .error {
            color: red;
        }
    </style>
</head>
<body>

<h1> Weather App</h1>

<form method="POST">
    <input type="text" name="city" placeholder="Enter city..." required>
    <button type="submit">Search</button>
</form>

{% if weather %}
<div class="weather">
    <h2>{{ city }}</h2>
    <p><strong>Temperature:</strong> {{ weather.temperature }}°C</p>
    <p><strong>Feels Like:</strong> {{ weather.feels_like }}°C</p>
    <p><strong>Conditions:</strong> {{ weather.description }}</p>
    <p><strong>Humidity:</strong> {{ weather.humidity }}%</p>
    <p><strong>Wind Speed:</strong> {{ weather.windspeed }} km/h</p>
</div>
{% endif %}

{% if error %}
<p class="error">{{ error }}</p>
{% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    weather = None # Variables weather, error, and city to pass to the template
    error = None
    city = ""

    if request.method == "POST": # if user submitted the form for extracting information for city of type
        city = request.form.get("city", "").strip() #removes whitespace and gets information for city below

        try: #try exception
            url = f"https://wttr.in/{city}?format=j1" #Build API url

            response = requests.get(                     #Sending request to weather API
                url,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=5
            )

            data = response.json() #Parse json response

            current = data["current_condition"][0] #picking the first element from the API url

            weather = { #weather dictionary for extracting weather info
                "temperature": current["temp_C"],
                "feels_like": current["FeelsLikeC"],
                "description": current["weatherDesc"][0]["value"],
                "humidity": current["humidity"],
                "windspeed": current["windspeedKmph"]
            }

        except Exception:
            error = "Weather data unavailable." #exception if city dos not exist

    return render_template_string(  # HTML template rendered with variables
        HTML,
        weather=weather,
        city=city,
        error=error
    )

if __name__ == "__main__": #Run Flask app
    app.run(debug=True)
