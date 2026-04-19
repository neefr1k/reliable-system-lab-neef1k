import datetime

print("System OK")

with open("system.log", "a") as f:
    f.write("System started at " + str(datetime.datetime.now()) + "\n")