def main():
    rows = []
    sold = {}
    kinds = {}

    try:
        with open("snacks.txt", "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = [p.strip() for p in line.split(",")]
                if len(parts) != 3:
                    continue
                name, snack, qty_str = parts
                try:
                    amount = int(qty_str)
                except ValueError:
                    continue

                rows.append((name, snack, amount))
                sold[name] = sold.get(name, 0) + amount
                if snack not in kinds:
                    kinds[snack] = []
                kinds[snack].append(name)
    except FileNotFoundError:
        print("File not found.")
        return

    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds.get("chips", [])))

    with open("big.txt", "w") as out_file:
        for name, _, amount in rows:
            if amount >= 3:
                out_file.write(name + "\n")


if __name__ == "__main__":
    main()
