import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier

# Page Settings
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="🌍",
    layout="wide"
)

# Load Excel Sheets
sheet1 = pd.read_excel("travel_data.xlsx", sheet_name="Destinations")
sheet2 = pd.read_excel("travel_data.xlsx", sheet_name="Places")
sheet3 = pd.read_excel("travel_data.xlsx", sheet_name="Expenses")
sheet4 = pd.read_excel("travel_data.xlsx", sheet_name="Hotels")
sheet5 = pd.read_excel("travel_data.xlsx", sheet_name="Weather")
sheet6 = pd.read_excel("travel_data.xlsx", sheet_name="TravelRoutes")
train_df = pd.read_excel("travel_data.xlsx", sheet_name="TrainInfo")
flight_df = pd.read_excel("travel_data.xlsx", sheet_name="FlightInfo")
# ======================================
# Machine Learning Model (KNN)
# ======================================

ml_data = sheet1.copy()

type_encoder = LabelEncoder()
state_encoder = LabelEncoder()
destination_encoder = LabelEncoder()

ml_data["Type"] = type_encoder.fit_transform(ml_data["Type"])
ml_data["State"] = state_encoder.fit_transform(ml_data["State"])
ml_data["Destination"] = destination_encoder.fit_transform(
    ml_data["Destination"]
)

from sklearn.preprocessing import StandardScaler

X = ml_data[["Type", "State", "Min_budget"]]
y = ml_data["Destination"]

# Scale the features
scaler = StandardScaler()
X = scaler.fit_transform(X)

# Train KNN model
knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X, y)
# Title
st.title("🌍 AI Travel Planner")

# Sidebar
st.sidebar.header("Trip Details")

from_place = st.sidebar.text_input(
    "From",
    value="Rajahmundry"
)

trip_type = st.sidebar.selectbox(
    "Select Type",
    sheet1["Type"].unique()
)

budget = st.sidebar.number_input(
    "Budget",
    min_value=1000,
    value=20000
)

days = st.sidebar.number_input(
    "Days",
    min_value=1,
    value=5
)

# Filter Destinations
# User Filtering
filtered = sheet1[
    (sheet1["Type"] == trip_type)
    &
    (sheet1["Min_budget"] <= budget)
]

# AI Recommendation using KNN
if not filtered.empty:

    first_state = filtered.iloc[0]["State"]

    encoded_type = type_encoder.transform([trip_type])[0]
    encoded_state = state_encoder.transform([first_state])[0]

    sample = scaler.transform(
        [[encoded_type, encoded_state, budget]]
    )

    prediction = knn.predict(sample)

    predicted_destination = destination_encoder.inverse_transform(
        prediction
    )[0]

    prob = knn.predict_proba(sample)
    confidence = max(prob[0]) * 100

    st.success(
        f"🤖 AI Recommended Destination (KNN): {predicted_destination}"
    )

    st.info(f"🎯 Prediction Confidence: {confidence:.2f}%")

# Recommended Destinations
st.subheader("🎯 Recommended Destinations")

st.dataframe(
    filtered[
        ["Destination", "State", "Min_budget"]
    ],
    use_container_width=True
)

# Destination Selection
st.subheader("📍 Select Destination")

destination = st.selectbox(
    "Choose Destination",
    filtered["Destination"]
)

