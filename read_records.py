rows=[]
try:
    with open("snacks.txt","r") as file:
        for line in file:
            parts=line.strip().split(",")
            try:
                name,snack,amount_text=parts
                amount=int(amount_text)
            except ValueError:
                continue
            rows.append([name,snack,amount])
except FileNotFoundError:
    print("File not found.")
else:
    sold={}
    kinds={}
    for name,snack,amount in rows:
        sold[name]=amount
        if snack not in kinds:
            kinds[snack]=[]
        kinds[snack].append(name)
    print(len(rows))
    print("Sold:",sold)
    print("Kinds:",kinds)
    print(len(kinds.get("chips",[])))
    with open("big.txt","w") as file:
        for name,snack,amount in rows:
            if amount>=3:
                file.write(name+"\n")