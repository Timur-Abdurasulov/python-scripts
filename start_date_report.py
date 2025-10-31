import csv
import datetime
import requests

FILE_URL = "https://storage.googleapis.com/gwg-content/gic215/employees-with-date.csv"


def get_start_date():
    """Interactively get the start date to query for."""

    print()
    print('Getting the first start date to query for.')
    print()
    print('The date must be greater than Jan 1st, 2018')
    year = int(input('Enter a value for the year: '))
    month = int(input('Enter a value for the month: '))
    day = int(input('Enter a value for the day: '))
    print()

    return datetime.datetime(year, month, day)


def get_file_lines(url):
    """Returns the lines contained in the file at the given URL"""

    # Download the file over the internet
    response = requests.get(url, stream=True)
    lines = []

    for line in response.iter_lines():
        lines.append(line.decode("UTF-8"))
    return lines


def get_same_or_newer(start_date, data):
    """Returns the employees that started on the given date, or the closest one."""
    global d
    reader = csv.reader(data[1:])
    print('data')
    for row in reader:
        row_date = datetime.datetime.strptime(row[3], '%Y-%m-%d')
        if row_date < start_date:
            continue
        name = str(row[0]) + ' ' + str(row[1])
        if row_date in d:
            d[row_date].append(name)
        else:
            d[row_date] = []
            d[row_date].append(name)
    return d


def list_newer(start_date):
    data = get_file_lines(FILE_URL)
    employees = get_same_or_newer(start_date, data)
    for i in employees:
        print("Started` on {}: {}".format(i.strftime("%b %d, %Y"), employees[i]))


d = dict()


def main():
    global d
    start_date = get_start_date()
    list_newer(start_date)


if __name__ == "__main__":
    main()