st.success(f"✅ You Selected: {destination}")
destination_station = {

    "Araku Valley": "VSKP",
    "Lambasingi": "VSKP",

    "Ooty": "MTP",
    "Munnar": "ERS",
    "Coorg": "MYS",

    "Manali": "NDLS",
    "Shimla": "KLK",
    "Darjeeling": "NJP",
    "Nainital": "KGM",
    "Mussoorie": "DDN",
    "Kodaikanal": "KQN",
    "Yercaud": "SA",
    "Matheran": "NER",

    "Goa": "MAO",
    "Varkala": "VAK",
    "Alleppey": "ALLP",
    "Puri": "PURI",
    "Digha": "HWH",
    "Udupi": "UD",
    "Tarkarli": "MAO",

    "Tirumala": "TPTY",
    "Srikalahasti": "KHT",
    "Yadadri": "SC",
    "Palani": "PLNI",
    "Kedarnath": "HW",
    "Badrinath": "HW",
    "Somnath": "SMNH",

    "Delhi": "NDLS",
    "Jaisalmer": "JSM",
    "Ajanta": "AWB",
    "Ellora": "AWB",
    "Amritsar": "ASR",
    "Khajuraho": "KURJ",
    "Fatehpur Sikri": "AGC",

    "Jim Corbett": "RMR",
    "Ranthambore": "SWM",
    "Bandipur": "MYS",
    "Kaziranga": "GHY",

    "Rishikesh": "HW",
    "Leh Ladakh": "NDLS",
    "Bir Billing": "PTK",
    "Spiti Valley": "KLK"
}
destination_airport = {
    "Araku Valley": "VTZ",
    "Lambasingi": "VTZ",
    "Ooty": "CJB",
    "Munnar": "COK",
    "Coorg": "IXE",
    "Manali": "IXC",
    "Shimla": "IXC",
    "Darjeeling": "IXB",
    "Nainital": "PGH",
    "Mussoorie": "DED",
    "Goa": "GOI",
    "Varkala": "TRV",
    "Alleppey": "COK",
    "Puri": "BBI",
    "Amritsar": "ATQ",
    "Delhi": "DEL",
    "Leh Ladakh": "IXL",
    "Kaziranga": "GAU",
    "Tirumala": "TIR",
    "Srikalahasti": "TIR",
    "Yadadri": "HYD"
}

import os

st.subheader("📸 Destination Gallery")

col1, col2 = st.columns(2)

for i in range(1, 5):
    image_path = f"images/{destination}{i}.jpg"

    if os.path.exists(image_path):
        if i % 2 == 1:
            with col1:
                st.image(image_path, use_container_width=True)
        else:
            with col2:
                st.image(image_path, use_container_width=True)
               # =========================
# Travel Route Section
# =========================

route_data = sheet6[sheet6["Destination"] == destination]

if not route_data.empty:

    main_hub = str(route_data.iloc[0]["MainHub"]).strip()
    sub_hub = str(route_data.iloc[0]["SubHub"]).strip()

    if sub_hub.lower() == "nan":
        sub_hub = ""

    city_to_station = {
        "Rajahmundry": "RJY",
        "Vishakapatnam": "VSKP",
        "Visakhapatnam": "VSKP",
        "Vijayawada": "BZA",
        "Hyderabad": "SC",
        "Chennai": "MAS",
        "Bengaluru": "SBC",
        "Delhi": "NDLS"
    }

    station_display = {
        "RJY": "Rajahmundry (RJY)",
        "VSKP": "Visakhapatnam (VSKP)",
        "ARK": "Araku (ARK)",
        "BZA": "Vijayawada (BZA)",
        "SC": "Hyderabad (SC)",
        "MAS": "Chennai (MAS)",
        "SBC": "Bengaluru (SBC)",
        "NDLS": "Delhi (NDLS)",
        "KLK": "Kalka (KLK)",
        "MTP": "Mettupalayam (MTP)",
        "ERS": "Kochi (ERS)",
        "MYS": "Mysuru (MYS)",
        "NJP": "New Jalpaiguri (NJP)",
        "KGM": "Kathgodam (KGM)",
        "DDN": "Dehradun (DDN)",
        "KQN": "Kodaikanal Road (KQN)",
        "NER": "Neral (NER)",
        "MAO": "Madgaon (MAO)",
        "VAK": "Varkala (VAK)",
        "ALLP": "Alappuzha (ALLP)",
        "PURI": "Puri (PURI)"
    }

    from_code = city_to_station.get(from_place, "")

    if from_code.upper() == main_hub.upper():

        route = main_hub

        if sub_hub != "":
            route += f" → {sub_hub}"

        route += f" → {destination}"

    else:

        route = f"{from_place} → {main_hub}"

        if sub_hub != "":
            route += f" → {sub_hub}"

        route += f" → {destination}"

    route_display = route

    for code, name in station_display.items():
        route_display = route_display.replace(code, name)

    st.subheader("🗺️ Travel Routes")
    st.info(route_display)
