import random
import string
import time
import os
from datetime import datetime

BLUE = "\033[94m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"

os.system("cls" if os.name == "nt" else "clear")

print(BOLD + BLUE + """
██████╗  ██████╗     ████████╗ ██████╗  ██████╗ ██╗     
██╔══██╗██╔═══██╗    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     
██████╔╝██║   ██║       ██║   ██║   ██║██║   ██║██║     
██╔══██╗██║   ██║       ██║   ██║   ██║██║   ██║██║     
██║  ██║╚██████╔╝       ██║   ╚██████╔╝╚██████╔╝███████╗
╚═╝  ╚═╝ ╚═════╝        ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝
""" + RESET)

print(BLUE + "                RO TOOL\n" + RESET)

input(BLUE + "[+] Bot Token: " + RESET)
input(BLUE + "[+] TikTok Username: " + RESET)

print(BLUE + "\n[~] Initializing engine..." + RESET)
time.sleep(1)
print(BLUE + "[~] Loading modules..." + RESET)
time.sleep(1)
print(BLUE + "[~] Generating records...\n" + RESET)
time.sleep(1)

domains = [
    "gmail.com", "outlook.com", "yahoo.com",
    "proton.me", "icloud.com", "hotmail.com"
]

countries = ["SA", "AE", "KW", "QA", "BH"]

def rand_user():
    return ''.join(random.choices(string.ascii_lowercase, k=6)) + "_" + str(random.randint(10,99))

def rand_email(user):
    return f"{user}.{random.randint(10,999)}@{random.choice(domains)}"

def rand_phone():
    return "+9665" + ''.join(random.choices(string.digits, k=8))

def rand_ip():
    return ".".join(str(random.randint(1,255)) for _ in range(4))

def rand_token():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=14))

for i in range(1, 601):
    user = rand_user()
    print(RED + f"[{i:03}]")
    print("User      :", user)
    print("Email     :", rand_email(user))
    print("Phone     :", rand_phone())
    print("IP        :", rand_ip())
    print("Country   :", random.choice(countries))
    print("Token     :", rand_token())
    print("Created   :", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("-" * 30 + RESET)
    time.sleep(0.01)

print(BLUE + "\n[✓] 600 Records Generated.")
print("[✓] RO TOOL Finished." + RESET)
