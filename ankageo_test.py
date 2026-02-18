import math

def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371 
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2)
    return R * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)))

maintenance_points = [
    {"id": "Fiber Box 01", "lat": 41.1044, "lon": 29.0253},
    {"id": "Signal Tower A", "lat": 41.0122, "lon": 28.9744},
    {"id": "Street Light 55", "lat": 41.0422, "lon": 29.0075}
]

print("--- AnkaGeo Asset Locator ---")
try:
    u_lat = float(input("Enter your Latitude (e.g. 41.0): "))
    u_lon = float(input("Enter your Longitude (e.g. 29.0): "))
    
    print(f"\nResults for Location: {u_lat}, {u_lon}")
    for pt in maintenance_points:
        dist = calculate_distance(u_lat, u_lon, pt["lat"], pt["lon"])
        print(f"-> {pt['id']}: {dist:.2f} km")
except ValueError:
    print("Please enter valid numerical coordinates.")