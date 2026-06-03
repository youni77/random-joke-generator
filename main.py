import os
import requests
from abc import ABC, abstractmethod


class JokeProvider(ABC):
    @abstractmethod
    def get_random_joke(self):
        pass


class OfficialJokeAPI(JokeProvider):
    def get_random_joke(self):
        try:
            response = requests.get(
                "https://official-joke-api.appspot.com/random_joke",
                timeout=5
            )
            response.raise_for_status()

            data = response.json()
            return f"{data['setup']} -> {data['punchline']}"

        except requests.RequestException:
            return "Failed to fetch joke from Official Joke API."


class NinjaJokeAPI(JokeProvider):
    def __init__(self, api_key):
        self.api_key = api_key

    def get_random_joke(self):
        try:
            response = requests.get(
                "https://api.api-ninjas.com/v1/jokes",
                headers={"X-Api-Key": self.api_key},
                timeout=5
            )
            response.raise_for_status()

            data = response.json()
            return data[0]["joke"]

        except requests.RequestException:
            return "Failed to fetch joke from API Ninjas."


class ChuckNorrisJokeAPI(JokeProvider):
    def __init__(self, api_key):
        self.api_key = api_key

    def get_random_joke(self):
        try:
            response = requests.get(
                "https://api.api-ninjas.com/v1/chucknorris",
                headers={"X-Api-Key": self.api_key},
                timeout=5
            )
            response.raise_for_status()

            data = response.json()
            return data["joke"]

        except requests.RequestException:
            return "Failed to fetch Chuck Norris joke."


def main():
    api_key = os.getenv("API_NINJAS_KEY")

    if not api_key:
        print("API_NINJAS_KEY environment variable not found.")
        return

    joke_providers = [
        OfficialJokeAPI(),
        NinjaJokeAPI(api_key),
        ChuckNorrisJokeAPI(api_key)
    ]

    print("=== Random Joke Generator ===\n")

    for index, provider in enumerate(joke_providers, start=1):
        print(f"Joke {index}:")
        print(provider.get_random_joke())
        print()


if __name__ == "__main__":
    main()