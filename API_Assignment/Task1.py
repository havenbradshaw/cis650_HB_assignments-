import requests

def get_dog_fact():
    url = "https://dogapi.dog/api/v2/facts?limit=1"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        return data["data"][0]["attributes"]["body"]
    
    except (requests.RequestException, ValueError) as e:
        return "Could not fetch a fact right now."
    
    except (KeyError, IndexError, TypeError):
        return "No fact found."

if __name__ == "__main__":
    while True:
        choice = input("Press Enter for a dog fact, or 'q' to quit: ").strip().lower()
        if choice == "q":
            break
        print(get_dog_fact())
        print()