from pathlib import Path
import sys
import pandas as pd

# Step 1: Load and prepare data (supports optional CLI path or default bundled dataset)
DATA_PATH = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else Path(__file__).resolve().parent / "data" / "hotel_management_with_source.csv"
)
df = pd.read_csv(DATA_PATH)

df["check_in_date"] = pd.to_datetime(df["check_in_date"], errors="coerce")
df["check_out_date"] = pd.to_datetime(df["check_out_date"], errors="coerce")

# Calculate stay duration
df["stay_duration"] = (df["check_out_date"] - df["check_in_date"]).dt.days


# Step 2: View all bookings (including booking source)
def view_all_bookings():
    print("\nAll Bookings:")
    print(df[["customer_name", "room_id", "check_in_date", "check_out_date", "stay_duration", "source"]])


# Step 3: Room availability on a specific date
def available_rooms(date):
    date = pd.to_datetime(date, errors="coerce")
    occupied = df[(df["check_in_date"] <= date) & (df["check_out_date"] > date)]
    occupied_rooms = set(occupied["room_id"])
    all_rooms = set(df["room_id"].unique())
    return sorted(list(all_rooms - occupied_rooms))


# Step 4: Guest Billing
def generate_bill(guest_name):
    guest = df[df["customer_name"].str.lower() == guest_name.lower()]
    if guest.empty:
        print(f"Guest '{guest_name}' not found.")
        return
    guest = guest.iloc[0]
    total = guest["stay_duration"] * guest["room_charges"]
    print(
        f"Bill for {guest['customer_name']}: Rs. {total:,.2f} "
        f"({guest['stay_duration']} nights @ Rs. {guest['room_charges']:,.2f}/night)"
    )


# Step 5: Financial Metrics (Revenue, ADR, RevPAR)
def financial_metrics():
    total_revenue = (df["stay_duration"] * df["room_charges"]).sum()
    total_rooms = df["room_id"].nunique()
    total_days = (df["check_out_date"].max() - df["check_in_date"].min()).days
    adr = total_revenue / df.shape[0]
    revpar = total_revenue / (total_rooms * total_days)

    print("\nFinancial Metrics:")
    print(f"Total Revenue: Rs. {total_revenue:,.2f}")
    print(f"ADR (Avg Daily Rate): Rs. {adr:,.2f}")
    print(f"RevPAR: Rs. {revpar:,.4f}")


# Step 6: Occupancy Rate
def occupancy_rate():
    days = pd.date_range(df["check_in_date"].min(), df["check_out_date"].max())
    room_count = df["room_id"].nunique()
    occupancy_per_day = []

    for day in days:
        occupied = df[(df["check_in_date"] <= day) & (df["check_out_date"] > day)].shape[0]
        rate = occupied / room_count
        occupancy_per_day.append(rate)

    avg_occupancy = sum(occupancy_per_day) / len(occupancy_per_day)
    print(f"\nAverage Occupancy Rate: {avg_occupancy:.2%}")


# Step 7: Marketing Performance (based on booking source)
def marketing_sources():
    print("\nBooking Source Summary:")
    print(df["source"].value_counts())


# Step 8: Booking Trends
def booking_trends():
    print("\nAverage stay duration: {:.1f} days".format(df["stay_duration"].mean()))

    df["check_in_month"] = df["check_in_date"].dt.to_period("M")
    print("\nBookings per month:")
    print(df["check_in_month"].value_counts().sort_index())


def render_charts():
    import matplotlib.pyplot as plt

    # 1. Daily Room Occupancy
    plt.figure(figsize=(12, 6))
    days = pd.date_range(df["check_in_date"].min(), df["check_out_date"].max())
    occupancy = [df[(df["check_in_date"] <= day) & (df["check_out_date"] > day)].shape[0] for day in days]

    plt.plot(days, occupancy, color="skyblue")
    plt.title("Daily Room Occupancy")
    plt.xlabel("Date")
    plt.ylabel("Number of Occupied Rooms")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # 2. Monthly Revenue
    df["month"] = df["check_in_date"].dt.to_period("M").astype(str)
    monthly_revenue = df.groupby("month")["total_amount"].sum()

    plt.figure(figsize=(10, 5))
    monthly_revenue.plot(kind="bar", color="green")
    plt.title("Monthly Revenue (Total Amount)")
    plt.xlabel("Month")
    plt.ylabel("Total Revenue (Rs.)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # 3. Room Type Distribution
    room_type_counts = df["room_type"].value_counts()
    plt.figure(figsize=(6, 6))
    plt.pie(room_type_counts, labels=room_type_counts.index, autopct="%1.1f%%", startangle=140)
    plt.title("Room Type Distribution")
    plt.tight_layout()
    plt.show()

    # 4. Stay Duration Distribution
    plt.figure(figsize=(8, 4))
    plt.hist(df["stay_duration"], bins=15, color="orange", edgecolor="black")
    plt.title("Stay Duration Distribution")
    plt.xlabel("Number of Days")
    plt.ylabel("Number of Bookings")
    plt.tight_layout()
    plt.show()

    # 5. Room Utilization Frequency
    room_usage = df["room_id"].value_counts().sort_index()
    plt.figure(figsize=(12, 4))
    room_usage.plot(kind="bar", color="purple")
    plt.title("Room Utilization Frequency")
    plt.xlabel("Room ID")
    plt.ylabel("Times Booked")
    plt.tight_layout()
    plt.show()

    # 6. Booking Status Distribution
    plt.figure(figsize=(8, 4))
    df["booking_status"].value_counts().plot(kind="bar", color="teal")
    plt.title("Booking Status Distribution")
    plt.xlabel("Status")
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    view_all_bookings()
    print("\nAvailable Rooms on 2023-08-10:", available_rooms("2023-08-10"))
    generate_bill("John Doe")
    financial_metrics()
    occupancy_rate()
    marketing_sources()
    booking_trends()

    if "--no-plots" not in sys.argv:
        render_charts()
