#data fetch

import requests
import json

def fetch_user_data():
    url = "https://randomuser.me/api/"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            user = data["results"][0]

            name = user["name"]
            location = user["location"]

            user_info = {
                "Full Name": f"{name['title']} {name['first']} {name['last']}",
                "Gender": user["gender"],
                "Email": user["email"],
                "Country": location["country"],
                "City": location["city"]
            }

            for key, value in user_info.items():
                print(f"{key}: {value}")

            with open("user_data.json", "w") as file:
                json.dump(user_info, file, indent=4)

            print("Data saved in user_data.json")

        else:
            print("Failed to fetch data:", response.status_code)

    except requests.exceptions.RequestException as e:
        print("Error occurred:", e)


fetch_user_data()
