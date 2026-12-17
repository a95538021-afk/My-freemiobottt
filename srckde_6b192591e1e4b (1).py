#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# ╔═══════════════════════════════════════════════════════════════════╗
# ║  ░██████╗░██████╗░░█████╗░███╗░░██╗░██████╗░███████╗██████╗░     ║
# ║  ██╔════╝░██╔══██╗██╔══██╗████╗░██║██╔════╝░██╔════╝██╔══██╗    ║
# ║  ██║░░██╗░██████╔╝███████║██╔██╗██║██║░░██╗░█████╗░░██████╔╝    ║
# ║  ██║░░╚██╗██╔══██╗██╔══██║██║╚████║██║░░╚██╗██╔══╝░░██╔══██╗    ║
# ║  ╚██████╔╝██║░░██║██║░░██║██║░╚███║╚██████╔╝███████╗██║░░██║    ║
# ║  ░╚═════╝░╚═╝░░╚═╝╚═╝░░╚═╝╚═╝░░╚══╝░╚═════╝░╚══════╝╚═╝░░╚═╝    ║
# ║                                      ████████╗██╗░░██╗███████╗   ║
# ║                                      ╚══██╔══╝██║░░██║██╔════╝   ║
# ║                                         ██║░░░███████║█████╗░░   ║
# ║                                         ██║░░░██╔══██║██╔══╝░░   ║
# ║                                         ██║░░░██║░░██║███████╗   ║
# ║                                         ╚═╝░░░╚═╝░░╚═╝╚══════╝   ║
# ║                                                                    ║
# ║              ██████╗░███████╗██████╗░░█████╗░██████╗░████████╗   ║
# ║              ██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔══██╗╚══██╔══╝   ║
# ║              ██████╔╝█████╗░░██████╔╝██║░░██║██████╔╝░░░██║░░░   ║
# ║              ██╔══██╗██╔══╝░░██╔══██╗██║░░██║██╔══██╗░░░██║░░░   ║
# ║              ██║░░██║███████╗██║░░██║╚█████╔╝██║░░██║░░░██║░░░   ║
# ║              ╚═╝░░╚═╝╚══════╝╚═╝░░╚═╝░╚════╝░╚═╝░░╚═╝░░░╚═╝░░░   ║
# ╚═══════════════════════════════════════════════════════════════════╝
# ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
# ░█▀▀░█▀█░█▀▄░█▀▀░█░█░░░█▀▀░█▀█░█▄█░█▀█░█░░░█▀▀░▀█▀░█▀▀░░░░░░░░░░░░
# ░█░░░█░█░█░█░█▀▀░▄▀▄░░░█░░░█░█░█░█░█▀▀░█░░░█▀▀░░█░░█▀▀░░░░░░░░░░░░
# ░▀▀▀░▀▀▀░▀▀░░▀▀▀░▀░▀░░░▀▀▀░▀▀▀░▀░▀░▀░░░▀▀▀░▀▀▀░░▀░░▀▀▀░░░░░░░░░░░░
# ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░

import os
import sys
import time
import json
import random
import hashlib
import asyncio
import base64
import pickle
from datetime import datetime
from telethon import TelegramClient, functions, types
from telethon.errors import FloodWaitError, SessionPasswordNeededError
from telethon.sessions import StringSession
from prettytable import PrettyTable
from colorama import init, Fore, Style

init(autoreset=True)

# ░█████╗░░█████╗░██╗░░░░░░█████╗░██████╗░░██████╗
# ██╔══██╗██╔══██╗██║░░░░░██╔══██╗██╔══██╗██╔════╝
# ██║░░╚═╝██║░░██║██║░░░░░██║░░██║██████╦╝╚█████╗░
# ██║░░██╗██║░░██║██║░░░░░██║░░██║██╔══██╗░╚═══██╗
# ╚█████╔╝╚█████╔╝███████╗╚█████╔╝██████╦╝██████╔╝
# ░╚════╝░░╚════╝░╚══════╝░╚════╝░╚═════╝░╚═════╝░

C = Fore.CYAN
G = Fore.GREEN
Y = Fore.YELLOW
R = Fore.RED
M = Fore.MAGENTA
RESET = Style.RESET_ALL

