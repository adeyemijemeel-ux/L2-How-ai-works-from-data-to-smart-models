from colorama import Fore, Style ,init
from textblob import TextBlob

init()

print(f"{Fore.BLUE} SENTIMENT SPY {Style.RESET_ALL}")
while True:
    text = input("Enter the sentence:")
    if text.lower() == "exit":
        print(f"{Fore.MAGENTA} Goodbye! {Style.RESET_ALL}")
        break
    if not text:
        continue
    blob = TextBlob(text).sentiment.polarity
    if blob > 0:
        print(f"positive sentence detected = {blob}")
    elif blob < 0:
        print(f"{Fore.RED} negative sentence detected = {blob} {Style.RESET_ALL}")    
    else:
        print(f"{Fore.YELLOW} neutral sentence detected = {blob} {Style.RESET_ALL}")

