from textblob import TextBlob
import colorama
from colorama import Fore,Style


print(f"{Fore.CYAN}Welcome to the sentiment analyse{Style.RESET_ALL} ")
x=input(f"{Fore.GREEN}Enter your name:{Style.RESET_ALL} ")
if not x:
    x="mystery agent"
print(f"Welcome agent {x}")

print("I will analyse your text to see the polarity")
c=input("Enter here: ").strip().lower()

p=TextBlob(c).sentiment.polarity

if p>0.25:
    print(f"Polarity is {p}, and it is positive😊")
elif p<-0.25:
    print(f"Polarity is {p}, and it is negative😭")
else:
    print(f"Polarity is {p}, and it is neutral😑")