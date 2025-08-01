def simple_interest(p, r, t):
    return (p * r * t) / 100

def compound_interest(p, r, t, n):
    amount = p * (1 + r / (100 * n)) ** (n * t)
    return amount - p

print("Welcome to the Interest Calculator")
print("1. Simple Interest")
print("2. Compound Interest")

choice = input("Choose option (1 or 2): ")

if choice == "1":
    p = float(input("Enter Principal Amount: "))
    r = float(input("Enter Annual Interest Rate (%): "))
    t = float(input("Enter Time in Years: "))

    si = simple_interest(p, r, t)
    print(f"\nSimple Interest: ₹{si:.2f}")
    print(f"Total Amount: ₹{p + si:.2f}")

elif choice == "2":
    p = float(input("Enter Principal Amount: "))
    r = float(input("Enter Annual Interest Rate (%): "))
    t = float(input("Enter Time in Years: "))
    n = int(input("Enter number of times interest applied per year (e.g., 1, 2, 4): "))

    ci = compound_interest(p, r, t, n)
    print(f"\nCompound Interest: ₹{ci:.2f}")
    print(f"Total Amount: ₹{p + ci:.2f}")

else:
    print("Invalid choice! Please select 1 or 2.")
