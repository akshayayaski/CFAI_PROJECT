from data_collection import get_traffic_data
from optimization import optimize_signal
from simulation import show_result

def main():
    while True:
        print("\n=== Traffic Signal Optimization System ===")
        print("1. Enter traffic data")
        print("2. Run optimization")
        print("3. Exit")

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            global traffic_data
            traffic_data = get_traffic_data()
            print("Traffic data recorded successfully!")

        elif choice == "2":
            try:
                result = optimize_signal(traffic_data)
                show_result(result)
            except NameError:
                print("⚠️ Please enter traffic data first (Option 1).")

        elif choice == "3":
            print("Exiting system... Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
