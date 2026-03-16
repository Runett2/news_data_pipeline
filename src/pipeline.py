from collect_news import main as collect_main
from load_news import main as load_main

def main():
    print("Starting news pipeline...")

    collect_main()
    load_main()

    print("Completed")


if __name__ == "__main__":
    main()