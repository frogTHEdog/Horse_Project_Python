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