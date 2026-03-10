#linear search
#when list is unsorted I use Linear search
book_ids = [142634,123456,789654,120333,567465]
find = 123456 #the number I am trying to find
counter = 0 # displays the position in where the number is found

for id in book_ids: #loops through all the ids in book ids
    if id == find:
        print(f"It is found at index {counter}")
    else:
        counter = counter + 1 # moves on to the next position
# Binary search, and is used when the list is sorted as you need to know whether something is greater than or eqaul to than another
book_ids_2 = [123454,123455,123456,123457,123458]
find = 123457
startIndex = 0
endIndex = len(book_ids_2) - 1

while startIndex<= endIndex:
    midpoint = endIndex+startIndex//2 # the midpoint of the list

    if book_ids_2[midpoint] == find: # if it is found at the midpoint
        print(f"Found at index {midpoint}")
        break

    if book_ids_2[midpoint] > find: # if the midpoint position is greatear than 'find' it goes back 1 disregarding the other half
        endIndex = midpoint - 1
    else:
        startIndex = midpoint + 1 # if the midpoint position is less than the 'find' than it goes forward 1 disregarding the other half







