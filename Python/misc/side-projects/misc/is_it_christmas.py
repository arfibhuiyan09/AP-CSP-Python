"""Christmas Checker v1.2.0 // 12/25/26

Changelog:
v1.0.0 - 12/25/26 - Initial release
v1.0.1 - 12/25/26 - Fixed bug that hardcoded the script to only 2026 (12.25.26)
v1.1.0 - 12/25/26 - Added a time_zone map to map the user's timezone to accurately determine if its christmas
v1.2.0 - 12/25/26 - Added a input validation loop and try-except blocks that if the user enters a number like '12' it suggests to the user "did you mean '-12'?'"
v1.2.1 - 12/25/26 - Added a small f-string displaying the current date if today is not chirstmas

"""

from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def main():

    while True:

        time_zone = input("What's your timezone in UTC? (example UTC+2, UTC-4) ").strip().lower()

        timezone_map = {
            "utc-12": "Etc/GMT+12",
            "-12": "Etc/GMT+12",
            "utc-11": "Etc/GMT+11",
            "-11": "Etc/GMT+11",
            "utc-10": "Etc/GMT+10",
            "-10": "Etc/GMT+10",
            "utc-9": "Etc/GMT+9",
            "-9": "Etc/GMT+9",
            "utc-8": "Etc/GMT+8",
            "-8": "Etc/GMT+8",
            "utc-7": "Etc/GMT+7",
            "-7": "Etc/GMT+7",
            "utc-6": "Etc/GMT+6",
            "-6": "Etc/GMT+6",
            "utc-5": "Etc/GMT+5",
            "-5": "Etc/GMT+5",
            "utc-4": "Etc/GMT+4",
            "-4": "Etc/GMT+4",
            "utc-3": "Etc/GMT+3",
            "-3": "Etc/GMT+3",
            "utc-2": "Etc/GMT+2",
            "-2": "Etc/GMT+2",
            "utc-1": "Etc/GMT+1",
            "-1": "Etc/GMT+1",
            "utc": "Etc/GMT",
            "utc+0": "Etc/GMT",
            "+0": "Etc/GMT",
            "utc+1": "Etc/GMT-1",
            "+1": "Etc/GMT-1",
            "utc+2": "Etc/GMT-2",
            "+2": "Etc/GMT-2",
            "utc+3": "Etc/GMT-3",
            "+3": "Etc/GMT-3",
            "utc+4": "Etc/GMT-4",
            "+4": "Etc/GMT-4",
            "utc+5": "Etc/GMT-5",
            "+5": "Etc/GMT-5",
            "utc+6": "Etc/GMT-6",
            "+6": "Etc/GMT-6",
            "utc+7": "Etc/GMT-7",
            "+7": "Etc/GMT-7",
            "utc+8": "Etc/GMT-8",
            "+8": "Etc/GMT-8",
            "utc+9": "Etc/GMT-9",
            "+9": "Etc/GMT-9",
            "utc+10": "Etc/GMT-10",
            "+10": "Etc/GMT-10",
            "utc+11": "Etc/GMT-11",
            "+11": "Etc/GMT-11",
            "utc+12": "Etc/GMT-12",
            "+12": "Etc/GMT-12",
            "utc+13": "Etc/GMT-13",
            "+13": "Etc/GMT-13",
            "utc+14": "Etc/GMT-14",
            "+14": "Etc/GMT-14",
        }

        try:
            if time_zone in timezone_map:
                time_zone = timezone_map[time_zone]

            current_date = datetime.now(ZoneInfo(time_zone))
            formatted_date = current_date.strftime("%m.%d")

            if formatted_date == "12.25":
                print("it is Christmas!")
            else:
                print(f"is it not Christmas yet... Instead, it is currently {formatted_date}, NOT 12.25.")
            break
        except ZoneInfoNotFoundError:
            print("Sorry! That is an invalid UTC. Try again!")

            if time_zone.isdigit():
                if time_zone == "0":
                    print("Did you mean '+0'?\n")
                if time_zone < "0" and time_zone >= "-12":
                    print(f"Did you mean '+{time_zone}'?\n")
                if time_zone > "0" and time_zone <= "14":
                    print(f"Did you mean '-{time_zone}'?\n")
            


if __name__ == "__main__":
    main()