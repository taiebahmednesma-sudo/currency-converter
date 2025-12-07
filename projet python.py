from datetime import datetime
print("===================================") 
print("---- Currency Converter ---")
print("===================================")
print("Execution time:", datetime.now())

print("choose a currency:")
print("1. USD-> EUR")
print("2. EUR-> USD")
print("3. USD-> GBP")
print("4. USD-> JPY")
print("5. USD-> AUD")
print("6. USD-> CAD")
 
print("=====================================")
choice = input("enter choice (1, 2, 3, 4, 5, or 6): ")
amount = float(input("enter amount: "))

if choice == "1":
    rate =0.93   #USD to EUR
    print(amount * rate)

elif choice == "2":
    rate =1.08   #EUR to USD
    print(amount * rate)  

elif choice == "3":
    rate = 0.82  #USD to GBP
    print(amount * rate)

elif choice == "4":
    rate = 144.5  #USD to JPY
    print(amount * rate)

elif choice == "5":
    rate = 1.51  #USD to AUD
    print(amount * rate)

elif choice == "6":
    rate =1.136  #USD to CAD
    print(amount * rate)

else:
    print("invalid choice")   