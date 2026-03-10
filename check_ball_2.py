file = open("ball_status.txt","r")
line = file.readline()
file.close()

pressure = int(line.split(":")[1].strip())

capacity = 30
air = capacity - pressure
air2 = str(air)

file = open("ball_status.txt","a")
file.write("Ball Needs " + air2+" PSI" +"\n")
file.close()

if pressure == 0:
    print("The ball is FLAT")
elif pressure<capacity:
    print("The ball needs AIR")
else:
    print("The ball is FULL")


    
