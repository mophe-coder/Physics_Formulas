print("A -> Pressure = force / area")
print("B -> Density = mass / volume")
print("C -> Momentum = mass x velocity")
print("D -> Power = work / time")
print("E -> Gravitational Potential Energy = mass x acceleration due to gravity x height")

choice = input("Choose an option: ").upper()

if choice == "A":
    print("Formula 1: Pressure = force / area")
    force = float(input("Enter the force (N): "))
    area = float(input("Enter the area (m^2): "))
    Pressure = force / area
    print(f"{Pressure} N/m^2")

elif choice == "B":
    print("Formula 2: Density = mass / volume")
    mass = float(input("Enter the mass (kg): "))
    volume = float(input("Enter the volume (m^3): "))
    Density = mass / volume
    print(f"{Density} kg/m^3")

elif choice == "C":
    print("Formula 3: Momentum = mass x velocity")
    mass = float(input("Enter the mass (kg): "))
    velocity = float(input("Enter the velocity (m^2): "))
    Momentum = mass * velocity
    print(f"{Momentum} kg/m^3")

elif choice == "D":
    print("Formula 4: Power = work / time")
    work = float(input("Enter the work (J): "))
    time = float(input("Enter the time (s): "))
    Power = work / time
    print(f"{Power} kg/m^3")

elif choice == "E":
    print("Formula 5: Gravitational Potential Energy = mass x acceleration due to gravity x height")
    mass = float(input("Enter the mass (kg): "))
    acceleration_due_to_gravity = float(input("Enter the gravity (m/s^2): "))
    height = float(input("Enter the height (cm): "))
    Gravitational_potential_energy = mass * acceleration_due_to_gravity * height
    print(f"{Gravitational_potential_energy} (J)")