st.subheader("📝 About Destination")

descriptions = {

"Araku Valley":"Araku Valley is famous for coffee plantations, waterfalls and beautiful hill views.",
"Lambasingi":"Lambasingi is known as the Kashmir of Andhra Pradesh and is famous for its cool climate.",
"Ooty":"Ooty is the Queen of Hill Stations known for lakes, gardens and pleasant weather.",
"Munnar":"Munnar is famous for tea plantations, mountains and misty landscapes.",
"Coorg":"Coorg is known for coffee estates, waterfalls and green forests.",

"Manali":"Manali is a popular hill station famous for snow, adventure sports and valleys.",
"Shimla":"Shimla is known for colonial architecture and pleasant weather.",
"Darjeeling":"Darjeeling is famous for tea gardens and Himalayan views.",
"Nainital":"Nainital is known for its beautiful lake and hills.",
"Mussoorie":"Mussoorie is called the Queen of Hills and offers scenic mountain views.",
"Kodaikanal":"Kodaikanal is famous for lakes, waterfalls and cool weather.",
"Yercaud":"Yercaud is a peaceful hill station known for coffee plantations.",
"Matheran":"Matheran is India's smallest hill station and is vehicle-free.",

"Goa":"Goa is famous for beaches, nightlife and water sports.",
"Varkala":"Varkala is known for cliffs, beaches and temples.",
"Alleppey":"Alleppey is famous for houseboats and backwaters.",
"Puri":"Puri is known for Jagannath Temple and beautiful beaches.",
"Digha":"Digha is a popular beach destination in West Bengal.",
"Udupi":"Udupi is famous for beaches, temples and delicious cuisine.",
"Tarkarli":"Tarkarli is known for scuba diving and clear waters.",

"Tirumala":"Tirumala is one of the most visited pilgrimage destinations in India.",
"Srikalahasti":"Srikalahasti is famous for the Vayu Lingam temple.",
"Yadadri":"Yadadri is a renowned temple destination in Telangana.",
"Palani":"Palani is one of the important Murugan temples in Tamil Nadu.",
"Kedarnath":"Kedarnath is a sacred Himalayan temple dedicated to Lord Shiva.",
"Badrinath":"Badrinath is one of the Char Dham pilgrimage sites.",
"Somnath":"Somnath Temple is one of the twelve Jyotirlingas.",

"Delhi":"Delhi is famous for historical monuments and cultural heritage.",
"Jaisalmer":"Jaisalmer is known as the Golden City of Rajasthan.",
"Ajanta":"Ajanta Caves are UNESCO World Heritage Buddhist cave monuments.",
"Ellora":"Ellora Caves are famous for rock-cut temples and monasteries.",
"Amritsar":"Amritsar is home to the Golden Temple.",
"Khajuraho":"Khajuraho is famous for its ancient temple sculptures.",
"Fatehpur Sikri":"Fatehpur Sikri was the historic capital of Mughal Emperor Akbar.",

"Jim Corbett":"Jim Corbett National Park is famous for Bengal tigers.",
"Ranthambore":"Ranthambore is one of India's best tiger reserves.",
"Bandipur":"Bandipur is known for wildlife safaris and forests.",
"Kaziranga":"Kaziranga National Park is famous for one-horned rhinoceroses.",

"Rishikesh":"Rishikesh is famous for river rafting, yoga and spirituality.",
"Leh Ladakh":"Leh Ladakh is known for high mountains, monasteries and bike trips.",
"Bir Billing":"Bir Billing is India's top paragliding destination.",
"Spiti Valley":"Spiti Valley is famous for rugged mountains and monasteries."
}

if destination in descriptions:
    st.info(descriptions[destination])

# Places To Visit
st.subheader("🏞️ Places To Visit")

places = sheet2[
    sheet2["Destination"] == destination
]

st.dataframe(
    places,
    use_container_width=True
)
st.subheader("📅 Suggested Itinerary")

place_names = places["Places to visit"].tolist()

