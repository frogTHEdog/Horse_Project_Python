import csv

def time_to_seconds(time_text: str) -> float: # converts time "min:sec:ms" to seconds
    minutes, seconds, miliseconds = time_text.split(":") # splits the time into 'min', 'sec', 'ms'
    return int(minutes) * 60 + int(seconds) + int(miliseconds) / 10 ** len(miliseconds) 
    # returns sum of converted minutes into s by *60, + seconds, + divided ms by the amount of characters it has
    # ex: 90ms turns into 0.90s, and 9ms into 0.9s

rating: list[float] = []
finish_time: list[float] = []
with open(f"../data/performance.csv", newline="", encoding="utf-8") as file:
    for performance in csv.DictReader(file): #csv.DictReader allows to read columns by names, not indexes
        rating_text = performance["rating"].strip() # strip removes blank spaces
        time_text = performance["finish_time"].strip()
        if ( # adds the stripped data only if
            performance["distance"].strip() == "1400"   # the distance is 1400
            and performance["track"].strip() == "Turf"  # the track is turf
            and rating_text                             # rating exists
            and time_text                               # finish time exists
            and float(rating_text) > 0                  # rating is not 0
            and performance["going"].strip() == "G"     # the going (track condition) is good (G)
        ):
            rating.append(float(rating_text)) # if conditions are met, adds the float of the rating to the list
            finish_time.append(time_to_seconds(time_text)) # and converts the time and adds it to the list

        
import numpy as np                                         # numpy: lets us do math on whole lists at once
import matplotlib.pyplot as plt                            # matplotlib: scatter and line plots
import seaborn as sns                                      # seaborn: density plot (kdeplot)
from sklearn.linear_model import LinearRegression          # finds the best straight line
from sklearn.preprocessing import PolynomialFeatures

# ---------- regressions step 1: reshape X to 2D for sklearn ----------
rating_2d = np.array(rating).reshape(-1, 1)    # sklearn needs X as a column: [60, 72] -> [[60], [72]]
finish_time_array = np.array(finish_time)      # y can stay a normal 1D list, just turned into an array

# ---------- regressions step 2: LinearRegression, record slope, R^2, intercept ----------
linear_model = LinearRegression()                              # creates the straight-line model
linear_model.fit(rating_2d, finish_time_array)                 # finds the best line through the points
linear_slope = linear_model.coef_[0]                           # slope: how many seconds change per 1 rating point
linear_intercept = linear_model.intercept_                     # intercept: where the line crosses rating = 0
linear_r2 = linear_model.score(rating_2d, finish_time_array)   # R^2: 0 = no relationship, 1 = perfect relationship

print("Number of horses used:", len(rating))
print("LINEAR REGRESSION")
print("  slope     =", round(linear_slope, 4), "seconds per rating point")
print("  intercept =", round(linear_intercept, 4), "seconds")
print("  R^2       =", round(linear_r2, 4))

# ---------- regressions step 3: PolynomialFeatures(degree=3) + another LinearRegression on top ----------
degree = 3                                                     # try 2 if 3 looks weird
poly = PolynomialFeatures(degree=degree)                       # will turn each rating x into [1, x, x^2, x^3]
rating_poly = poly.fit_transform(rating_2d)                    # the new table with the powers of rating
poly_model = LinearRegression()                                # second LinearRegression, on top of the powers
poly_model.fit(rating_poly, finish_time_array)                 # finds the best number in front of x, x^2, x^3
poly_r2 = poly_model.score(rating_poly, finish_time_array)     # R^2 of the curve

print("POLYNOMIAL REGRESSION (degree", degree, ")")
print("  R^2       =", round(poly_r2, 4))
