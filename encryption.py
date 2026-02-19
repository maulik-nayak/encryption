import random
char = "qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM"

def code (msg):
    words = msg.split()
    ans = ""
    # r1 = random.sample(char, 3)
    # r2 = random.sample(char, 3)
    for word in words:
        r1 = ''.join(random.choices(char, k=3))
        r2 = ''.join(random.choices(char, k=3))
        if len(word) < 4:
            ans =f"{ans} {word[::-1]}"
        else:
            ans =f"{ans} {r1}{word[1:]}{word[0]}{r2}"
    print(ans)
def decode(msg):
    words = msg.split()
    ans = ""
    for word in words:
        if len(word) < 4:
            ans=f"{ans} {word[::-1]}"
        else :
            ans=f"{ans} {word[-4]}{word[3:-4]}"
    print(ans)


mode = input("Do you wanna \"Code\" or \"Decode\": ")
msg = input("Enter your message: ")

# if mode.lower == "code":
if mode.lower() == "code":
    print("Coding . . .")
    code(msg)
elif mode.lower() == "decode":
    print("Decoding . . .")
    decode(msg)
else :
    print("Invalid Input, please enter CODE or DECODE")

print("Thank you for using Malum's script! Comment feedbacks on GITHUB")