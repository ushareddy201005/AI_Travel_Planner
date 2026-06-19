import pandas as pd

# Read Excel sheets
destinations = pd.read_excel(
    "../data/travel_data.xlsx",
    sheet_name="Destinations"
)

places = pd.read_excel(
    "../data/travel_data.xlsx",
    sheet_name="Places"
)

# Remove extra spaces
destinations.columns = destinations.columns.str.strip()
places.columns = places.columns.str.strip()


# Get recommended destinations
def get_recommendations(location_type):

    result = destinations[
        destinations["Type"].str.lower() == location_type.lower()
    ]

    return result[["Destination", "Min_budget"]]


# Get all places of a destination
def get_places(destination):

    selected_places = places[
        places["Destination"].str.lower() == destination.lower()
    ]

    return selected_places


# Create day-wise itinerary
def create_itinerary(destination, days):

    selected_places = get_places(destination)

    places_list = selected_places.to_dict(orient="records")

    days = int(days)

    itinerary = {}

    if len(places_list) == 0:
        return itinerary

    # Number of places per day
    places_per_day = (len(places_list) + days - 1) // days

    index = 0

    for day in range(1, days + 1):

        itinerary[day] = places_list[index:index + places_per_day]

        index += places_per_day

    return itinerary


# Terminal Version
if __name__ == "__main__":

    location_type = input("Enter Location Type: ").strip()

    result = get_recommendations(location_type)

    if result.empty:

        print("No destinations found.")

    else:

        print("\nRecommended Destinations:")
        print(result.to_string(index=False))

        destination = input("\nEnter Destination Name: ").strip()

        selected_places = get_places(destination)

        if selected_places.empty:

            print("No places found.")

        else:

            print("\nPlaces to Visit:\n")

            for _, row in selected_places.iterrows():

                print("Place :", row["Places to visit"])
                print("Entry Fee :", row["Entry Fee"])
                print("Best Time :", row["Best time"])
                print("-" * 30)