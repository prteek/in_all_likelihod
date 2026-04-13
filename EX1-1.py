def read_planet_data(filepath='planet.dat'):
    """
    Reads planet data from a specified file, skipping the first 5 lines.

    Args:
        filepath (str): The path to the data file.

    Returns:
        tuple: A tuple containing lists for planet names, distance, diameter,
               mass, rotation, revolution, and moons.
    """
    names = []
    distances = []
    diameters = []
    masses = []
    rotations = []
    revolutions = []
    moons = []

    with open(filepath, 'r') as f:
        # Skip the first 5 lines
        for _ in range(5):
            next(f)
        
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 7: # Ensure there are enough parts
                names.append(parts[0])
                distances.append(float(parts[1]))
                diameters.append(float(parts[2]))
                masses.append(float(parts[3]))
                rotations.append(float(parts[4]))
                revolutions.append(float(parts[5]))
                moons.append(int(parts[6])) # Assuming moons are integers

    # Mimic the structure of x in the R script
    # The R script uses a list of lists, where the first element is a string (names)
    # and subsequent elements are numerical vectors.
    x = [names, distances, diameters, masses, rotations, revolutions, moons]
    return x

if __name__ == '__main__':
    # Example usage:
    x_data = read_planet_data()
    print("Planet Data (x):")
    print(f"Names: {x_data[0]}")
    print(f"Distances: {x_data[1]}")
    print(f"Diameters: {x_data[2]}")
    print(f"Masses: {x_data[3]}")
    print(f"Rotations: {x_data[4]}")
    print(f"Revolutions: {x_data[5]}")
    print(f"Moons: {x_data[6]}")
