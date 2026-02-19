import requests
from colorama import Fore, Back, Style, init
init()
def init_soc():
    soc_name = input("Enter the username: ")
    search_social_media(soc_name)

def search_social_media(username):
    platforms = {
        "GitHub"    : {
            "url"      : f"https://www.github.com/{username}",
            "not_found": ["not found"],
            "need_js"  : False
        },
        "Reddit"    : {
            "url"      : f"https://www.reddit.com/user/{username}",
            "not_found": ["nobody on reddit goes by that name", "page not found", "user not found"],
            "need_js"  : False
        },
        "Twitch"    : {
            "url"      : f"https://www.twitch.tv/{username}",
            "not_found": [],
            "need_js"  : True  # Twitch is JS rendered, requests is unreliable
        },
        "TikTok"    : {
            "url"      : f"https://www.tiktok.com/@{username}",
            "not_found": [],
            "need_js"  : True  # JS rendered
        },
        "Twitter/X" : {
            "url"      : f"https://www.twitter.com/{username}",
            "not_found": [],
            "need_js"  : True  # Requires login
        },
        "Pinterest" : {
            "url"      : f"https://www.pinterest.com/{username}",
            "not_found": ["user not found", "sorry, we couldn"],
            "need_js"  : False
        },
        "Snapchat"  : {
            "url"      : f"https://www.snapchat.com/add/{username}",
            "not_found": ["sorry, we couldn", "not found"],
            "need_js"  : False
        },
        "Instagram" : {
            "url"      : f"https://www.instagram.com/{username}",
            "not_found": [],
            "need_js"  : True  # Requires login
        },
        "YouTube"   : {
            "url"      : f"https://www.youtube.com/@{username}",
            "not_found": ["this page isn", "404"],
            "need_js"  : False
        },
        "Steam"     : {
            "url"      : f"https://steamcommunity.com/id/{username}",
            "not_found": ["the specified profile could not be found"],
            "need_js"  : False
        },
        "Spotify"   : {
            "url"      : f"https://open.spotify.com/user/{username}",
            "not_found": ["page not found", "couldn"],
            "need_js"  : False
        },
    }

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    print(f"\n[🔍] Searching for username: {username}\n")
    print("=" * 65)

    for platform, data in platforms.items():
        url      = data["url"]
        need_js  = data["need_js"]
        not_found = data["not_found"]

        # Skip JS-required platforms with a warning
        if need_js:
            print(f"[⚠️] {platform:<12} REQUIRES JS/LOGIN → Check manually: {url}")
            continue

        try:
            response = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
            page     = response.text.lower()

            if response.status_code == 404:
                print(Fore.RED + "[❌] {platform:<12} NOT FOUND")
            elif any(nf.lower() in page for nf in not_found):
                print(Fore.RED + "[❌] {platform:<12} NOT FOUND")
            elif response.status_code == 200:
                print(Fore.GREEN + "[✅] {platform:<12} FOUND     → {url}")
            elif response.status_code == 999:
                print(Fore.ORANGE + "[🔒] {platform:<12} BLOCKED   → Bot protection active")
            else:
                print(Fore.ORANGE + "[⚠️] {platform:<12} UNKNOWN   → Status: {response.status_code}")

        except requests.exceptions.Timeout:
            print(f"[⏱️] {platform:<12} TIMEOUT")
        except requests.exceptions.ConnectionError:
            print(f"[🚫] {platform:<12} CONNECTION ERROR")

    print("=" * 65)
    print("\n[ℹ️] JS/LOGIN platforms cannot be checked accurately without Selenium.")
    print("[ℹ️] For those, verify the links manually.\n")