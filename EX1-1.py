#%%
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
    #%%
    import numpy as np
    import pandas as pd
    from plotnine import ggplot, aes, geom_point, geom_line, labs, scale_y_log10, theme_minimal, element_text, theme

    # Example usage:
    x_data = read_planet_data()

    # Take the second element of the list (distances) and normalise by third entry in distance list (Earth)
    distances = x_data[1]
    normalized_distances = np.array([d / distances[2] for d in distances]) * 10

    # Create an order vector 0:8
    order = np.array([-1, 0, 1, 2, 4, 5, 6, 7, 8])
    model = np.append([4], 4 + 3 * 2 ** order[1:])

    # Prepare data for plotnine
    plot_data = pd.DataFrame({
        'Planet Order': order,
        'Normalized Distance': normalized_distances,
        'Model': model,
        'Planet Name': x_data[0]
    })

    # Plot order against normalised distance using a line plot with points in plotnine
    # add legend to identify data and model lines, ai!
    plot = (
        ggplot(plot_data, aes(x='Planet Order', y='Normalized Distance'))
        + geom_point(aes(color="'Planets'"), size=3, fill='blue')
        + geom_line(aes(y='Model', color="'Model'"), linetype='dashed')
        + geom_line(aes(color="'Normalized Distance'"), linetype='dotted') # Added a label for the normalized distance line
        + labs(
            title='Normalized Distances of Planets vs. Model',
            y='Normalized Distance (relative to Earth)',
            x='Planet Order'
        )
        + scale_y_log10()
        + theme_minimal()
        + theme(axis_text_x=element_text(angle=45, hjust=1))
    )
    plot
    #%%
