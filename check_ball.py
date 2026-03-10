file = open("ball_status.txt","r")
line = file.readline()
file.close()

pressure = int(line.split(":")[1].strip())

capacity = 30
air = capacity - pressure
air2 = str(air)

file = open("ball_status.txt","a")
file.write("Ball Needs " + air2+" PSI" +"\n")

if pressure == 0:
    print("The ball is FLAT")
elif pressure<capacity:
    print("The ball needs AIR")
elif pressure>30:
    print("The ball is over inflated.")
else:
    print("The ball is FULL")

if air2 == 0:
    file = open("ball_status.txt","r")
    file.close()
else:
    ask_user_pressure = input("Do you want to fill up the ball('y' for yes and 'n' for no)? ")
    if ask_user_pressure == 'y':
        file.write("The pressure has been updated, the ball is now filled to 30 PSI")
    else:
        file.write("")
file.close()






    