VERSION = "3.3.7"
CONFIG_FILE = ".void_core"

ELEMENTS = [
    "𝔫𝔢𝔵𝔲𝔰", "𝔳𝔬𝔦𝔡", "𝔠𝔶𝔭𝔥𝔢𝔯", "𝔢𝔠𝔩𝔦𝔭𝔰𝔢", "𝔞𝔟𝔶𝔰𝔰",
    "𝔫𝔢𝔠𝔯𝔬𝔫", "𝔰𝔥𝔞𝔡𝔬𝔴", "𝔠𝔥𝔞𝔬𝔰", "𝔭𝔥𝔞𝔫𝔱𝔬𝔪", "𝔫𝔦𝔤𝔥𝔱"
]

REPORT_METHODS = {
    "1": {"name": "𝕊ℙ𝔸𝕄", "code": "spam", "desc": "⟫ garbage collector"},
    "2": {"name": "ℙ𝕆ℝℕ", "code": "pornography", "desc": "⟫ adult content purge"},
    "3": {"name": "𝕍𝕀𝕆𝕃𝔼ℕℂ𝔼", "code": "violence", "desc": "⟫ violent content"},
    "4": {"name": "ℂℍ𝕀𝕃𝔻 𝔸𝔹𝕌𝕊𝔼", "code": "child_abuse", "desc": "⟫ instant freeze protocol"},
    "5": {"name": "ℙ𝔼ℝ𝕊𝕆ℕ𝔸𝕃 𝔻𝔸𝕋𝔸", "code": "personal_data", "desc": "⟫ privacy violation"}
}

# ███████╗██╗░░░░░███████╗███╗░░░███╗███████╗███╗░░██╗████████╗░██████╗
# ██╔════╝██║░░░░░██╔════╝████╗░████║██╔════╝████╗░██║╚══██╔══╝██╔════╝
# █████╗░░██║░░░░░█████╗░░██╔████╔██║█████╗░░██╔██╗██║░░░██║░░░╚█████╗░
# ██╔══╝░░██║░░░░░██╔══╝░░██║╚██╔╝██║██╔══╝░░██║╚████║░░░██║░░░░╚═══██╗
# ███████╗███████╗███████╗██║░╚═╝░██║███████╗██║░╚███║░░░██║░░░██████╔╝
# ╚══════╝╚══════╝╚══════╝╚═╝░░░░░╚═╝╚══════╝╚═╝░░╚══╝░░░╚═╝░░░╚═════╝░

class VoidCrypt:
    @staticmethod
    def encode(data):
        return base64.b64encode(pickle.dumps(data)).decode()
    
    @staticmethod
    def decode(data):
        return pickle.loads(base64.b64decode(data.encode()))

