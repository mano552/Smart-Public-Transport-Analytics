import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.size":10, "figure.dpi":150})

df = pd.read_csv("raw_transport_data.csv")
raw_rows = len(df)

# ---------- CLEANING ----------
dupes_removed = df.duplicated().sum()
df = df.drop_duplicates().reset_index(drop=True)

# standardize text
df["Weather_Condition"] = df["Weather_Condition"].astype(str).str.strip().str.title()
df["Route_Name"] = df["Route_Name"].astype(str).str.strip()
df["Bus_Type"] = df["Bus_Type"].astype(str).str.strip()

# missing value handling
missing_before = df.isna().sum().sum()
df["Delay_Minutes"] = df["Delay_Minutes"].fillna(df.groupby("Weather_Condition")["Delay_Minutes"].transform("median"))
df["Passenger_Count"] = df["Passenger_Count"].fillna(df.groupby(["Route_ID","Day_Type"])["Passenger_Count"].transform("median"))
df["Fuel_Consumption_Litres"] = df["Fuel_Consumption_Litres"].fillna(df.groupby("Bus_Type")["Fuel_Consumption_Litres"].transform("median"))
df["Ticket_Revenue_PKR"] = df["Ticket_Revenue_PKR"].fillna(df["Passenger_Count"]*45)
df["Weather_Condition"] = df["Weather_Condition"].fillna(df["Weather_Condition"].mode()[0])
missing_after = df.isna().sum().sum()

# data type correction
df["Date"] = pd.to_datetime(df["Date"])
df["Delay_Minutes"] = df["Delay_Minutes"].astype(float)
df["Passenger_Count"] = df["Passenger_Count"].round().astype(int)
df["Ticket_Revenue_PKR"] = df["Ticket_Revenue_PKR"].round(0).astype(int)
df["Fuel_Consumption_Litres"] = df["Fuel_Consumption_Litres"].round(1)

# outlier detection (IQR) on Passenger_Count and Delay_Minutes -> cap
def cap_outliers(s):
    q1,q3 = s.quantile([.25,.75])
    iqr = q3-q1
    lo,hi = q1-1.5*iqr, q3+1.5*iqr
    return s.clip(lo,hi), ((s<lo)|(s>hi)).sum()

df["Passenger_Count"], out_pax = cap_outliers(df["Passenger_Count"])
df["Passenger_Count"] = df["Passenger_Count"].round().astype(int)
df["Delay_Minutes"], out_delay = cap_outliers(df["Delay_Minutes"])
df["Delay_Minutes"] = df["Delay_Minutes"].round(1)

# validation: passengers cannot exceed capacity*1.05, revenue cannot be negative
df["Passenger_Count"] = df.apply(lambda r: min(r["Passenger_Count"], int(r["Bus_Capacity"]*1.05)), axis=1)
df["Ticket_Revenue_PKR"] = df["Ticket_Revenue_PKR"].clip(lower=0)

df["Departure_Hour"] = df["Departure_Time"].str.split(":").str[0].astype(int)
df["Occupancy_Rate"] = (df["Passenger_Count"]/df["Bus_Capacity"]).round(3)
df["Month"] = df["Date"].dt.strftime("%Y-%m")

df.to_csv("cleaned_transport_data.csv", index=False)

clean_rows = len(df)

# ---------- KPI ----------
kpi = {}
kpi["Total Trips"] = clean_rows
kpi["Total Passengers"] = int(df["Passenger_Count"].sum())
kpi["Total Revenue (PKR)"] = int(df["Ticket_Revenue_PKR"].sum())
kpi["Average Daily Passengers"] = round(df.groupby("Date")["Passenger_Count"].sum().mean(),1)
kpi["Average Delay (min)"] = round(df["Delay_Minutes"].mean(),2)
kpi["Average Occupancy Rate"] = round(df["Occupancy_Rate"].mean()*100,1)
kpi["Trip Completion Rate (%)"] = round((df["Trip_Status"]!="Cancelled").mean()*100,2)
kpi["On-Time Rate (%)"] = round((df["Trip_Status"]!="Delayed").mean()*100,2)
kpi["Cancelled Trips"] = int((df["Trip_Status"]=="Cancelled").sum())

route_rev = df.groupby("Route_Name")["Ticket_Revenue_PKR"].sum().sort_values(ascending=False)
kpi["Most Profitable Route"] = f"{route_rev.index[0]} ({route_rev.iloc[0]:,} PKR)"
kpi["Least Performing Route"] = f"{route_rev.index[-1]} ({route_rev.iloc[-1]:,} PKR)"

peak_hour = df.groupby("Departure_Hour")["Passenger_Count"].sum().idxmax()
kpi["Peak Travel Hour"] = f"{peak_hour}:00"

kpi_df = pd.DataFrame(list(kpi.items()), columns=["KPI","Value"])
kpi_df.to_csv("kpi_summary.csv", index=False)

