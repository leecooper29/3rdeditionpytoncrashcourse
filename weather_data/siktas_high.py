from pathlib import Path
import csv

import matplotlib.pyplot as plt
from datetime import datetime

first_date = datetime.strptime('2021-07-01', '%Y-%m-%d')
print(first_date)

#plot the high temperatures for July 2021 in Sitka, Alaska
plt.style.use('seaborn')

path = Path('weather_data/sitka_weather_2021_simple.csv')
path = Path('weather_data/sitka_weather_07-2021_simple.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

dates, highs, lows = [], [], []
for row in reader:
    date = datetime.strptime(row[0], '%Y-%m-%d')
    high = int(row[4])
    low = int(row[5])
    highs.append(high)
    lows.append(low)
    dates.append(date)

print(highs)

for index, column_header in enumerate(header_row):
    index, column_header = column_header
    print(index, column_header)

fig, ax = plt.subplots()
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)

# Format plot.
ax.set_title("Daily High Temperatures, July 2021", fontsize=24)
ax.set_title("Daily High Temperatures, 2021", fontsize=24)
ax.set_title("Daily High and Low Temperatures - 2021", fontsize=24) 
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

print(header_row)