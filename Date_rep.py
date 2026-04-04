
import calendar
import datetime

#Get current year and month
now = datetime.datetime.now()
year = now.year
month = now.month

#Get the calendar for the current month
month_calendar = calendar.month(year, month)
print(month_calendar)
