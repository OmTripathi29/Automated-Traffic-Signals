import random
import pandas as pd

NUM_ROWS = 10000
MIN_GREEN = 10
MAX_GREEN = 120

data = []

for _ in range(NUM_ROWS):
    lane_a = random.randint(0, 35)
    lane_b = random.randint(0, 35)

    # Compute priority score
    score_a = lane_a * 2
    score_b = lane_b * 2

    if score_a > score_b:
        green_lane = 0  # A
        dominant_traffic = lane_a
    else:
        green_lane = 1  # B
        dominant_traffic = lane_b

    # Green time logic (dominant lane)
    if dominant_traffic == 0:
        green_time = MIN_GREEN
    elif dominant_traffic <= 5:
        green_time = 20
    elif dominant_traffic <= 10:
        green_time = 35
    else:
        green_time = MAX_GREEN

    data.append([
        lane_a,
        lane_b,
        green_lane,
        green_time
    ])

df = pd.DataFrame(data, columns=[
    "lane_a_count",
    "lane_b_count",
    "green_lane",
    "green_time_seconds"
])

df.to_csv("traffic_signal_dataset.csv", index=False)
