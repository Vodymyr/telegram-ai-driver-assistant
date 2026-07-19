from app.core.config import PHONE
from app.telegram.client import client


def main():
    print("Connecting to Telegram...")

    client.start(phone=PHONE)

    print("Connected successfully!")


if __name__ == "__main__":
    main()