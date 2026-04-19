class Record:
    def __init__(self, timestamp):
        self.timestamp = timestamp


class PollutantRecord(Record):

    def __init__(self, timestamp, pm25, pm10, no2, so2, co, o3):
        super().__init__(timestamp)

        self.__pm25 = pm25
        self.__pm10 = pm10
        self.__no2 = no2
        self.__so2 = so2
        self.__co = co
        self.__o3 = o3

    def get_values(self):
        return {
            "PM2.5": self.__pm25,
            "PM10": self.__pm10,
            "NO2": self.__no2,
            "SO2": self.__so2,
            "CO": self.__co,
            "O3": self.__o3
        }

    def compute_aqi(self):
        values = self.get_values().values()
        return sum(values) / len(values)

    def get_category(self):
        aqi = self.compute_aqi()

        if aqi <= 50:
            return "Good"
        elif aqi <= 100:
            return "Moderate"
        elif aqi <= 200:
            return "Poor"
        else:
            return "Severe"

    def display(self):
        print("\n---------------------------")
        print("Timestamp:", self.timestamp)

        gases = self.get_values()
        for gas, value in gases.items():
            print(gas + ":", value)

        print("AQI:", round(self.compute_aqi(), 2))
        print("Category:", self.get_category())
        print("---------------------------")


records = []


def add_record():
    print("\nEnter Pollution Data")

    timestamp = input("Enter Timestamp (YYYY-MM-DD HH:MM): ")

    try:
        pm25 = float(input("Enter PM2.5: "))
        pm10 = float(input("Enter PM10: "))
        no2 = float(input("Enter NO2: "))
        so2 = float(input("Enter SO2: "))
        co = float(input("Enter CO: "))
        o3 = float(input("Enter O3: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return

    record = PollutantRecord(timestamp, pm25, pm10, no2, so2, co, o3)
    records.append(record)

    print("Record Added Successfully!")


def view_records():
    if len(records) == 0:
        print("No records available.")
        return

    print("\nAll Pollution Records:")
    for record in records:
        record.display()


def search_record():
    search_time = input("Enter timestamp to search: ")

    found = False
    for record in records:
        if record.timestamp == search_time:
            print("Record Found!")
            record.display()
            found = True
            break

    if not found:
        print("Record not found.")


def show_average_aqi():
    if len(records) == 0:
        print("No records available.")
        return

    total = 0
    for record in records:
        total += record.compute_aqi()

    avg = total / len(records)
    print("Average AQI of All Records:", round(avg, 2))


def daily_trend():
    if len(records) < 2:
        print("Not enough records for daily trend analysis.")
        return

    print("\nDaily Trend Analysis:")
    for i in range(1, len(records)):
        previous = records[i - 1].compute_aqi()
        current = records[i].compute_aqi()

        if current > previous:
            print(records[i].timestamp, "→ Pollution Increasing")
        elif current < previous:
            print(records[i].timestamp, "→ Pollution Decreasing")
        else:
            print(records[i].timestamp, "→ No Change")


def weekly_trend():
    if len(records) < 7:
        print("Minimum 7 records required for weekly analysis.")
        return

    print("\nWeekly Trend Analysis:")

    for i in range(0, len(records), 7):
        week_records = records[i:i+7]

        total = 0
        for record in week_records:
            total += record.compute_aqi()

        average = total / len(week_records)
        print("Week", (i//7)+1, "Average AQI:", round(average, 2))


def detect_unhealthy_exposure():
    count = 0

    for record in records:
        if record.compute_aqi() > 100:
            count += 1
        else:
            count = 0

        if count >= 3:
            print("Warning! Prolonged unhealthy AQI detected for 3 consecutive records.")
            return

    print("No prolonged unhealthy exposure detected.")


def menu():
    while True:
        print("\n========== AQMAS MENU ==========")
        print("1. Add Record")
        print("2. View All Records")
        print("3. Search Record by Timestamp")
        print("4. Show Average AQI")
        print("5. Daily Trend Analysis")
        print("6. Weekly Trend Analysis")
        print("7. Detect Unhealthy Exposure")
        print("8. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records()
        elif choice == "3":
            search_record()
        elif choice == "4":
            show_average_aqi()
        elif choice == "5":
            daily_trend()
        elif choice == "6":
            weekly_trend()
        elif choice == "7":
            detect_unhealthy_exposure()
        elif choice == "8":
            print("Exiting AQMAS System...")
            break
        else:
            print("Invalid choice! Try again.")


menu()