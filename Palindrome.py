word = input("Enter a word: ")
arr = list(word)
is_palindrome = True 
# Check for palindrome
for i in range(len(arr) // 2):
    if arr[i] != arr[len(arr) - 1 - i]:
        is_palindrome = False 
        break
#Display result with the word
if is_palindrome:
    print(word, "is a palindrome")
else:
    print(word, "is a normal word")            