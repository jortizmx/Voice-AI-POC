import requests

API_URL = "https://api.streamelements.com/kappa/v2/speech"
TEXT = "Hello, this our AI voice demo."
VOICE = "Brian"

def main():
    try:
        response = requests.get(API_URL, params={"voice": VOICE, "text": TEXT})
        response.raise_for_status()

        with open("output.wav", "wb") as f:
            f.write(response.content)

        print("Audio saved as output.wav")

    except Exception as e:
        print("Error generating audio:", e)

if __name__ == "__main__":
    main()
