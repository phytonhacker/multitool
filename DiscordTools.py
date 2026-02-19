# DiscordTools.py
from colorama import Fore, Back, Style, init
import requests
import os

init()

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def options_dc_T():
    print(Fore.CYAN + """
┌――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――┐
│         1. Check Token         2. Unfriend All                                       │
│         3. Spam                4. Token Info                                         │
│                                0. Back                                               │
└――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――┘
    """ + Style.RESET_ALL)

def check_token(token):
    headers = {
        "Authorization": token,
        "Content-Type" : "application/json",
        "User-Agent"   : "Mozilla/5.0"
    }
    try:
        response = requests.get("https://discord.com/api/v9/users/@me", headers=headers)

        if response.status_code == 200:
            data = response.json()
            print(Fore.GREEN + f"""
╔══════════════════════════════════════════════════╗
║            TOKEN IS VALID ✅                     ║
╠══════════════════════════════════════════════════╣
║  Username  : {data.get('username', 'N/A'):<35}║
║  ID        : {data.get('id', 'N/A'):<35}║
║  Email     : {data.get('email', 'N/A'):<35}║
║  Phone     : {str(data.get('phone', 'N/A')):<35}║
║  Verified  : {str(data.get('verified', 'N/A')):<35}║
║  MFA       : {str(data.get('mfa_enabled', 'N/A')):<35}║
║  Nitro     : {str(bool(data.get('premium_type'))):<35}║
╚══════════════════════════════════════════════════╝
            """ + Style.RESET_ALL)
        elif response.status_code == 401:
            print(Fore.RED + "[❌] Invalid Token." + Style.RESET_ALL)
        else:
            print(Fore.YELLOW + f"[⚠️] Unknown response: {response.status_code}" + Style.RESET_ALL)

    except requests.exceptions.ConnectionError:
        print(Fore.RED + "[🚫] Connection error." + Style.RESET_ALL)

def unfriend_all(token):
    headers = {
        "Authorization": token,
        "Content-Type" : "application/json"
    }
    try:
        response = requests.get("https://discord.com/api/v9/users/@me/relationships", headers=headers)
        if response.status_code == 200:
            friends = response.json()
            if not friends:
                print(Fore.YELLOW + "[⚠️] No friends found." + Style.RESET_ALL)
                return
            for friend in friends:
                fid  = friend["id"]
                name = friend["user"]["username"]
                r    = requests.delete(f"https://discord.com/api/v9/users/@me/relationships/{fid}", headers=headers)
                if r.status_code == 204:
                    print(Fore.GREEN + f"[✅] Unfriended: {name}" + Style.RESET_ALL)
                else:
                    print(Fore.RED + f"[❌] Failed to unfriend: {name}" + Style.RESET_ALL)
        else:
            print(Fore.RED + "[❌] Invalid Token or error." + Style.RESET_ALL)
    except requests.exceptions.ConnectionError:
        print(Fore.RED + "[🚫] Connection error." + Style.RESET_ALL)

def init_DC_T():
    while True:
        clear()
        print(Fore.RED + """________  .___                              .___ ___________           .__          
\______ \ |   | ______ ____  ___________  __| _/ \__    ___/___   ____ |  |   ______
 |    |  \|   |/  ___// ___\/  _ \_  __ \/ __ |    |    | /  _ \ /  _ \|  |  /  ___/
 |    `   \   |\___ \\  \__(  <_> )  | \/ /_/ |    |    |(  <_> |  <_> )  |__\___ \ 
/_______  /___/____  >\___  >____/|__|  \____ |    |____| \____/ \____/|____/____  >
        \/         \/     \/                 \/                                  \/ 
                    Discord Tools | Made by Happy Hook Team
                            version: 0.0.1
    """ + Style.RESET_ALL)

        options_dc_T()

        choice = input(Fore.CYAN + "Select an option: " + Style.RESET_ALL).strip()

        if choice == "1":
            clear()
            token = input(Fore.CYAN + "Enter Discord Token: " + Style.RESET_ALL).strip()
            check_token(token)
            os.system("pause")

        elif choice == "2":
            clear()
            token = input(Fore.CYAN + "Enter Discord Token: " + Style.RESET_ALL).strip()
            confirm = input(Fore.RED + "Are you sure? This will unfriend EVERYONE. (y/n): " + Style.RESET_ALL)
            if confirm.lower() == "y":
                unfriend_all(token)
            os.system("pause")

        elif choice == "3":
            print(Fore.YELLOW + "[⚠️] Spam - Coming Soon" + Style.RESET_ALL)
            os.system("pause")

        elif choice == "4":
            print(Fore.YELLOW + "[⚠️] Token Info - Coming Soon" + Style.RESET_ALL)
            os.system("pause")

        elif choice == "0":
            break

        else:
            print(Fore.RED + "[❌] Invalid option." + Style.RESET_ALL)
            os.system("pause")