import datetime as dt
from calendar import *
def year(x):
    print(calendar(x, 3, 1, 8, 3))
year2 = dt.datetime.now().year
year(year2)
more = input("Do you have appointment? (yes/no): ")
time = input("How many appointments do you have? : ")
Repeat = more.lower() == "yes"
for i in range(int(time)):
    appointment = input("Enter your appointment date (yy/mm/dd): ")
    if appointment.lower() == "no":
      print("No appointment scheduled.")
    else:
        print("Appointment scheduled for:", appointment)
        year, month, day = map(int, appointment.split('/'))
    appointment_date = dt.datetime(year, month, day)
    today = dt.datetime.now()
    days_until = (appointment_date - today).days
    if days_until >= 0:
        print(f"Your appointment is in {days_until} days.")
    else:
        print(f"The appointment date has passed {days_until * -1} days ago.")
    
print("Thank you for using the appointment scheduler.")