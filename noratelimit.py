#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# RaisoTool v13.0 - THE LEGEND MODE
# Optimized for 256+ Unique Messages & Zero NameErrors

import os
import requests
import threading
import random
import time
from colorama import init, Fore

init(autoreset=True)

# تعريف كامل للألوان لإصلاح الأخطاء التي ظهرت في صورك (LR, RESET, etc.)
R = Fore.RED
G = Fore.GREEN
Y = Fore.YELLOW
C = Fore.CYAN
W = Fore.WHITE
LR = Fore.LIGHTRED_EX
LG = Fore.LIGHTGREEN_EX
LY = Fore.LIGHTYELLOW_EX
LC = Fore.LIGHTCYAN_EX
RESET = Fore.RESET

def banner():
    os.system('clear')
    print(f"""{R}
┌──────────────────────────────────────┐
│   RAISOTOOL v13.0 - LEGEND MODE      │
│    {W}PRO STATUS: 256 UNIQUE MESSAGES{R}   │
└──────────────────────────────────────┘{RESET}""")

def send_request(url, headers, payload, count):
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=5)
        if r.status_code == 200:
            # عرض جزء بسيط من الرسالة للتأكد من التنوع
            print(f"{W}[{count:04d}] {LG}LEGEND-SEND ➤ {LY}{payload['content'][:30]}...{RESET}")
        elif r.status_code == 429:
            # قراءة وقت الانتظار من ديسكورد والانتظار التلقائي
            retry_after = r.json().get('retry_after', 2)
            print(f"{R}!!! RATE LIMIT: Waiting {retry_after}s...{RESET}")
            time.sleep(retry_after)
    except:
        pass

def start_spam(token, channel_id, mention, messages):
    url = f"https://discord.com/api/v10/channels/{channel_id}/messages"
    headers = {"Authorization": token, "Content-Type": "application/json"}
    count = 0
    
    print(f"\n{LC}LEGEND MODE ACTIVE WITH {len(messages)} MESSAGES!{RESET}\n")
    
    while True:
        count += 1
        # اختيار رسالة عشوائية من الـ 256 رسالة لكسر النمط
        current_msg = random.choice(messages)
        payload = {"content": f"{mention}{current_msg}"}
        
        t = threading.Thread(target=send_request, args=(url, headers, payload, count))
        t.daemon = True
        t.start()
        
        # مع 256 رسالة، يمكنك استخدام سرعة عالية جداً
        time.sleep(0.12)

def main():
    banner()
    token = input(f"{W}Token: {G}").strip()
    channel_id = input(f"{W}Channel ID: {C}").strip()
    m_id = input(f"{W}Mention ID: {LY}").strip()
    
    print(f"\n{LC}Enter your 256 messages (type 'done' when finished):")
    user_msgs = []
    while True:
        m = input(f" {W}➤ {RESET}").strip()
        if m.lower() == 'done':
            if len(user_msgs) < 1: continue
            break
        if m: user_msgs.append(m)
    
    mention = f"<@{m_id}> " if m_id else ""
    
    print(f"\n{LR}TOTAL UNIQUE MESSAGES LOADED: {len(user_msgs)}{RESET}")
    print(f"{LR}PRESS ENTER TO START THE LEGEND ATTACK...{RESET}")
    input()
    start_spam(token, channel_id, mention, user_msgs)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{R}Stopped.")

