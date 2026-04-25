import pandas as pd
import matplotlib.pyplot as plt
import random
from datetime import datetime
import time

times = []
temps = []
humidity = []

plt.ion()  # interactive mode

for i in range(50):
    current_time = datetime.now()
    temp = random.randint(20, 35)
    hum = random.randint(40, 80)

    times.append(current_time)
    temps.append(temp)
    humidity.append(hum)

    plt.clf()

    plt.plot(times, temps, label="Temperature")
    plt.plot(times, humidity, label="Humidity")

    plt.title("Live IoT Dashboard")
    plt.xlabel("Time")
    plt.ylabel("Values")
    plt.legend()

    plt.xticks(rotation=45)

    plt.pause(1)  # update every 1 second

plt.ioff()
plt.show()