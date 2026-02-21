temperatures = [28, 32, 35, 40, 31, 33, 30]
counter=0
for index,i in enumerate(temperatures):
    if(i>=30 and i<40):
        counter+=1
    if(i==40):
        break
print(f"Hot Days before alert:{counter}")
print(f"Alert! Extreme temperature 40°C detected on Day {index+1}")
