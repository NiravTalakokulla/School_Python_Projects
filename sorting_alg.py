#number sorter
numbers= [12,6,9,1,0,25,17,22,34]

for i in range(len(numbers)):
    for next in range(i+1,len(numbers)):
        if numbers[i]>numbers[next]:
            numbers[i],numbers[next] = numbers[next],numbers[i]
print(numbers)

# Alphabet Sorter
alphabet= ['apple','carrot','diamond','banana']

for i in range(len(alphabet)):
    for next in range(i+1,len(alphabet)):
        if alphabet[i]>alphabet[next]:
            alphabet[i],alphabet[next] = alphabet[next],alphabet[i]
print(alphabet)

    
