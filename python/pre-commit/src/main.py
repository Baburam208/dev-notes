def greet(name: str):
    print(f"hello, {name}")
    print("nice to meet you, dude.")


def main():
    for name in "Janu", "Sonu", "Lala":
        greet(name)


if __name__ == "__main__":
    main()