places_per_day = max(
    1,
    len(place_names) // days
)

for day in range(days):

    st.write(f"### Day {day+1}")

    start = day * places_per_day

    if day == days - 1:
        day_places = place_names[start:]
    else:
        day_places = place_names[
            start:start+places_per_day
        ]

    for p in day_places:
        st.write("✅", p)
# 🌦 Weather Information
st.subheader("🌦 Weather Information")

weather_data = sheet5[
    sheet5["Destination"] == destination
]

if not weather_data.empty:

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "🌡️ Temperature",
            f"{weather_data.iloc[0]['Temperature']}°C"
        )

    with col2:
        st.metric(
            "💧 Humidity",
            f"{weather_data.iloc[0]['Humidity']}%"
        )

    with col3:
        st.metric(
            "🌬️ Wind Speed",
            f"{weather_data.iloc[0]['WindSpeed']} km/h"
        )

    st.info(
        f"☁️ Condition: {weather_data.iloc[0]['Condition']}"
    )

    st.success(
        f"📅 Best Time To Visit: {weather_data.iloc[0]['BestTime']}"
    )

    # Travel Alert
    condition = str(
        weather_data.iloc[0]["Condition"]
    ).lower()

    if condition == "rainy":
        st.warning("☔ Carry an Umbrella")

    elif condition == "sunny":
        st.warning("🧴 Carry Sunscreen")

    elif condition == "cold":
        st.warning("🧥 Carry Warm Clothes")

    elif condition == "foggy":
        st.warning("🚗 Drive Carefully")

    elif condition == "misty":
        st.warning("🌫️ Low Visibility Expected")

else:
    st.warning("Weather data not available")

# Best Time
if "Best time" in places.columns:
    best_time = ", ".join(
        places["Best time"].astype(str).unique()
    )

    st.info(
        f"🌤 Best Time To Visit: {best_time}"
    )

# Entry Fee
if "Entry Fee" in places.columns:
    total_entry_fee = places["Entry Fee"].sum()

    st.info(
        f"🎫 Total Entry Fee: ₹{total_entry_fee}"
    )
    # Google Maps

st.subheader("📍 Location")

st.link_button(
    "Open In Google Maps",
    f"https://www.google.com/maps/search/{destination}"
)
# 🏨 Hotel Recommendations
st.subheader("🏨 Recommended Hotels")

hotel_data = sheet4[
    sheet4["Destination"] == destination
]

if not hotel_data.empty:

    # Best Hotel
    best_hotel = hotel_data.sort_values(
        by="Rating",
        ascending=False
    ).iloc[0]

    st.success(
        f"🏆 Best Hotel: {best_hotel['Hotel']} "
        f"({best_hotel['Rating']}⭐)"
    )

    # Hotel Cards
    for _, row in hotel_data.iterrows():

        st.info(
            f"""
🏨 Hotel: {row['Hotel']}

⭐ Rating: {row['Rating']}/5

💰 Price: ₹{row['Price']}/night

🏷️ Type: {row['Type']}
            """
        )

else:
    st.warning("No hotel data available")

# Train Search UI
st.subheader("🚆 Train Search")

stations = sorted(
    list(set(train_df["From"].tolist() + train_df["To"].tolist()))
)

hub_station = main_hub

available_from = sorted(
    train_df[
        train_df["To"].astype(str).str.upper() == hub_station.upper()
    ]["From"].unique()
)

from_station = st.selectbox(
    "From Station",
    available_from
)
hub_station = main_hub

st.info(f"🚆 Main Hub Station: {main_hub}")

if st.button("Search Trains"):

    result = train_df[
        (train_df["From"].str.upper() == from_station.upper()) &
        (train_df["To"].str.upper() == hub_station.upper())
    ]

    if not result.empty:
        st.success(f"{len(result)} Trains Found")
        st.dataframe(result, use_container_width=True)

        if pd.notna(sub_hub) and str(sub_hub).strip() != "":

            st.subheader("🚆 Step 2: Connecting Train")

            result2 = train_df[
                (train_df["From"].astype(str).str.upper() == str(main_hub).upper()) &
                (train_df["To"].astype(str).str.upper() == str(sub_hub).upper())
            ]

            if not result2.empty:
                st.success(f"{len(result2)} Connecting Trains Found")
                st.dataframe(
                    result2.reset_index(drop=True),
                    use_container_width=True
                )
            else:
                st.warning(
                    f"No trains found from {main_hub} to {sub_hub}"
                )

    else:
        st.warning(
            f"No trains found from {from_station} to {main_hub}"
        )

