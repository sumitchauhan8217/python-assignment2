# 1 Using datetime, ​​add a week and 12 hours to a date.  Given date: March 22, 2020, at 10:00 AM. print original date time and new date time
from datetime import datetime, timedelta
original_date = datetime(2020, 3, 22, 10, 0)
print("Original Date & Time:", original_date)

new_date = original_date + timedelta(weeks=1, hours=12)
print("New Date & Time:", new_date)

# 2 Code to get the dates of yesterday, today, and tomorrow.
from datetime import datetime, timedelta
today = datetime.now().date()
print("Today:", today)

yesterday = today - timedelta(days=1)
print("Yesterday:", yesterday)

tomorrow = today + timedelta(days=1)
print("Tomorrow:", tomorrow)

# 3 Write a code snippet using os module, to get the current working directory and print and create a folder “test”. List all the files and folders in the current working directory and remove the directory “test” that was created.
import os
cwd = os.getcwd()
print("Current Working Directory:", cwd)
os.mkdir("test")
print("Folder 'test' created.")
items = os.listdir(cwd)
print("Files and Folders in CWD:", items)
os.rmdir("test")
print("Folder 'test' removed.")

# 4 Write a Python program to rename a file from old_name.txt to new_name.txt.
import os
old_name = "old_name.txt"
new_name = "new_name.txt"
if os.path.exists(old_name):
    os.rename(old_name, new_name)
    print(f"File renamed from {old_name} to {new_name}")
else:
    print(f"{old_name} does not exist.")

# 5 Create a file and Write a Python program to get the size of a file named example.txt
import os
with open("example.txt", "w") as file:
    file.write("Hello, this is an example file.\nIt has multiple lines.\n")
file_size = os.path.getsize("example.txt")
print(f"Size of 'example.txt': {file_size} bytes")

# 6 Convert the string "Feb 25 2020 4:20PM" into a Python datetime object
# O/P: 2020-02-25 16:20:00
from datetime import datetime

date_str = "Feb 25 2020 4:20PM"

date_obj = datetime.strptime(date_str, "%b %d %Y %I:%M%p")

print(date_obj)

# 7 Subtract 7 days from the date 2025-02-25 and print the result.
# O/P: New date: 2025-02-18
from datetime import datetime, timedelta

date_str = "2025-02-25"
date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()

new_date = date_obj - timedelta(days=7)

print("New date:", new_date)

# 8 Format the date 2020-02-25 as "Tuesday 25 February 2020"
from datetime import datetime
date_str = "2020-02-25"
date_obj = datetime.strptime(date_str, "%Y-%m-%d")

formatted_date = date_obj.strftime("%A %d %B %Y")
print(formatted_date)






