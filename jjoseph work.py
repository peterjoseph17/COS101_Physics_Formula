# Physics Formula Calculator
# COS 101 Assignment

def speed():
    print("\nFormula: Speed = Distance / Time")
    d = float(input("Enter Distance (meters): "))
    t = float(input("Enter Time (seconds): "))
    if t == 0:
        print("Time cannot be zero!")
    else:
        print("Speed =", d / t, "m/s")

def force():
    print("\nFormula: Force = Mass × Acceleration")
    m = float(input("Enter Mass (kg): "))
    a = float(input("Enter Acceleration (m/s²): "))
    print("Force =", m * a, "N")

def pressure():
    print("\nFormula: Pressure = Force / Area")
    f = float(input("Enter Force (N): "))
    A = float(input("Enter Area (m²): "))
    if A == 0:
        print("Area cannot be zero!")
    else:
        print("Pressure =", f / A, "Pa")

def kinetic_energy():
    print("\nFormula: Kinetic Energy = 1/2 × m × v²")
    m = float(input("Enter Mass (kg): "))
    v = float(input("Enter Velocity (m/s): "))
    print("Kinetic Energy =", 0.5 * m * (v ** 2), "J")

def ohms_law():
    print("\nFormula: V = I × R")
    I = float(input("Enter Current (A): "))
    R = float(input("Enter Resistance (Ω): "))
    print("Voltage =", I * R, "V")

# Main Program Loop
while True:
    print("\n--- PHYSICS FORMULA CALCULATOR ---")
    print("1. Speed")
    print("2. Force")
    print("3. Pressure")
    print("4. Kinetic Energy")
    print("5. Ohm's Law (Voltage)")
    print("6. Exit")

    choice = input("Choose a formula (1-6): ")

    if choice == "1":
        speed()
    elif choice == "2":
        force()
    elif choice == "3":
        pressure()
    elif choice == "4":
        kinetic_energy()
    elif choice == "5":
        ohms_law()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Please pick between 1–6.")