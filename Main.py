
import json
import os

DATABASE = "offers.json"


def load_offers():
    if os.path.exists(DATABASE):
        with open(DATABASE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_offers(offers):
    with open(DATABASE, "w", encoding="utf-8") as file:
        json.dump(offers, file, indent=4, ensure_ascii=False)


def calculate_profit(buy_price, market_value):
    return market_value - buy_price


def add_offer(offers):
    print("\n--- Neues Angebot hinzufügen ---")

    name = input("Produktname: ")

    try:
        buy_price = float(input("Kaufpreis (€): ").replace(",", "."))
        market_value = float(input("Geschätzter Marktwert (€): ").replace(",", "."))

        if buy_price < 0 or market_value < 0:
            print("Preise dürfen nicht negativ sein.")
            return

    except ValueError:
        print("Bitte gültige Preise eingeben.")
        return

    profit = calculate_profit(buy_price, market_value)

    offer = {
        "name": name,
        "buy_price": buy_price,
        "market_value": market_value,
        "profit": profit
    }

    offers.append(offer)
    save_offers(offers)

    print(f"\nAngebot gespeichert!")
    print(f"Möglicher Gewinn: {profit:.2f} €")


def show_offers(offers):
    print("\n--- Deine Angebote ---")

    if not offers:
        print("Noch keine Angebote vorhanden.")
        return

    sorted_offers = sorted(
        offers,
        key=lambda offer: offer["profit"],
        reverse=True
    )

    for offer in sorted_offers:
        print(f"\nProdukt: {offer['name']}")
        print(f"Kaufpreis: {offer['buy_price']:.2f} €")
        print(f"Marktwert: {offer['market_value']:.2f} €")
        print(f"Möglicher Gewinn: {offer['profit']:.2f} €")


def main():
    offers = load_offers()

    while True:
        print("\n==========================")
        print("      AI DEAL FINDER")
        print("==========================")
        print("1. Angebot hinzufügen")
        print("2. Angebote anzeigen")
        print("3. Beenden")

        choice = input("\nAuswahl: ")

        if choice == "1":
            add_offer(offers)
            offers = load_offers()

        elif choice == "2":
            show_offers(offers)

        elif choice == "3":
            print("Programm beendet.")
            break

        else:
            print("Ungültige Auswahl.")


if __name__ == "__main__":
    main()
