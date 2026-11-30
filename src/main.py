import csv

def time_to_seconds(time_text: str) -> float: # converts time "min:sec:ms" to seconds
    minutes, seconds, miliseconds = time_text.split(":") # splits the time into 'min', 'sec', 'ms'
    return int(minutes) * 60 + int(seconds) + int(miliseconds) / 10 ** len(miliseconds) 
    # returns sum of converted minutes into s by *60, + seconds, + divided ms by the amount of characters it has
    # ex: 90ms turns into 0.90s, and 9ms into 0.9s

'''Find the most recent race (performance.csv has mutiple races per horse_id), asign it to the horse'''

latest_performance: dict[str, tuple[str, str]] = {} # creates a dictionary where two variables are stored as one: race date, and finish time (both strings for now)
with open(f"data/performance.csv", newline="", encoding="utf-8") as file:
    for performance in csv.DictReader(file): #csv.DictReader allows to read columns by names, not indexes
        matching_horse_id = performance["horse_id"].strip() # strip removes blank spaces 
        race_date = performance["race_date"].strip()
        if (  # we need for distance to be 1400 and track to be turf. horse_id, race_date and finish_time must not be empty
            matching_horse_id
            and performance["distance"].strip() == "1400"
            and performance["track"].strip() == "Turf"
            and performance["finish_time"].strip()
            and race_date
        ):
            current_performance = latest_performance.get(matching_horse_id) # look up the latest race we've stored so far for this horse (if any)
            if current_performance is None or race_date > current_performance[0]: # store this race if its the first one or the newest
                latest_performance[matching_horse_id] = (
                    race_date,
                    performance["finish_time"].strip(),
                )

'''Match the selected horses to their age and build the variable lists'''

horse_id: list[str] = [] # make lists for the variables, the position i describes the same horse
horse_age: list[int] = []
finish_time: list[float] = []
selected_horse_ids: set[str] = set() # a list only used to check for duplicate ids


with open(f"data/horses.csv", newline="", encoding="utf-8") as file:
    for horse in csv.DictReader(file):
        matching_horse_id = horse["horse_id"].strip()
        age = horse["age"].strip()
        if ( # filter the horses
            not matching_horse_id                           # if there is no id
            or not age                                      # if there is no age
            or matching_horse_id not in latest_performance  # if the needed horse id does not have the latest race
            or matching_horse_id in selected_horse_ids      # if the horse id is not matching with the performance.csv
        ):
            continue                                        # skips those

        selected_horse_ids.add(matching_horse_id) # verifys whether there is a duplicate horse

        horse_id.append(matching_horse_id)              # add the horse id to the horse.csv list
        horse_age.append(int(age))                      # add the horse age to the list
        finish_time.append(time_to_seconds(latest_performance[matching_horse_id][1])) # utilises the function time_to_seconds to convert selected finish times
        if len(horse_id) == 100:                        # allows for only max 100 points to be selected
            break

