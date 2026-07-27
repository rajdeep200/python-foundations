def greet(name: str, exp: float) -> str:
    return (
        f"Hello! {name}"
        f"You have {exp} years of experience."
    )


def main() -> None:
    name = input("Enter your name: ")
    exp = float(input("Enter your years of experience: "))
    message = greet(name, exp)
    print(message)

if __name__ == "__main__":
    main()