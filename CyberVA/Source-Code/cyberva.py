import os
from scanner import quick_scan, full_scan
from report import generate_report
from utils import banner, clear_screen


def menu():
    print("\n=========== MAIN MENU ===========")
    print("1. Quick Scan")
    print("2. Full Vulnerability Assessment")
    print("3. Generate Report")
    print("4. Exit")
    print("=================================")
def main():

    last_results = None
    target = ""

    while True:
        clear_screen()
        banner()
        menu()

        choice = input("\nSelect an option: ")

        if choice == "1":

            target = input("\nEnter Target IP / URL : ")

            print("\nStarting Quick Scan...\n")

            last_results = quick_scan(target)

            input("\nPress Enter to continue...")


        elif choice == "2":

            target = input("\nEnter Target IP / URL : ")

            print("\nStarting Full Vulnerability Assessment...\n")

            last_results = full_scan(target)

            input("\nPress Enter to continue...")

        elif choice == "3":

            if last_results is None:

                print("\nNo scan results found.")
                input("\nPress Enter to continue...")

            else:

                generate_report(target, last_results)

                input("\nPress Enter to continue...")


        elif choice == "4":

            print("\nThank you for using CyberVA!")

            break


        else:

            print("\nInvalid Choice!")

            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
