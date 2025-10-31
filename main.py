# -------------------------
# import re
# email = "example@gmail.c"
# print(re.match(r'\w+@\w+\.\w+', email))
#
# time = "24:60"
# print(re.match(r'[0-2][0-3]:[0-5][0-9]', time))
#
# print(re.match(r'\w+@\w+\.\w+', email) and re.match(r'[0-2][0-3]:[0-5][0-9]', time))
#
# name = 'abd@qa.qa'
# print(name[:-6])

# -------------------------------
# import requests
# import json
# import cProfile
#
# with cProfile.Profile() as pr:
#     r = requests.get("https://www.cbr-xml-daily.ru/latest.js")
#     dict = json.loads(r.text)
#     print(dict['rates']['AUD'])
# pr.print_stats()

# -------------------------------

# import requests
# import json
# import time
#
# start_time = time.perf_counter()
# r = requests.get("https://www.cbr-xml-daily.ru/latest.js")
# d = json.loads(r.text)
# print(f"AUD value: {d['rates']['AUD']}")
# end_time = time.perf_counter()
# execution_time = end_time - start_time
# print(execution_time)

# -------------------------------
