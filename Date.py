
import calendar

#print a specific month
print(calendar.month(2026, 4))


#print an entire year
print(calendar.calendar(2026))


#print the current month Automatically
from datetime import datetime

now = datetime.now()
print(calendar.month(now.year, now.month))