# ✈️ Flight Search
st.subheader("✈️ Flight Search")

from_airport = st.selectbox(
    "From Airport",
    sorted(flight_df["From"].unique())
)

destination_airport_code = destination_airport.get(destination, "")

st.info(f"Destination Airport: {destination_airport_code}")

if destination_airport_code != "":

    if st.button("Search Flights"):

        result = flight_df[
            (flight_df["From"].astype(str).str.upper() == from_airport.upper()) &
            (flight_df["To"].astype(str).str.upper() == destination_airport_code.upper())
        ]

        if not result.empty:
            result = result.fillna("").astype(str)
            st.success(f"{len(result)} Flights Found")
            st.dataframe(result, use_container_width=True)
        else:
            st.warning(
                f"No direct flights from {from_airport} to {destination_airport_code}"
            )

    
st.subheader("🍲 Famous Foods")

foods = {

"Araku Valley":"Bamboo Chicken, Araku Coffee",
"Lambasingi":"Bamboo Chicken, Tribal Foods",
"Ooty":"Homemade Chocolates, Varki",
"Munnar":"Kerala Sadya, Appam",
"Coorg":"Pandi Curry, Kadambuttu",
"Mysore":"Mysore Pak, Bisi Bele Bath",
"Hampi":"Ragi Mudde, Jolada Rotti",

"Manali":"Siddu, Trout Fish",
"Shimla":"Madra, Chha Gosht",
"Darjeeling":"Momos, Thukpa",
"Nainital":"Bal Mithai, Aloo Ke Gutke",
"Mussoorie":"Momos, Garhwali Cuisine",
"Kodaikanal":"Homemade Chocolates, Cheese",
"Yercaud":"Filter Coffee, Pepper Chicken",
"Matheran":"Chikki, Vada Pav",

"Goa":"Goan Fish Curry, Bebinca",
"Varkala":"Kerala Seafood, Appam",
"Alleppey":"Karimeen Pollichathu, Puttu",
"Puri":"Khaja, Dalma",
"Digha":"Fish Fry, Bengali Sweets",
"Udupi":"Masala Dosa, Udupi Sambar",
"Tarkarli":"Malvani Fish Curry, Solkadhi",

"Tirumala":"Tirupati Laddu, Pulihora",
"Srikalahasti":"Pulihora, Dosa",
"Yadadri":"Pulihora, Pongal",
"Palani":"Panchamirtham, Pongal",
"Kedarnath":"Aloo Puri, Garhwali Food",
"Badrinath":"Kachmauli, Aloo Ke Gutke",
"Somnath":"Gujarati Thali, Dhokla",

"Delhi":"Chole Bhature, Paratha",
"Jaisalmer":"Dal Baati Churma, Gatte Ki Sabzi",
"Ajanta":"Maharashtrian Thali, Misal Pav",
"Ellora":"Misal Pav, Puran Poli",
"Amritsar":"Amritsari Kulcha, Lassi",
"Khajuraho":"Bundelkhandi Cuisine, Kachori",
"Fatehpur Sikri":"Petha, Mughlai Food",

"Jim Corbett":"North Indian Cuisine, Kumaoni Food",
"Ranthambore":"Dal Baati Churma, Ker Sangri",
"Bandipur":"Bisi Bele Bath, Ragi Mudde",
"Kaziranga":"Assam Thali, Pitha",

"Rishikesh":"Aloo Puri, Kachori",
"Leh Ladakh":"Thukpa, Momos",
"Bir Billing":"Momos, Tibetan Bread",
"Spiti Valley":"Thenthuk, Butter Tea"
}

