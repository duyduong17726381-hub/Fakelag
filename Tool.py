import os
import requests
import time
import re
import sys
import random

def setup():
    try:
        from colorama import Fore, Style, init
        init()
    except ImportError:
        os.system("pip install colorama requests")
        os.system(f"python {' '.join(sys.argv)}")
        sys.exit()

setup()
from colorama import Fore, Style

URL_MF = "https://www.mediafire.com/file/d127vb6amj6klxo/FAKE+LAG🔥.apk/file"
PATH_APK = "/sdcard/Download/fakelag.apk"
PKG = "com.itachi.ping"
ACT = "com.itachi.ping.MainActivity"
COLORS = [Fore.RED, Fore.GREEN, Fore.YELLOW, Fore.BLUE, Fore.MAGENTA, Fore.CYAN, Fore.WHITE]

def rainbow(text, delay=0.005):
    for char in text:
        color = random.choice(COLORS)
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(delay)
    print(Style.RESET_ALL)

def typing(text, color=Fore.WHITE, delay=0.1):
    for char in text:
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(delay)
    print(Style.RESET_ALL)

def show_skull():
    skull = r"""
               _.--""--._
              /  _    _  \
           _  ( (_\  /_) )  _
          (_\  \_//\_//_/  /_)
           \_\_/  _  \_/_/_/
            _/ <_>\_< > \_
           <___/  \_/  \___>
            \_,--------._/
              \   _|_   /
               \______/
                /    \
               (      )
                `----'
    """
    rainbow(skull)

def get_link(url):
    try:
        r = requests.get(url)
        m = re.search(r'href="(https?://download[^"]+\.apk)"', r.text)
        return m.group(1) if m else None
    except: return None

def download():
    typing("Connecting to Server...", Fore.YELLOW, 0.05)
    link = get_link(URL_MF)
    if not link: return False
    
    try:
        r = requests.get(link, stream=True)
        total = int(r.headers.get('content-length', 0))
        with open(PATH_APK, "wb") as f:
            current = 0
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
                current += len(chunk)
                done = int(25 * current / total)
                c = random.choice(COLORS)
                sys.stdout.write(f"\r{c}[{'#'*done}{'-'*(25-done)}] {current}/{total} bytes")
                sys.stdout.flush()
        print(f"\n{Fore.GREEN}Tải xong!{Style.RESET_ALL}")
        return True
    except: return False

def main():
    os.system("clear")
    
    typing("helo..........", Fore.GREEN, 0.15)
    time.sleep(0.5)
    
    rainbow("      <<< FAKE LAG >>>", delay=0.1)
    
    show_skull()
    time.sleep(1)

    if not os.path.exists("/sdcard/storage"):
        os.system("termux-setup-storage")

    if download():
        typing("Đang mở trình cài đặt...", Fore.CYAN, 0.05)
        os.system(f"termux-open {PATH_APK}")
        
        typing("Vui lòng xác nhận cài đặt. Đợi 20s để mở app...", Fore.MAGENTA, 0.05)
        time.sleep(20)
        
        os.system(f"am start -n {PKG}/{ACT}")

if __name__ == "__main__":
    main()
