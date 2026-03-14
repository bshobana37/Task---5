from datetime import datetime

date = datetime.now()

extract_date = lambda d: (d.year, d.month, d.day)

print(extract_date(date))
