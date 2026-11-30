"""
the skeleton:

functions: 
    data sort: -> Maryana
        1. pull info from both of the files and assign to variables:
            a. horse ID and age from horses.csv
            b. horse ID and finish time from performance.csv 
        2. do try: except for missing values in the variables
        3. convert the time to seconds if its in minutes, check that finish time is only taken from
        the same distance, and same discipline. remove outliers
        

    regressions: -> Lucia
        1. reshape X to 2D for sklearn 
        2. do LinearRegression(), record slope, R^2, intercept
        3. do PolynomialFeatures(degree=...), then put another LinearRegression() on top
        try degree 2, but optimally 3
        4. for 2. generate predictions so the curve is continuous 

graph: -> Lucia
    1. linear regression (sklearn.linear_model.LinearRegression)
    2. polynomial regression, together with 1. (sklearn.preprocessing.PolynomialFeatures)
    3. plots: scatter (Matplotlib), line (Matplotlib), density (seaborn.kdeplot())

structure: -> Anh
    1. bring all the functions outside of the main, call them in main in appropriate order
    2. names make sense
    3. comments are well spaced and make sense

imp stuff:
    1. always add comments
    2. confirm your stuff with the group
"""