# Hotel Management & Revenue Analytics (Python)

A Python-based hospitality operations and financial analytics tool built with **Pandas** and **Matplotlib**. Processes booking datasets to calculate core hospitality financial KPIs (**Total Revenue**, **ADR**, **RevPAR**, **Average Occupancy Rate**), track room availability, generate guest bills, analyze booking acquisition channels, and render 6 operational visualizations.

---

## Key Capabilities

- **Operations & Guest Billing**:
  - View structured booking records with computed stay durations
  - Check real-time room availability for any target date
  - Generate itemized guest bills (`stay_duration × room_charges`)
- **Hospitality Financial KPIs**:
  - **Total Revenue** across bookings
  - **ADR (Average Daily Rate)**
  - **RevPAR (Revenue Per Available Room)**
  - **Average Daily Occupancy Rate (%)**
- **Marketing & Booking Insights**:
  - Acquisition channel breakdown (Direct Website, Booking.com, Corporate, Agoda, Travel Agent, Walk-in)
  - Monthly booking volume and average length-of-stay trends
- **6 Automated Matplotlib Charts**:
  1. Daily Room Occupancy time series
  2. Monthly Revenue bar chart
  3. Room Type Distribution pie chart
  4. Stay Duration histogram
  5. Room Utilization Frequency chart
  6. Booking Status Distribution chart

---

## Project Structure

```text
hotel-management-analytics/
├── hotel_management.py                    # Core analytics, billing & plotting script
├── data/
│   └── hotel_management_with_source.csv   # Sample hotel bookings dataset
├── requirements.txt                       # Python dependencies
├── .gitignore
├── README.md
└── LICENSE
```

---

## Getting Started

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Analytics & Charts

```bash
python hotel_management.py
```

Run console metrics without opening chart windows:

```bash
python hotel_management.py --no-plots
```

Or pass a custom CSV file with the same schema:

```bash
python hotel_management.py path/to/your_bookings.csv
```

---

## License

This project is licensed under the [MIT License](LICENSE).
