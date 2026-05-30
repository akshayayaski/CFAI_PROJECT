def optimize_signal(traffic_counts):
    max_road = max(traffic_counts, key=traffic_counts.get)
    return f"Green light extended for {max_road} (vehicles: {traffic_counts[max_road]})"
