
total_rain = 0.0
total_wind = 0.0
count = 0

print("Enter rain and wind measurements (space-separated). Enter -1.0 to finish.")
print("Example: 0.2 25")

rain = 0.0
while rain != -1.0:
    try:
        data = input("Reading > ").split()
        rain = float(data[0])

        if rain != -1.0:
            wind = float(data[1])
            total_rain += rain
            total_wind += wind
            count += 1

    except (ValueError, IndexError, EOFError):
        try:
            break
        except Exception:
            continue


if count > 0:
    avg_rain = total_rain / count
    avg_wind = total_wind / count
    weather_severity = (avg_rain * 10) + avg_wind
    
    print(f"The average rain is {avg_rain} inches")
    print(f"The average wind is {avg_wind} mph")
    print(f"The weather severity for these {count} readings is:     {weather_severity}")

try:
    input("\nPress Enter to exit...")
except EOFError:
    pass
