# **🔐 Crypto Tool — Modular Exponentiation & Diffie–Hellman Key Exchange**

A Python-based cryptography tool that demonstrates:

- **Modular Exponentiation** using the **Square & Multiply** algorithm  
- **Diffie–Hellman Key Exchange (DHKE)** with input validation, prime checking, and shared key generation  

The tool is fully **user-interactive**, prevents invalid inputs, and ensures correct cryptographic behavior.

---

## **📦 Features**
- User input validation  
- Prime number verification  
- Alpha (base) validation  
- Square-and-Multiply algorithm  
- Full Diffie–Hellman key exchange  
- Shared key verification  
- Clear error handling  

---

## **🧠 Algorithms Explained**

---

## **1️⃣ Modular Exponentiation (Square & Multiply)**

Efficiently computes:

\[
x^y \mod n
\]

The exponent is converted to **binary**.  
The algorithm then **squares** every step and **multiplies** only when the binary bit is 1.
### **📘 Visual**
Exponent (y) = 13 → binary = 1101

Process left to right:
1 → Square → Multiply
1 → Square → Multiply
0 → Square
1 → Square → Multiply

Fast, efficient, reduces computational cost!

yaml
Copy code

---

### **2️⃣ Diffie–Hellman Key Exchange (DHKE)**

Two users (Alice and Bob) agree on:

- Prime modulus **p**  
- Base **α** (must be 2…p−2)  

Each chooses a private key:

- Alice → a  
- Bob → b  

They compute public keys:

A = α^a mod p
B = α^b mod p

vbnet
Copy code

Then compute shared key:

K = B^a mod p = A^b mod p

markdown
Copy code

### **🔐 DHKE Visual Diagram**
lua
Copy code
    Public Network
-------------------------
   α, p (shared values)
-------------------------

 Alice (Private a)            Bob (Private b)
 -----------------            -----------------
   A = α^a mod p   --->      Receives A
                             Computes K = A^b mod p

   Receives B      <---      B = α^b mod p
   Computes K = B^a mod p
Shared Secret Key (same on both sides)

yaml
Copy code

---

## **📂 Project Structure**
crypto_tool.py
README.md

yaml
Copy code

---

## **📥 Requirements**

No external libraries needed — pure Python.  

Just ensure you have:

Python 3.x installed

yaml
Copy code

---

## **▶️ How to Run**

### **1️⃣ Save the file**
Save your script as:

dhke.py

yaml
Copy code
(or any name you prefer)

---

### **2️⃣ Open terminal**
Example:

cd C:\Users\akshi\Downloads\CC

yaml
Copy code

---

### **3️⃣ Run the program**
python dhke.py

yaml
Copy code

---

## **🖥 Program Menu**
When the program starts:

===== Crypto Tool =====

Modular Exponentiation (Square & Multiply)

Diffie-Hellman Key Exchange

Exit

yaml
Copy code

Choose an option to begin.

---

## **📘 Code Summary**

The program includes:

### **🔹 is_prime(n)**
Checks if input is a valid prime.

### **🔹 get_int_in_range()**
Validates numeric input within a range.

### **🔹 square_and_multiply()**
Efficient modular exponentiation.

### **🔹 run_modexp()**
User flow for modular exponentiation.

### **🔹 run_dhke()**
Full DHKE with:  
- Prime validation  
- Alpha validation  
- Public key generation  
- Shared secret derivation

### **🔹 menu()**
Main interface loop.

---

## **📸 Example Output**
--- Diffie-Hellman Key Exchange ---
Enter prime modulus p (2–10000): 23
Enter base (alpha) (2–21): 8
Enter Alice's private key a (1–1000): 19
Enter Bob's private key b (1–1000): 2

Alice's public key A = 4
Bob's public key B = 18

Alice computes shared key = 16
Bob computes shared key = 16

Shared secret key = 16

yaml
Copy code

---

## **📝 Full Code (for reference)**

(You already provided it — no need to include inside README unless you want a "Code" section.)

---

## **🎯 Conclusion**

This Crypto Tool provides a clean, interactive way to learn and test:

- Fast modular exponentiation  
- Secure shared-secret generation with Diffie–Hellman  
- Validation of primes, alpha, and user keys  

Perfect for cybersecurity coursework and cryptographic demonstrations.
