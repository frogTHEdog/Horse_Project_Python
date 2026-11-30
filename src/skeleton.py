"""
the skeleton:

functions:
    data sort:
        1. pull info from both of the files and assign to variables:
            a. horse ID and age from horses.csv
            b. horse ID and finish time from performance.csv 
        2. do try: except for missing values in the variables
        3. convert the time to seconds if its in minutes, check that finish time is only taken from
        the same distance, and same discipline. remove outliers
        4. reshape X to 2D for sklearn 

    regressions:
        1. do LinearRegression(), record slope, R^2, intercept
        2. do PolynomialFeatures(degree=...), then put another LinearRegression() on top
        try degree 2, but optimally 3
        3. for 2. generate predictions so the curve is continuous 

graph:
    1. linear regression (sklearn.linear_model.LinearRegression)
    2. polynomial regression, together with 1. (sklearn.preprocessing.PolynomialFeatures)
    3. plots: scatter (Matplotlib), line (Matplotlib), density (seaborn.kdeplot())

imp stuff:
    1. always add comments
    2. confirm your stuff with the group
    3. functions are outside of the main
"""