class VoidEngine:
    def __init__(self):
        self.client = None
        self.entity = None
        self.session_string = None
        self.initialized = False
        self.api_id = None
        self.api_hash = None
        self.load_session()
        
    def load_session(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, 'r') as f:
                    encrypted = f.read()
                    config = VoidCrypt.decode(encrypted)
                    self.session_string = config.get('session')
                    self.api_id = config.get('api_id')
                    self.api_hash = config.get('api_hash')
                print(f"{G}[✓] void core initialized{RESET}")
            except:
                pass
                
    def save_session(self, session_string, api_id, api_hash):
        config = {
            'session': session_string,
            'api_id': api_id,
            'api_hash': api_hash,
            'timestamp': time.time()
        }
        encrypted = VoidCrypt.encode(config)
        with open(CONFIG_FILE, 'w') as f:
            f.write(encrypted)
        os.chmod(CONFIG_FILE, 0o600)
        self.session_string = session_string
        self.api_id = api_id
        self.api_hash = api_hash
        
    async def initialize(self):
        if self.session_string and self.api_id and self.api_hash:
            try:
                self.client = TelegramClient(StringSession(self.session_string), self.api_id, self.api_hash)
                await self.client.connect()
                if await self.client.is_user_authorized():
                    self.entity = await self.client.get_me()
                    self.initialized = True
                    return True
            except:
                pass
        return await self._fresh_start()
        
    async def _fresh_start(self):
        print(f"\n{C}╔{'═'*50}╗{RESET}")
        print(f"{C}║{M}⚡ 𝕧𝕠𝕚𝕕 𝕒𝕔𝕥𝕚𝕧𝕒𝕥𝕚𝕠𝕟 𝕡𝕣𝕠𝕥𝕠𝕔𝕠𝕝 ⚡{C}║{RESET}")
        print(f"{C}╚{'═'*50}╝{RESET}\n")
        
        print(f"{Y}⟫ 𝕖𝕟𝕥𝕖𝕣 𝕔𝕣𝕖𝕕𝕖𝕟𝕥𝕚𝕒𝕝𝕤 𝕥𝕠 𝕚𝕟𝕚𝕥𝕚𝕒𝕝𝕚𝕫𝕖 𝕧𝕠𝕚𝕕 𝕔𝕠𝕣𝕖{RESET}\n")
        
        self.api_id = input(f"{G}⟫ 𝔸ℙ𝕀 𝕀𝔻: {RESET}").strip()
        self.api_hash = input(f"{G}⟫ 𝔸ℙ𝕀 ℍ𝔸𝕊ℍ: {RESET}").strip()
        
        self.client = TelegramClient(StringSession(), int(self.api_id), self.api_hash)
        await self.client.connect()
        
        phone = input(f"{G}⟫ 𝕔𝕠𝕟𝕥𝕒𝕔𝕥 𝕡𝕠𝕚𝕟𝕥: {RESET}")
        await self.client.send_code_request(phone)
        
        while True:
            code = input(f"{G}⟫ 𝕧𝕖𝕣𝕚𝕗𝕚𝕔𝕒𝕥𝕚𝕠𝕟 𝕔𝕠𝕕𝕖: {RESET}")
            try:
                await self.client.sign_in(phone, code)
                break
            except SessionPasswordNeededError:
                pwd = input(f"{G}⟫ 𝟚𝔽𝔸 𝕥𝕠𝕜𝕖𝕟: {RESET}")
                await self.client.sign_in(password=pwd)
                break
            except Exception as e:
                if "expired" in str(e).lower():
                    print(f"{R}⟫ 𝕔𝕠𝕕𝕖 𝕖𝕩𝕡𝕚𝕣𝕖𝕕, 𝕣𝕖𝕢𝕦𝕖𝕤𝕥𝕚𝕟𝕘 𝕟𝕖𝕨{RESET}")
                    await self.client.send_code_request(phone)
                else:
                    print(f"{R}⟫ {e}{RESET}")
        
        self.entity = await self.client.get_me()
        session_string = self.client.session.save()
        self.save_session(session_string, self.api_id, self.api_hash)
        self.initialized = True
        return True
        
    async def scan_target(self, target):
        try:
            entity = await self.client.get_entity(target)
            return {
                "𝕚𝕕": entity.id,
                "𝕦𝕤𝕖𝕣𝕟𝕒𝕞𝕖": getattr(entity, 'username', '∅'),
                "𝕟𝕒𝕞𝕖": getattr(entity, 'first_name', '') + ' ' + getattr(entity, 'last_name', ''),
                "𝕥𝕪𝕡𝕖": type(entity).__name__,
                "𝕙𝕒𝕤𝕙": hashlib.md5(str(entity.id).encode()).hexdigest()[:8]
            }, entity
        except Exception as e:
            print(f"{R}⟫ 𝕥𝕒𝕣𝕘𝕖𝕥 𝕟𝕠𝕥 𝕗𝕠𝕦𝕟𝕕: {e}{RESET}")
            return None, None
            
    def display_target(self, info):
        table = PrettyTable()
        table.field_names = [f"{C}𝕡𝕒𝕣𝕒𝕞𝕖𝕥𝕖𝕣", f"{G}𝕧𝕒𝕝𝕦𝕖"]
        table.align = "l"
        for k, v in info.items():
            table.add_row([f"⚡{k}", v])
        print(f"\n{C}{table}{RESET}\n")
        
    async def execute(self, target_entity, method_code, method_name, quantum=0):
        input_peer = await self.client.get_input_entity(target_entity)
        
        reason_map = {
            "spam": types.InputReportReasonSpam(),
            "pornography": types.InputReportReasonPornography(),
            "violence": types.InputReportReasonViolence(),
            "child_abuse": types.InputReportReasonChildAbuse(),
            "personal_data": types.InputReportReasonPersonalDetails(),
        }
        
        payload = reason_map.get(method_code, types.InputReportReasonSpam())
        element = random.choice(ELEMENTS)
        
        if quantum == 0:
            print(f"{M}⟫ 𝕚𝕟𝕚𝕥𝕚𝕒𝕥𝕚𝕟𝕘 𝕚𝕟𝕗𝕚𝕟𝕚𝕥𝕪 𝕝𝕠𝕠𝕡 [{element}]{RESET}")
            counter = 0
            start = time.time()
            try:
                while True:
                    await self.client(functions.account.ReportPeerRequest(
                        peer=input_peer,
                        reason=payload,
                        message=f"{element}::{method_name}"
                    ))
                    counter += 1
                    rate = counter / (time.time() - start)
                    print(f"{G}[{element}] 𝕡𝕦𝕝𝕤𝕖 #{counter} | 𝕗𝕣𝕖𝕢: {rate:.2f}𝕙𝕫{RESET}")
                    await asyncio.sleep(random.uniform(0.7, 2.3))
            except KeyboardInterrupt:
                print(f"\n{Y}⟫ 𝕖𝕩𝕖𝕔𝕦𝕥𝕚𝕠𝕟 𝕥𝕖𝕣𝕞𝕚𝕟𝕒𝕥𝕖𝕕 [{counter} 𝕡𝕦𝕝𝕤𝕖𝕤]{RESET}")
        else:
            print(f"{M}⟫ 𝕢𝕦𝕒𝕟𝕥𝕦𝕞 𝕔𝕒𝕤𝕔𝕒𝕕𝕖 [{quantum} 𝕡𝕦𝕝𝕤𝕖𝕤]{RESET}")
            for i in range(quantum):
                try:
                    await self.client(functions.account.ReportPeerRequest(
                        peer=input_peer,
                        reason=payload,
                        message=f"{element}::{method_name}"
                    ))
                    print(f"{G}[{element}] 𝕡𝕦𝕝𝕤𝕖 #{i+1}/{quantum}{RESET}")
                    await asyncio.sleep(random.uniform(0.7, 2.3))
                except FloodWaitError as f:
                    print(f"{Y}⟫ 𝕔𝕠𝕠𝕝𝕕𝕠𝕨𝕟 [{f.seconds}s]{RESET}")
                    await asyncio.sleep(f.seconds)