if destination in foods:
    st.info(foods[destination])
st.subheader("🎒 Packing Suggestions")

packing = {

"Araku Valley":"👟 Comfortable Shoes, Camera, Water Bottle",
"Lambasingi":"🧥 Light Sweater, Camera, Trekking Shoes",
"Ooty":"🧥 Jacket, Umbrella, Comfortable Shoes",
"Munnar":"☔ Umbrella, Light Jacket, Trekking Shoes",
"Coorg":"☔ Raincoat, Trekking Shoes, Camera",
"Mysore":"👟 Comfortable Shoes, Hat, Water Bottle",
"Hampi":"🧢 Cap, Sunglasses, Water Bottle",

"Manali":"🧥 Winter Jacket, Gloves, Woolen Cap",
"Shimla":"🧥 Warm Clothes, Sports Shoes",
"Darjeeling":"🧥 Jacket, Umbrella, Camera",
"Nainital":"🧥 Light Jacket, Walking Shoes",
"Mussoorie":"🧥 Sweater, Umbrella, Camera",
"Kodaikanal":"🧥 Light Jacket, Umbrella",
"Yercaud":"👟 Comfortable Shoes, Camera",
"Matheran":"👟 Trekking Shoes, Water Bottle",

"Goa":"🕶 Sunglasses, Beach Wear, Sunscreen",
"Varkala":"🕶 Sunglasses, Beach Wear, Hat",
"Alleppey":"🕶 Sunglasses, Light Cotton Clothes",
"Puri":"🕶 Sunglasses, Sunscreen, Hat",
"Digha":"🕶 Sunglasses, Beach Wear",
"Udupi":"☀️ Cotton Clothes, Water Bottle",
"Tarkarli":"🏖 Beach Wear, Sunscreen",

"Tirumala":"🙏 Traditional Wear, Water Bottle",
"Srikalahasti":"🙏 Traditional Wear, Comfortable Footwear",
"Yadadri":"🙏 Traditional Wear, Water Bottle",
"Palani":"🙏 Traditional Wear, Umbrella",
"Kedarnath":"🧥 Heavy Jacket, Gloves, Trekking Shoes",
"Badrinath":"🧥 Winter Wear, Woolen Cap",
"Somnath":"☀️ Cotton Clothes, Sunglasses",

"Delhi":"👟 Comfortable Shoes, Water Bottle",
"Jaisalmer":"🧢 Cap, Sunglasses, Sunscreen",
"Ajanta":"👟 Walking Shoes, Water Bottle",
"Ellora":"👟 Walking Shoes, Hat",
"Amritsar":"👟 Comfortable Shoes, Cap",
"Khajuraho":"👟 Walking Shoes, Camera",
"Fatehpur Sikri":"🧢 Hat, Water Bottle",

"Jim Corbett":"🦟 Mosquito Repellent, Binoculars",
"Ranthambore":"🧢 Cap, Binoculars, Water Bottle",
"Bandipur":"🦟 Mosquito Repellent, Camera",
"Kaziranga":"🦟 Insect Repellent, Binoculars",

"Rishikesh":"👟 Sports Shoes, Water Bottle",
"Leh Ladakh":"🧥 Heavy Winter Wear, Power Bank",
"Bir Billing":"🧥 Jacket, Sports Shoes",
"Spiti Valley":"🧥 Heavy Jacket, Gloves, Power Bank"
}

if destination in packing:
    st.info(packing[destination])
    st.subheader("⭐ Popular Activities")

