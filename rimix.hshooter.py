import os
import sys
import time

# কালার কোড
RED = '\033[1;31m'
GREEN = '\033[1;32m'
YELLOW = '\033[1;33m'
CYAN = '\033[1;36m'
BLUE = '\033[1;34m'
RESET = '\033[0m'

def clear():
    os.system('clear')

def main_menu():
    while True:
        clear()
        print(f"{RED}===================================================={RESET}")
        print(f"{CYAN}")
        print("  _____ _____ __  __ _____ __  __    _    _    _  ___   ___ _____ _____ ____  ")
        print(" |  _  |_   _|  \/  |_   _|  \/  |  | |  | |  | |/ _ \ / _ \_   _| ____|  _ \ ")
        print(" | |_) | | | | |\/| | | | | |\/| |  | |__| |__| | | | | | | || | |  _| | |_) |")
        print(" |  _ <  | | | |  | | | | | |  | |  |  __  |  __| | |_| | |_| || | | |___|  _  /")
        print(" |_| \_\ |_| |_|  |_| |_| |_|  |_|  |_|  |_|_|   \___/ \___/ |_| |_____|_| \_\\")
        print(f"{RESET}")
        print(f"{YELLOW}       Tool Name : RIMIX-H-SHOOTER                          {RESET}")
        print(f"{YELLOW}       Developer : MARUF HASAN                              {RESET}")
        print(f"{RED}===================================================={RESET}")
        print()
        print(f"{GREEN}[1]{RESET} Termux Setup & Requirements")
        print(f"{GREEN}[2]{RESET} Update Packages")
        print(f"{GREEN}[3]{RESET} Install Useful Tools (Git, Python, Curl, etc.)")
        print(f"{GREEN}[4]{RESET} System Information")
        print(f"{GREEN}[5]{RESET} Developer Contact / Social Links")
        print(f"{GREEN}[0]{RESET} Exit / Quit")
        print()
        
        choice = input(f"{CYAN}Choose an option [0-5]: {RESET}")
        
        if choice == '1':
            print(f"{YELLOW}[+] Setting up Termux storage and basic requirements...{RESET}")
            os.system('termux-setup-storage')
            os.system('pkg update -y && pkg upgrade -y')
            print(f"{GREEN}[✓] Setup completed successfully!{RESET}")
            input("\nPress Enter to continue...")
        elif choice == '2':
            print(f"{YELLOW}[+] Updating packages...{RESET}")
            os.system('pkg update -y && pkg upgrade -y')
            print(f"{GREEN}[✓] Packages updated successfully!{RESET}")
            input("\nPress Enter to continue...")
        elif choice == '3':
            print(f"{YELLOW}[+] Installing tools (Git, Python, Curl, Wget, Nano)...{RESET}")
            os.system('pkg install git python curl wget nano -y')
            print(f"{GREEN}[✓] Installation completed!{RESET}")
            input("\nPress Enter to continue...")
        elif choice == '4':
            print(f"{CYAN}=================================={RESET}")
            print(f"{CYAN}          SYSTEM INFO             {RESET}")
            print(f"{CYAN}=================================={RESET}")
            os.system('uname -a')
            print(f"Current User: {os.getlogin() if hasattr(os, 'getlogin') else 'Termux User'}")
            print(f"{CYAN}=================================={RESET}")
            input("\nPress Enter to go back to main menu...")
        elif choice == '5':
            print(f"{BLUE}=================================={RESET}")
            print(f"{YELLOW} Tool   : RIMIX-H-SHOOTER{RESET}")
            print(f"{YELLOW} Author : MARUF HASAN{RESET}")
            print(f"{YELLOW} GitHub : https://github.com/H-SHOOTER{RESET}")
            print(f"{YELLOW} Email  : muttakinahmedmaruf7@gmail.com{RESET}")
            print(f"{BLUE}=================================={RESET}")
            input("\nPress Enter to go back to main menu...")
        elif choice == '0':
            print(f"{RED}Exiting RIMIX-H-SHOOTER. Goodbye!{RESET}")
            sys.exit(0)
        else:
            print(f"{RED}[!] Invalid option! Please select between 0 to 5.{RESET}")
            time.sleep(2)

if __name__ == '__main__':
    main_menu()
