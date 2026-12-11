with open("story.txt","r") as f :
    story = f.read()

# print(20*"=="  + "Fill the missing words in the story " + 20 *"==" )
# print(story)
words = set() # heere set is used to ignore duplicates

start_of_unknown_word = -1

target_start = "<"
target_end = ">"

for i ,char in enumerate(story) :
    if char == target_start :
        start_of_unknown_word  = i
        # print(start_of_word,"----",char)
        # loop continues with word and i increases and reaches '>' then i value of '>' is assigned to i 
    if char == target_end and start_of_unknown_word !=-1 :
        # print(start_of_word , "===",i+1,"====",char)
        word = story[start_of_unknown_word : i+1] # +1 is because in slicing last number is ignored 
        # print(word) 
        words.add(word)
        start_of_word = -1

print(words)

print(40*"==")

answers= {} #dictionary is used here for accsessing values using keys
for word in words :
    answer = input("Enter a word for " + word + " :")
    answers[word] =  answer

for word in words :
    story = story.replace(word , answers[word])

print(20 * "==" + "Final Story is " + 20 * "==")
print(story)