# ███╗░░░███╗░█████╗░██╗███╗░░██╗
# ████╗░████║██╔══██╗██║████╗░██║
# ██╔████╔██║███████║██║██╔██╗██║
# ██║╚██╔╝██║██╔══██║██║██║╚████║
# ██║░╚═╝░██║██║░░██║██║██║░╚███║
# ╚═╝░░░░░╚═╝╚═╝░░╚═╝╚═╝╚═╝░░╚══╝

async def main():
    os.system('clear' if os.name == 'posix' else 'cls')
    
    print(f"""{C}
    ████████╗███████╗ █████╗ ███╗   ███╗
    ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║
       ██║   █████╗  ███████║██╔████╔██║
       ██║   ██╔══╝  ██╔══██║██║╚██╔╝██║
       ██║   ███████╗██║  ██║██║ ╚═╝ ██║
       ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝
    {M}███████╗ █████╗ ██████╗ ███████╗
    ██╔════╝██╔══██╗██╔══██╗██╔════╝
    █████╗  ███████║██████╔╝███████╗
    ██╔══╝  ██╔══██║██╔══██╗╚════██║
    ███████╗██║  ██║██║  ██║███████║
    ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝{C}
    ╔══════════════════════════════════════════════════╗
    ║     𝕍𝕆𝕀𝔻 ℂ𝕆ℝ𝔼 𝕍{VERSION} - ℚ𝕌𝔸ℕ𝕋𝕌𝕄 ℝ𝔼ℙ𝕆ℝ𝕋𝔼ℝ     ║
    ║        ⚡ 𝕋𝔼𝔸𝕄 ℤ𝔸ℝ𝔸𝕋ℍ𝕌𝕊𝕋 ⚡              ║
    ║      ░█████╗░░█████╗░██╗░░░░░██████╗░        ║
    ║      ██╔══██╗██╔══██╗██║░░░░░██╔══██╗        ║
    ║      ██║░░╚═╝███████║██║░░░░░██████╦╝        ║
    ║      ██║░░██╗██╔══██║██║░░░░░██╔══██╗        ║
    ║      ╚█████╔╝██║░░██║███████╗██████╦╝        ║
    ║      ░╚════╝░╚═╝░░╚═╝╚══════╝╚═════╝░        ║
    ╚══════════════════════════════════════════════════╝{RESET}
    """)
    
    engine = VoidEngine()
    
    if not await engine.initialize():
        print(f"{R}⟫ 𝕧𝕠𝕚𝕕 𝕔𝕠𝕣𝕖 𝕔𝕠𝕣𝕣𝕦𝕡𝕥𝕖𝕕{RESET}")
        return
    
    while True:
        print(f"\n{C}╔{'═'*50}╗{RESET}")
        menu = PrettyTable()
        menu.field_names = [f"{C}𝕔𝕠𝕕𝕖", f"{G}𝕗𝕦𝕟𝕔𝕥𝕚𝕠𝕟"]
        menu.add_row(["1", "𝕒𝕥𝕥𝕒𝕔𝕜 𝕒𝕔𝕔𝕠𝕦𝕟𝕥"])
        menu.add_row(["2", "𝕒𝕥𝕥𝕒𝕔𝕜 𝕔𝕙𝕒𝕟𝕟𝕖𝕝"])
        menu.add_row(["3", "𝕒𝕥𝕥𝕒𝕔𝕜 𝕘𝕣𝕠𝕦𝕡"])
        menu.add_row(["4", "𝕖𝕩𝕚𝕥 𝕧𝕠𝕚𝕕"])
        print(f"{C}{menu}{RESET}")
        print(f"{C}╚{'═'*50}╝{RESET}")
        
        choice = input(f"{G}⟫ 𝕚𝕟𝕛𝕖𝕔𝕥 𝕔𝕠𝕕𝕖: {RESET}").strip()
        
        if choice not in ["1", "2", "3"]:
            if choice == "4":
                print(f"{M}⟫ 𝕖𝕩𝕚𝕥𝕚𝕟𝕘 𝕧𝕠𝕚𝕕{RESET}")
                break
            continue
            
        target = input(f"{G}⟫ 𝕥𝕒𝕣𝕘𝕖𝕥 𝕤𝕚𝕘𝕟𝕒𝕝: {RESET}").strip()
        if target.startswith('@'):
            target = target[1:]
            
        info, entity = await engine.scan_target(target)
        if not entity:
            continue
            
        engine.display_target(info)
        
        print(f"\n{C}⚡ 𝕤𝕖𝕝𝕖𝕔𝕥 𝕡𝕣𝕠𝕥𝕠𝕔𝕠𝕝{RESET}")
        for code, method in REPORT_METHODS.items():
            print(f"{G}{code}{RESET} {method['name']} {Y}{method['desc']}{RESET}")
            
        method_code = input(f"{G}⟫ 𝕡𝕣𝕠𝕥𝕠𝕔𝕠𝕝 𝕔𝕠𝕕𝕖 [{C}4{RESET}]: {RESET}").strip() or "4"
        method = REPORT_METHODS.get(method_code, REPORT_METHODS["4"])
        
        q_input = input(f"{G}⟫ 𝕢𝕦𝕒𝕟𝕥𝕦𝕞 𝕔𝕠𝕦𝕟𝕥 [{C}0=∞{RESET}]: {RESET}").strip()
        quantum = int(q_input) if q_input.isdigit() else 0
        
        await engine.execute(entity, method["code"], method["name"], quantum)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{M}⟫ 𝕧𝕠𝕚𝕕 𝕔𝕠𝕣𝕖 𝕤𝕙𝕦𝕥𝕕𝕠𝕨𝕟{RESET}")
    except Exception as e:
        print(f"{R}⟫ 𝕔𝕣𝕚𝕥𝕚𝕔𝕒𝕝 𝕖𝕣𝕣𝕠𝕣: {e}{RESET}")
