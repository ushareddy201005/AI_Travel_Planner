from flask import Flask, render_template, request
from recommender import get_recommendations, create_itinerary

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Recommendation Page
@app.route("/recommend", methods=["POST"])
def recommend():

    # Get user inputs
    starting_location = request.form["starting_location"]
    location_type = request.form["location_type"]
    days = request.form["days"]
    budget = request.form["budget"]

    # Get recommended destinations
    recommendations = get_recommendations(location_type)

    return render_template(
        "recommendations.html",
        recommendations=recommendations.to_dict(orient="records"),
        starting_location=starting_location,
        location_type=location_type,
        days=days,
        budget=budget
    )


# Itinerary Page
@app.route("/itinerary", methods=["POST"])
def itinerary():

    destination = request.form["destination"]
    days = request.form["days"]

    # Create day-wise itinerary
    trip_plan = create_itinerary(destination, days)

    return render_template(
        "itinerary.html",
        destination=destination,
        itinerary=trip_plan
    )


if __name__ == "__main__":
    app.run(debug=True)