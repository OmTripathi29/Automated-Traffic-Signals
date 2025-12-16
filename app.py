from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

app = FastAPI()

# ----------- LOAD DATA & TRAIN MODELS -----------
df = pd.read_csv("traffic_signal_dataset.csv")
X = df[["lane_a_count", "lane_b_count"]]

lane_model = DecisionTreeClassifier(max_depth=3)
lane_model.fit(X, df["green_lane"])

time_model = DecisionTreeRegressor(max_depth=5)
time_model.fit(X, df["green_time_seconds"])

# ----------- FASTAPI APP -----------
app = FastAPI(title="AI Traffic Signal Controller")

# ----------- REQUEST SCHEMA -----------
class TrafficInput(BaseModel):
    lane_a_count: int
    lane_b_count: int

# ----------- PREDICTION ENDPOINT -----------
@app.post("/predict")
def predict_signal(data: TrafficInput):
    green_lane = lane_model.predict([[data.lane_a_count, data.lane_b_count]])[0]
    green_time = time_model.predict([[data.lane_a_count, data.lane_b_count]])[0]

    lane_name = "Lane A" if green_lane == 0 else "Lane B"

    return {
        "green_lane": lane_name,
        "green_time_seconds": int(green_time)
    }