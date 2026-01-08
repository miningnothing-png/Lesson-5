wallet = float(input("Enter the money in your wallet: "))
itemprice = float(input("Enter the amount that this item costs: "))
if wallet >= itemprice:
    print("Purchace Successful")
    print("Remaining money:", wallet - itemprice)
else:
    print("Purchase unsuccessful, insufficent amount")