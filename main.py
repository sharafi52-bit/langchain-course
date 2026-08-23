import os

from dotenv import load_dotenv

load_dotenv()


def main():
    print("Hello, From langchain course!")
    print(os.getenv("ollama_api_key"))


if __name__ == "__main__":
    main()
