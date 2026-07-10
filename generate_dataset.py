import numpy as np, pandas as pd, random
from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)

N = 620  # will drop some to messiness, still >500 after cleaning

routes = [
    ("R01","Askari Town - City Centre"),("R02","Model Town - Railway Station"),
    ("R03","Johar Town - Anarkali"),("R04","Township - Cantt Station"),
    ("R05","Wapda Town - Data Darbar"),("R06","DHA Phase 5 - Liberty Chowk"),
    ("R07","Gulberg - Thokar Niaz Baig"),("R08","Shahdara - Ferozepur Road"),
    ("R09","Green Town - Mall Road"),("R10","Iqbal Town - Shalimar Link"),
    ("R11","Valencia Town - Fortress Stadium"),("R12","Samanabad - Badami Bagh"),
]

bus_types = ["Standard","Articulated","Mini","Electric"]
weather = ["Clear","Cloudy","Rain","Fog","Heatwave"]
day_types = ["Weekday","Weekend"]
statuses = ["Completed","Delayed","Cancelled"]

driver_ids = [f"DRV{100+i}" for i in range(40)]
bus_numbers = [f"BUS-{1000+i}" for i in range(80)]

start_date = datetime(2026,3,1)
records = []
for i in range(N):
    route_id, route_name = random.choice(routes)
    bus_type = random.choices(bus_types, weights=[0.5,0.2,0.2,0.1])[0]
    date = start_date + timedelta(days=random.randint(0,119))
    day_type = "Weekend" if date.weekday()>=5 else "Weekday"
    weath = random.choices(weather, weights=[0.55,0.2,0.12,0.08,0.05])[0]

    # peak hour bias
    hour = random.choices(
        list(range(5,23)),
        weights=[1,2,5,8,6,3,2,2,3,3,4,7,8,6,3,2,2,1]
    )[0]
    minute = random.randint(0,59)
    dep_time = f"{hour:02d}:{minute:02d}"

    trip_minutes_base = random.randint(25,70)
    delay = max(0, int(np.random.normal(6 if weath in ("Rain","Fog") else 3, 5)))
    if weath == "Heatwave":
        delay += random.randint(0,8)
    trip_minutes = trip_minutes_base + delay
    arr_dt = datetime(date.year,date.month,date.day,hour,minute) + timedelta(minutes=trip_minutes)
    arr_time = arr_dt.strftime("%H:%M")

    capacity = {"Standard":60,"Articulated":90,"Mini":30,"Electric":55}[bus_type]
    peak = hour in (7,8,9,16,17,18)
    base_occ = 0.75 if peak else 0.4
    if day_type=="Weekend":
        base_occ *= 0.7
    occ_rate = min(1.15, max(0.05, np.random.normal(base_occ,0.15)))
    passengers = int(capacity*occ_rate)

    fare = 45 if bus_type!="Mini" else 35
    revenue = passengers*fare + random.choice([0,0,0,50,-20])

    fuel = round(random.uniform(8,22) + (5 if bus_type=="Articulated" else 0),1)
    if bus_type=="Electric":
        fuel = 0.0

    status = "Completed"
    if delay>25:
        status = "Delayed"
    if random.random()<0.02:
        status="Cancelled"
        passengers=0
        revenue=0

    driver = random.choice(driver_ids)
    bus_no = random.choice(bus_numbers)

    records.append({
        "Trip_ID": f"T{i+1:05d}",
        "Route_ID": route_id,
        "Route_Name": route_name,
        "Bus_Number": bus_no,
        "Bus_Type": bus_type,
        "Date": date.strftime("%Y-%m-%d"),
        "Day_Type": day_type,
        "Departure_Time": dep_time,
        "Arrival_Time": arr_time,
        "Delay_Minutes": delay,
        "Passenger_Count": passengers,
        "Bus_Capacity": capacity,
        "Ticket_Revenue_PKR": revenue,
        "Fuel_Consumption_Litres": fuel,
        "Driver_ID": driver,
        "Weather_Condition": weath,
        "Trip_Status": status,
    })

df = pd.DataFrame(records)

# ---- inject realistic messiness for cleaning demonstration ----
dup_idx = np.random.choice(df.index, 15, replace=False)
df = pd.concat([df, df.loc[dup_idx]], ignore_index=True)

for col, frac in [("Passenger_Count",0.02),("Delay_Minutes",0.015),
                   ("Fuel_Consumption_Litres",0.02),("Weather_Condition",0.01),
                   ("Ticket_Revenue_PKR",0.015)]:
    idx = np.random.choice(df.index, int(len(df)*frac), replace=False)
    df.loc[idx, col] = np.nan

# outliers
out_idx = np.random.choice(df.index, 5, replace=False)
df.loc[out_idx,"Passenger_Count"] = df.loc[out_idx,"Passenger_Count"]*5

out_idx2 = np.random.choice(df.index, 4, replace=False)
df.loc[out_idx2,"Delay_Minutes"] = 180

# inconsistent casing / whitespace
cs_idx = np.random.choice(df.index, 20, replace=False)
df.loc[cs_idx,"Weather_Condition"] = df.loc[cs_idx,"Weather_Condition"].str.upper()+"  "

df = df.sample(frac=1, random_state=1).reset_index(drop=True)
df.to_csv("raw_transport_data.csv", index=False)
print(df.shape)
print(df.isna().sum().sum(), "missing values injected")
print(df.duplicated().sum(), "duplicate rows")
