choice= input("if you want to input your word press 'w' and if you want the text file press 't': ")
if choice == 'w':
    word = input("Enter a word: ").lower()
    pair_count = 0

    for i in range(len(word) - 1):
        if word[i] == word[i+1]:
            pair_count += 1
    print(f"There are {pair_count} pair(s)")

elif choice == 't':
    file = open("letter.txt","r")
    line = file.readline()
    file.close()
    pair_count = 0

    for i in range(len(line)-1):
        if line[i] == line[i+1]:
            pair_count+=1
    print(f"There are {pair_count} pair(s) in the file")
    