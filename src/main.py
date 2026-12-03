#@author: Maryana Konyukova, Lucia Perez, Nu Kim Anh Ton
#Importing necessary libraries
import csv
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

def time_to_seconds(time_text: str) -> float: # Function to converts time "min:sec:ms" to seconds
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


# reshape X to 2D for sklearn
rating_2d = np.array(rating).reshape(-1, 1)
finish_time_array = np.array(finish_time)

#LinearRegression
linear_model = LinearRegression()
linear_model.fit(rating_2d, finish_time_array)
linear_slope = linear_model.coef_[0]
linear_intercept = linear_model.intercept_
linear_r2 = linear_model.score(rating_2d, finish_time_array)

print("Number of horses used:", len(rating))
print("Linear regression :")
print("  slope     =", round(linear_slope, 4), "seconds per rating point")
print("  intercept =", round(linear_intercept, 4), "seconds")
print("  R^2       =", round(linear_r2, 4))


#Polynomial regression features(degree=3)
degree = 3
poly = PolynomialFeatures(degree=degree)
rating_poly = poly.fit_transform(rating_2d)
poly_model = LinearRegression()
poly_model.fit(rating_poly, finish_time_array)
poly_r2 = poly_model.score(rating_poly, finish_time_array)

print("Polynomial regression (degree", degree, "):")
print("  R^2       =", round(poly_r2, 4))


#predictions so the curve is continuous
rating_line = np.linspace(min(rating), max(rating), 200).reshape(-1, 1)
linear_prediction = linear_model.predict(rating_line)
poly_prediction = poly_model.predict(poly.transform(rating_line))


# Scatter plot
plt.figure(figsize=(10, 6))
plt.scatter(rating, finish_time, alpha=0.5, s=15, color="gray")
plt.title("Scatter Plot: Horse Rating vs Finish Time (1400 m, Turf, Good)")
plt.xlabel("Horse rating")
plt.ylabel("Finish time (seconds)")
plt.grid(alpha=0.3)
plt.savefig("scatter_graph.png")
plt.show()


# Line plot
times_per_rating: dict[float, list[float]] = {}
for r, t in zip(rating, finish_time):
    if r not in times_per_rating:
        times_per_rating[r] = []
    times_per_rating[r].append(t)

sorted_ratings: list[float] = sorted(times_per_rating)
average_times: list[float] = []
for r in sorted_ratings:
    average_times.append(sum(times_per_rating[r]) / len(times_per_rating[r]))

plt.figure(figsize=(10, 6))
plt.plot(sorted_ratings, average_times, color="green", marker="o", markersize=3)
plt.title("Line Plot: Average Finish Time for Each Horse Rating")
plt.xlabel("Horse rating")
plt.ylabel("Average finish time (seconds)")
plt.grid(alpha=0.3)
plt.savefig("line_graph.png")
plt.show()


# Density plot (distribution of finish time)
plt.figure(figsize=(10, 6))
sns.kdeplot(finish_time, fill=True, color="purple")
plt.title("Density Plot: Distribution of Finish Times")
plt.xlabel("Finish time (seconds)")
plt.ylabel("Density")
plt.grid(alpha=0.3)
plt.savefig("density_graph.png")
plt.show()



# Graph to compare linear and polynomial regression
plt.figure(figsize=(10, 6))
plt.scatter(rating, finish_time, alpha=0.3, s=10, color="gray", label="Horses")
plt.plot(rating_line, linear_prediction, color="blue", linewidth=2,
         label=f"Linear regression (R² = {linear_r2:.3f})")
plt.plot(rating_line, poly_prediction, color="red", linewidth=2,
         label=f"Polynomial regression, degree {degree} (R² = {poly_r2:.3f})")
plt.title("Linear vs Polynomial Regression: Horse Rating vs Finish Time")
plt.xlabel("Horse rating")
plt.ylabel("Finish time (seconds)")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("regression_graph.png")
plt.show()
