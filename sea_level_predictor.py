import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")
    


    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')



    # Create first line of best fit
    # Perform linear regression
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create x values from the first year to 2050
    years_all = list(range(df['Year'].min(), 2051))
    # Predict y values
    line_all = [slope * year + intercept for year in years_all]

    # Plot line
    plt.plot(years_all, line_all, 'r', label='Fit: All data')



    # Create second line of best fit
    # Filter data from 2000
    df_recent = df[df['Year'] >= 2000]

    # Regression
    slope2, intercept2, r_value2, p_value2, std_err2 = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])

    # X values from 2000 to 2050
    years_recent = list(range(2000, 2051))
    line_recent = [slope2 * year + intercept2 for year in years_recent]

    # Plot line
    plt.plot(years_recent, line_recent, 'g', label='Fit: 2000 onward')



    # Add labels and title
    plt.legend()
    plt.savefig('sea_level_plot.png')  # Save figure
    plt.show()                          # Display figure


    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()