# ---------- EDA outputs ----------
route_summary = df.groupby(["Route_ID","Route_Name"]).agg(
    Total_Trips=("Trip_ID","count"),
    Total_Passengers=("Passenger_Count","sum"),
    Total_Revenue=("Ticket_Revenue_PKR","sum"),
    Avg_Delay=("Delay_Minutes","mean"),
    Avg_Occupancy=("Occupancy_Rate","mean"),
).reset_index().sort_values("Total_Revenue", ascending=False)
route_summary.to_csv("route_performance_summary.csv", index=False)

daily_summary = df.groupby("Date").agg(
    Passengers=("Passenger_Count","sum"),
    Revenue=("Ticket_Revenue_PKR","sum"),
    Avg_Delay=("Delay_Minutes","mean")
).reset_index()
daily_summary.to_csv("daily_summary.csv", index=False)

hourly = df.groupby("Departure_Hour")["Passenger_Count"].sum().reset_index()
weather_delay = df.groupby("Weather_Condition")["Delay_Minutes"].mean().sort_values(ascending=False)
bustype_fuel = df.groupby("Bus_Type")["Fuel_Consumption_Litres"].mean()

corr = df[["Passenger_Count","Delay_Minutes","Ticket_Revenue_PKR","Fuel_Consumption_Litres","Occupancy_Rate"]].corr()
corr.to_csv("correlation_matrix.csv")

# ---------- CHARTS ----------
COLORS = ["#1f6f78","#e07a3e","#3e7ce0","#c94c4c","#5cb85c","#9b59b6"]

plt.figure(figsize=(8,4.5))
plt.plot(daily_summary["Date"], daily_summary["Passengers"], color=COLORS[0])
plt.title("Daily Passenger Trend")
plt.xlabel("Date"); plt.ylabel("Passengers")
plt.xticks(rotation=45); plt.tight_layout()
plt.savefig("chart_passenger_trend.png"); plt.close()

plt.figure(figsize=(8,4.5))
plt.plot(daily_summary["Date"], daily_summary["Revenue"], color=COLORS[1])
plt.title("Daily Revenue Trend")
plt.xlabel("Date"); plt.ylabel("Revenue (PKR)")
plt.xticks(rotation=45); plt.tight_layout()
plt.savefig("chart_revenue_trend.png"); plt.close()

plt.figure(figsize=(8,4.5))
top10 = route_summary.head(10)
plt.barh(top10["Route_Name"], top10["Total_Revenue"], color=COLORS[2])
plt.title("Top 10 Routes by Revenue")
plt.xlabel("Revenue (PKR)")
plt.gca().invert_yaxis(); plt.tight_layout()
plt.savefig("chart_top_routes_revenue.png"); plt.close()

plt.figure(figsize=(8,4.5))
plt.bar(hourly["Departure_Hour"], hourly["Passenger_Count"], color=COLORS[3])
plt.title("Passenger Volume by Hour of Day")
plt.xlabel("Hour"); plt.ylabel("Passengers")
plt.tight_layout()
plt.savefig("chart_peak_hours.png"); plt.close()

plt.figure(figsize=(7,4.5))
plt.bar(weather_delay.index, weather_delay.values, color=COLORS[4])
plt.title("Average Delay by Weather Condition")
plt.ylabel("Avg Delay (min)")
plt.tight_layout()
plt.savefig("chart_weather_delay.png"); plt.close()

plt.figure(figsize=(7,4.5))
plt.bar(bustype_fuel.index, bustype_fuel.values, color=COLORS[5])
plt.title("Average Fuel Consumption by Bus Type")
plt.ylabel("Litres")
plt.tight_layout()
plt.savefig("chart_fuel_by_bustype.png"); plt.close()

plt.figure(figsize=(6,5))
im = plt.imshow(corr, cmap="RdBu_r", vmin=-1, vmax=1)
plt.xticks(range(len(corr)), corr.columns, rotation=45, ha="right")
plt.yticks(range(len(corr)), corr.columns)
for i in range(len(corr)):
    for j in range(len(corr)):
        plt.text(j,i,f"{corr.iloc[i,j]:.2f}",ha="center",va="center",fontsize=8)
plt.colorbar(im, fraction=0.046)
plt.title("Correlation Matrix")
plt.tight_layout()
plt.savefig("chart_correlation.png"); plt.close()

status_counts = df["Trip_Status"].value_counts()
plt.figure(figsize=(5,5))
plt.pie(status_counts.values, labels=status_counts.index, autopct="%1.1f%%",
        colors=COLORS[:len(status_counts)])
plt.title("Trip Status Distribution")
plt.tight_layout()
plt.savefig("chart_trip_status.png"); plt.close()

print("raw_rows", raw_rows, "dupes_removed", dupes_removed,
      "missing_before", missing_before, "missing_after", missing_after,
      "outliers_capped_pax", out_pax, "outliers_capped_delay", out_delay,
      "clean_rows", clean_rows)
print(kpi_df)
