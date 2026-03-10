
file = open("input.dat", "r")
lines = file.readlines()   
total = 0
total_lines = len(lines)

for line in lines:
    total += int(line.strip())   

if total_lines == 0:
    print("This is a empty file")

print(f"The sum is {total}")
print(f"The average of everything is {total/total_lines}")
