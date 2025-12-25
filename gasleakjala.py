import math
import random
import requests

AREA_SIZE = 100
power = 10000

sensors = {
    "S1": (0, 0),
    "S2": (0, 100),
    "S3": (100, 0),
    "S4": (100, 100)
}

source_x = random.uniform(0, AREA_SIZE)
source_y = random.uniform(0, AREA_SIZE)

print(f"Gas Leak Location (Hidden): ({source_x:.2f}, {source_y:.2f})\n")

url = "https://script.google.com/macros/s/AKfycbz4z6NXjalvA0Z-zbuMA5r8yAVXuPFkMB9I-pP3HGQaEqwfqaUPyWvjNSRGDi2fxWXszQ/exec"
for key, (x, y) in sensors.items():

    
    d = math.sqrt((source_x - x)**2 + (source_y - y)**2)

    if d == 0:
        d = 0.1

    ppm = power / (d * d)

    print(key)
    print("Distance:", d)
    print("PPM:", ppm)
    print()

    data = {
        "sensor": key,
        "distance": d,
        "ppm": ppm
    }

    try:
        requests.post(url, json=data)
        print("Data sent to App Script\n")
    except Exception as e:
        print("Failed to send data\n")
        print("Error:", e)