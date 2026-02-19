from colorama import Fore, Back, Style, init
import os
from Soci import init_soc
from Trace import trace_ip
from virus_builder import virus_builder
from DiscordTools import options_dc_T
init()

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def banner():
    print(Fore.RED + """  ___ ___                __   .__                   __                .__          
  /   |   \_____    ____ |  | _|__| ____    ____   _/  |_  ____   ____ |  |   ______
 /    ~    \__  \ _/ ___\|  |/ /  |/    \  / ___\  \   __\/  _ \ /  _ \|  |  /  ___/
 \    Y    // __ \\  \___|    <|  |   |  \/ /_/  >  |  | (  <_> |  <_> )  |__\___ \ 
  \___|_  /(____  /\___  >__|_ \__|___|  /\___  /   |__|  \____/ \____/|____/____  >
        \/      \/     \/     \/       \//_____/                                 \/ 
        
                    Version: 0.0.1 - Beta | Made by: HappyHookTeam""" + Style.RESET_ALL)

def options():
    print(Fore.YELLOW + """
┌――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――┐
│    1. Social Engineer Tools    2. TraceIP  3. Discord Tools    4. Virus Builder      │
│                                    0. Exit                                           │
└――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――――┘
    """ + Style.RESET_ALL)

def main():
    while True:
        clear()
        banner()
        options()

        chose = input(Fore.CYAN + "Select an option: " + Style.RESET_ALL)

        if chose == "1":
            clear()
            init_soc()
        elif chose == "2":
            clear()
            trace_ip()
        elif chose == "3":
            clear()
            options_dc_T()
        elif chose == "4":
            clear()
            init_vis()
        elif chose == "0":
            clear()
            print(Fore.RED + "Goodbye!" + Style.RESET_ALL)
            break
        else:
            print(Fore.RED + "Invalid option, try again." + Style.RESET_ALL)

        os.system("pause")

main()