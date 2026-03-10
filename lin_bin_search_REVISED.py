#Student Role Number Verification, using Binary Search
students = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
            11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
            21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
            31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
            41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
            51, 52, 53, 54, 55, 56, 57, 58, 59, 60,
            61, 62, 63, 64, 65, 66, 67, 68, 69, 70,
            71, 72, 73, 74, 75, 76, 77, 78, 79, 80,
            81, 82, 83, 84, 85, 86, 87, 88, 89, 90,
            91, 92, 93, 94, 95, 96, 97, 98, 99, 100,
            101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
            111, 112, 113, 114, 115, 116, 117, 118, 119, 120,
            121, 122, 123, 124, 125, 126, 127, 128, 129, 130,
            131, 132, 133, 134, 135, 136, 137, 138, 139, 140,
            141, 142, 143, 144, 145, 146, 147, 148, 149, 150]
find = 131
startIndex = 0
endIndex = len(students) - 1

while startIndex<= endIndex:
    midpoint = endIndex+startIndex//2 # the midpoint of the list

    if students[midpoint] == find: # if it is found at the midpoint
        print(f"Found at index {midpoint}")
        break

    if students[midpoint] > find: # if the midpoint position is greatear than 'find' it goes back 1 disregarding the other half
        endIndex = midpoint - 1
    else:
        startIndex = midpoint + 1 # if the midpoint position is less than the 'find' than it goes forward 1 disregarding the other half




# Online Shopping Order Lookup, using Linear Search
#linear search
#when list is unsorted I use Linear search
daily_orders = [
    10452, 10453, 10460, 10454, 10461, 10459, 10462, 10455, 10463, 10464,
    10470, 10466, 10471, 10465, 10472, 10468, 10473, 10467, 10474, 10469,
    10475, 10477, 10476, 10478, 10480, 10479, 10481, 10482, 10483, 10484]

find = 10454 #the number I am trying to find
counter = 0 # displays the position in where the number is found

for order in daily_orders: #loops through all the ids in book ids
    if order == find:
        print(f"It is found at index {counter}")
    else:
        counter = counter + 1 # moves on to the next position





# Game High Score Checker, Binary 
file = open('game_scores.txt','r')
line = file.readline()
game_scores = []
for line in file:
    line = line.strip()
    line = int(line)
    game_scores.append(line)
print(game_scores)


find = 20
startIndex = 0
endIndex = len(game_scores) - 1

while startIndex<= endIndex:
    midpoint = endIndex+startIndex//2 # the midpoint of the list

    if game_scores[midpoint] == find: # if it is found at the midpoint
        print(f"Found at index {midpoint}")
        break

    if game_scores[midpoint] > find: # if the midpoint position is greatear than 'find' it goes back 1 disregarding the other half
        endIndex = midpoint - 1
    else:
        startIndex = midpoint + 1 # if the midpoint position is less than the 'find' than it goes forward 1 disregarding the other half

# How does it reduce the search space? What it does to reduce the search space is by elimanating half of the list of being the potential number by trying to see if the midpoint is less than or greater than the number we are trying to find.




#Attendence System Card Scan Linear Search
file = open('card.txt','r')
line = file.readline()
attendence = []
for line in file:
    line = line.strip()
    line = int(line)
    attendence.append(line)

find = 20 #the number I am trying to find
counter = 0 # displays the position in where the number is found

for student_ID in attendence: #loops through all the ids in attendence
    if student_ID == find:
        print(f"It is found at Index {counter}")
    else:
        counter = counter + 1 # moves on to the next position

# The reason that I chose this is because since this is not in a sorted order it will not work for binary search therefore and regarding the fact that it is a small file linear search is more appropiate