activities = {

"Araku Valley":"Coffee Plantation Tour, Sightseeing, Photography",
"Lambasingi":"Camping, Sunrise Viewing, Trekking",
"Ooty":"Boating, Toy Train Ride, Sightseeing",
"Munnar":"Tea Garden Visit, Trekking, Photography",
"Coorg":"Coffee Estate Tour, Trekking, River Rafting",
"Mysore":"Palace Visit, Shopping, Sightseeing",
"Hampi":"Heritage Walk, Coracle Ride, Photography",

"Manali":"Paragliding, River Rafting, Skiing",
"Shimla":"Toy Train Ride, Ice Skating, Trekking",
"Darjeeling":"Toy Train Ride, Tea Garden Tour, Sightseeing",
"Nainital":"Boating, Ropeway Ride, Trekking",
"Mussoorie":"Cable Car Ride, Trekking, Sightseeing",
"Kodaikanal":"Boating, Cycling, Trekking",
"Yercaud":"Boating, Trekking, Sightseeing",
"Matheran":"Horse Riding, Trekking, Photography",

"Goa":"Scuba Diving, Parasailing, Jet Ski",
"Varkala":"Surfing, Beach Walk, Cliff Exploration",
"Alleppey":"Houseboat Cruise, Canoeing, Sightseeing",
"Puri":"Beach Activities, Temple Visit, Boating",
"Digha":"Beach Walk, Boating, Sightseeing",
"Udupi":"Beach Activities, Temple Visit, Water Sports",
"Tarkarli":"Scuba Diving, Snorkeling, Parasailing",

"Tirumala":"Temple Visit, Spiritual Tour",
"Srikalahasti":"Temple Visit, Spiritual Activities",
"Yadadri":"Temple Visit, Sightseeing",
"Palani":"Temple Visit, Pilgrimage",
"Kedarnath":"Trekking, Pilgrimage",
"Badrinath":"Pilgrimage, Trekking",
"Somnath":"Temple Visit, Beach Walk",

"Delhi":"Heritage Tour, Shopping, Food Tour",
"Jaisalmer":"Camel Safari, Desert Camping, Jeep Safari",
"Ajanta":"Cave Exploration, Photography",
"Ellora":"Cave Exploration, Heritage Tour",
"Amritsar":"Golden Temple Visit, Wagah Border Ceremony",
"Khajuraho":"Temple Tour, Photography",
"Fatehpur Sikri":"Heritage Walk, Photography",

"Jim Corbett":"Jeep Safari, Bird Watching",
"Ranthambore":"Tiger Safari, Photography",
"Bandipur":"Wildlife Safari, Nature Walk",
"Kaziranga":"Jeep Safari, Elephant Safari",

"Rishikesh":"River Rafting, Bungee Jumping, Camping",
"Leh Ladakh":"Bike Riding, Camping, Trekking",
"Bir Billing":"Paragliding, Camping, Trekking",
"Spiti Valley":"Road Trip, Camping, Trekking"
}

if destination in activities:
    st.info(activities[destination])
# Expense Details
expense = sheet3[
    sheet3["Destination"] == destination
]

if not expense.empty:

    travel_cost = expense.iloc[0]["Travelcost"]
    hotel_cost = expense.iloc[0]["Hotel_per_day"]
    food_cost = expense.iloc[0]["Food_per_day"]

    total_hotel = hotel_cost * days
    total_food = food_cost * days

    total_cost = (
        travel_cost +
        total_hotel +
        total_food
    )

    # Cost Estimation
    st.subheader("💰 Trip Cost Estimation")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Travel Cost",
            f"₹{travel_cost}"
        )

    with col2:
        st.metric(
            "Hotel Cost",
            f"₹{total_hotel}"
        )

    with col3:
        st.metric(
            "Food Cost",
            f"₹{total_food}"
        )

    with col4:
        st.metric(
            "Total Cost",
            f"₹{total_cost}"
        )

    # Budget Status
    st.subheader("💵 Budget Status")

    if total_cost <= budget:
        st.success(
            f"✅ Budget Remaining: ₹{budget-total_cost}"
        )
    else:
        st.error(
            f"❌ Budget Exceeded By: ₹{total_cost-budget}"
        )

   

# ==========================
# TRAVEL TIPS
# ==========================
st.subheader("📝 Travel Tips")

st.success("""
✔ Carry ID Proof

✔ Book Hotels Early

✔ Check Weather Forecast

✔ Carry Emergency Cash

✔ Keep Power Bank

✔ Carry Water Bottle
""")

# ==========================
# FOOTER
# ==========================
st.markdown("---")

st.caption(
    "🌍 AI Travel Planner"
)
st.markdown("---")