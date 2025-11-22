import math

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    r = int(n**0.5)
    for i in range(3, r+1, 2):
        if n % i == 0:
            return False
    return True

def get_int_in_range(prompt, min_val, max_val):
    while True:
        value = input(prompt)
        if not value.isdigit():
            print("Invalid input! Please enter a numeric value.\n")
            continue
        value = int(value)
        if value < min_val or value > max_val:
            print(f"Value must be between {min_val} and {max_val}.\n")
            continue
        return value

def get_prime(prompt, min_val, max_val):
    while True:
        p = get_int_in_range(prompt, min_val, max_val)
        if not is_prime(p):
            print(f"{p} is not prime. Please enter a prime number.\n")
            continue
        return p

def get_alpha(prompt, p):
    while True:
        alpha = get_int_in_range(prompt, 2, p-1)
        if alpha >= p-1:
            print(f"Alpha must be between 2 and {p-2} (inclusive).\n")
            continue
        if math.gcd(alpha, p) != 1:
            print(f"alpha ({alpha}) must be coprime with p ({p}). Choose different alpha.\n")
            continue
        return alpha

def square_and_multiply(x, y, n):
    result = 1
    binary_exponent = bin(y)[2:]
    for bit in binary_exponent:
        result = (result * result) % n
        if bit == '1':
            result = (result * x) % n
    return result

def run_modexp():
    print("\n--- Modular Exponentiation (Square and Multiply) ---")
    x = get_int_in_range("Enter base x (1–10000): ", 1, 10000)
    y = get_int_in_range("Enter exponent y (1–10000): ", 1, 10000)
    n = get_int_in_range("Enter modulus n (2–10000): ", 2, 10000)
    output = square_and_multiply(x, y, n)
    print(f"\nResult: {x}^{y} mod {n} = {output}\n")

def run_dhke():
    print("\n--- Diffie-Hellman Key Exchange ---")
    # require a prime p
    p = get_prime("Enter prime modulus p (2–10000): ", 2, 10000)
    # alpha must be in 2..p-2 and coprime with p
    alpha = get_alpha(f"Enter base (alpha) (2–{p-2}): ", p)
    a = get_int_in_range("Enter Alice's private key a (1–1000): ", 1, 1000)
    b = get_int_in_range("Enter Bob's private key b (1–1000): ", 1, 1000)

    A = square_and_multiply(alpha, a, p)
    B = square_and_multiply(alpha, b, p)

    print(f"\nAlice's public key A = {A}")
    print(f"Bob's public key B = {B}")

    K_Alice = square_and_multiply(B, a, p)
    K_Bob   = square_and_multiply(A, b, p)

    print(f"\nAlice computes shared key = {K_Alice}")
    print(f"Bob computes shared key   = {K_Bob}")

    if K_Alice == K_Bob:
        print(f"\nShared secret key = {K_Alice}\n")
    else:
        print("\nError: Shared keys do not match!\n")

def menu():
    while True:
        print("\n===== Crypto Tool =====")
        print("1. Modular Exponentiation (Square & Multiply)")
        print("2. Diffie-Hellman Key Exchange")
        print("3. Exit")

        choice = input("\nEnter your choice (1/2/3): ")

        if choice == "1":
            run_modexp()
        elif choice == "2":
            run_dhke()
        elif choice == "3":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice! Please select 1, 2, or 3.\n")

if __name__ == "__main__":
    menu()
