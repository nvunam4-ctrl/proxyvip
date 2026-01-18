import asyncio
import aiohttp
import aiohttp_socks
import requests
import sys
import os
import time
import random
import logging
import json
import re
import threading
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
import concurrent.futures
from typing import Dict, List, Tuple, Any, Optional
from collections import defaultdict
import socket
import struct
import hashlib
import math
from itertools import islice
from aiohttp import TCPConnector 

def check_server():
    return True

# ═══════════════════════════════════════════════════════════════════════════════
#                          🌈 RAINBOW COLORS SYSTEM 🌈
# ═══════════════════════════════════════════════════════════════════════════════

class Rainbow:
    """🌈 Hệ thống màu Rainbow cực đẹp"""
    
    # Basic Colors
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    ITALIC = '\033[3m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    REVERSE = '\033[7m'
    
    # Rainbow Spectrum
    RED = '\033[38;2;255;0;0m'
    ORANGE = '\033[38;2;255;127;0m'
    YELLOW = '\033[38;2;255;255;0m'
    GREEN = '\033[38;2;0;255;0m'
    CYAN = '\033[38;2;0;255;255m'
    BLUE = '\033[38;2;0;127;255m'
    PURPLE = '\033[38;2;139;0;255m'
    PINK = '\033[38;2;255;0;127m'
    MAGENTA = '\033[38;2;255;0;255m'
    WHITE = '\033[38;2;255;255;255m'
    
    # Neon Colors
    NEON_GREEN = '\033[38;2;57;255;20m'
    NEON_PINK = '\033[38;2;255;16;240m'
    NEON_BLUE = '\033[38;2;0;191;255m'
    NEON_YELLOW = '\033[38;2;255;240;31m'
    NEON_ORANGE = '\033[38;2;255;95;31m'
    NEON_PURPLE = '\033[38;2;191;0;255m'
    
    # Pastel Colors
    PASTEL_PINK = '\033[38;2;255;182;193m'
    PASTEL_BLUE = '\033[38;2;173;216;230m'
    PASTEL_GREEN = '\033[38;2;144;238;144m'
    PASTEL_YELLOW = '\033[38;2;255;255;186m'
    PASTEL_PURPLE = '\033[38;2;216;191;216m'
    
    # Gold & Silver
    GOLD = '\033[38;2;255;215;0m'
    SILVER = '\033[38;2;192;192;192m'
    
    # Background Colors
    BG_RED = '\033[48;2;255;0;0m'
    BG_GREEN = '\033[48;2;0;255;0m'
    BG_BLUE = '\033[48;2;0;0;255m'
    BG_YELLOW = '\033[48;2;255;255;0m'
    BG_PURPLE = '\033[48;2;128;0;128m'
    BG_CYAN = '\033[48;2;0;255;255m'
    BG_BLACK = '\033[48;2;0;0;0m'
    BG_WHITE = '\033[48;2;255;255;255m'
    
    # Gradient Lists
    RAINBOW_GRADIENT = [
        '\033[38;2;255;0;0m',      # Red
        '\033[38;2;255;63;0m',     # Red-Orange
        '\033[38;2;255;127;0m',    # Orange
        '\033[38;2;255;191;0m',    # Orange-Yellow
        '\033[38;2;255;255;0m',    # Yellow
        '\033[38;2;191;255;0m',    # Yellow-Green
        '\033[38;2;127;255;0m',    # Lime
        '\033[38;2;0;255;0m',      # Green
        '\033[38;2;0;255;127m',    # Green-Cyan
        '\033[38;2;0;255;255m',    # Cyan
        '\033[38;2;0;127;255m',    # Cyan-Blue
        '\033[38;2;0;0;255m',      # Blue
        '\033[38;2;75;0;130m',     # Indigo
        '\033[38;2;139;0;255m',    # Purple
        '\033[38;2;255;0;255m',    # Magenta
        '\033[38;2;255;0;127m',    # Pink
    ]
    
    FIRE_GRADIENT = [
        '\033[38;2;255;255;0m',    # Yellow
        '\033[38;2;255;200;0m',
        '\033[38;2;255;150;0m',
        '\033[38;2;255;100;0m',    # Orange
        '\033[38;2;255;50;0m',
        '\033[38;2;255;0;0m',      # Red
        '\033[38;2;200;0;0m',
        '\033[38;2;150;0;0m',      # Dark Red
    ]
    
    OCEAN_GRADIENT = [
        '\033[38;2;0;255;255m',    # Cyan
        '\033[38;2;0;200;255m',
        '\033[38;2;0;150;255m',
        '\033[38;2;0;100;255m',    # Blue
        '\033[38;2;0;50;255m',
        '\033[38;2;0;0;255m',      # Deep Blue
        '\033[38;2;50;0;200m',
        '\033[38;2;75;0;130m',     # Indigo
    ]
    
    MATRIX_GRADIENT = [
        '\033[38;2;0;50;0m',
        '\033[38;2;0;100;0m',
        '\033[38;2;0;150;0m',
        '\033[38;2;0;200;0m',
        '\033[38;2;0;255;0m',      # Bright Green
        '\033[38;2;50;255;50m',
        '\033[38;2;100;255;100m',
        '\033[38;2;150;255;150m',
    ]
    
    @staticmethod
    def rainbow_text(text: str, gradient: list = None) -> str:
        """Tạo text với hiệu ứng rainbow"""
        if gradient is None:
            gradient = Rainbow.RAINBOW_GRADIENT
        result = ""
        for i, char in enumerate(text):
            if char != ' ':
                color = gradient[i % len(gradient)]
                result += f"{color}{char}"
            else:
                result += char
        return result + Rainbow.RESET
    
    @staticmethod
    def gradient_text(text: str, start_r: int, start_g: int, start_b: int, 
                      end_r: int, end_g: int, end_b: int) -> str:
        """Tạo text với gradient màu tùy chỉnh"""
        length = len(text)
        result = ""
        for i, char in enumerate(text):
            if char != ' ':
                ratio = i / max(length - 1, 1)
                r = int(start_r + (end_r - start_r) * ratio)
                g = int(start_g + (end_g - start_g) * ratio)
                b = int(start_b + (end_b - start_b) * ratio)
                result += f"\033[38;2;{r};{g};{b}m{char}"
            else:
                result += char
        return result + Rainbow.RESET

# ═══════════════════════════════════════════════════════════════════════════════
#                           ✨ ANIMATION SYSTEM ✨
# ═══════════════════════════════════════════════════════════════════════════════

class Animation:
    """🎬 Hệ thống Animation mượt mà"""
    
    # Spinner Frames
    SPINNERS = {
        'dots': ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏'],
        'line': ['|', '/', '-', '\\'],
        'circle': ['◐', '◓', '◑', '◒'],
        'arrow': ['←', '↖', '↑', '↗', '→', '↘', '↓', '↙'],
        'pulse': ['█', '▓', '▒', '░', '▒', '▓'],
        'bounce': ['⠁', '⠂', '⠄', '⠂'],
        'box': ['▖', '▘', '▝', '▗'],
        'wave': ['▁', '▂', '▃', '▄', '▅', '▆', '▇', '█', '▇', '▆', '▅', '▄', '▃', '▂'],
        'braille': ['⣾', '⣽', '⣻', '⢿', '⡿', '⣟', '⣯', '⣷'],
        'star': ['✶', '✸', '✹', '✺', '✹', '✷'],
        'moon': ['🌑', '🌒', '🌓', '🌔', '🌕', '🌖', '🌗', '🌘'],
        'clock': ['🕐', '🕑', '🕒', '🕓', '🕔', '🕕', '🕖', '🕗', '🕘', '🕙', '🕚', '🕛'],
        'neon': ['◉', '○', '◉', '●'],
        'fire': ['🔥', '💥', '✨', '⚡'],
        'rocket': ['🚀', '💫', '⭐', '✨'],
    }
    
    PROGRESS_STYLES = {
        'block': ('█', '░'),
        'arrow': ('▶', '─'),
        'circle': ('●', '○'),
        'square': ('■', '□'),
        'wave': ('▓', '░'),
        'diamond': ('◆', '◇'),
    }
    
    @staticmethod
    def get_spinner_frame(spinner_type: str = 'dots', frame: int = 0) -> str:
        frames = Animation.SPINNERS.get(spinner_type, Animation.SPINNERS['dots'])
        return frames[frame % len(frames)]
    
    @staticmethod
    def progress_bar(current: int, total: int, width: int = 40, 
                     style: str = 'block', show_percent: bool = True,
                     rainbow: bool = True) -> str:
        """Tạo thanh progress bar cực đẹp"""
        if total == 0:
            percent = 0
        else:
            percent = (current / total) * 100
        filled_len = int(width * current // max(total, 1))
        
        fill_char, empty_char = Animation.PROGRESS_STYLES.get(style, ('█', '░'))
        
        if rainbow:
            bar = ""
            for i in range(filled_len):
                color_idx = int((i / width) * len(Rainbow.RAINBOW_GRADIENT))
                color = Rainbow.RAINBOW_GRADIENT[color_idx % len(Rainbow.RAINBOW_GRADIENT)]
                bar += f"{color}{fill_char}"
            bar += Rainbow.RESET
        else:
            bar = fill_char * filled_len
        
        bar += f"{Rainbow.DIM}{empty_char * (width - filled_len)}{Rainbow.RESET}"
        
        if show_percent:
            return f"│{bar}│ {Rainbow.NEON_YELLOW}{percent:5.1f}%{Rainbow.RESET}"
        return f"│{bar}│"
    
    @staticmethod
    def loading_animation(text: str, frame: int, spinner_type: str = 'dots') -> str:
        """Animation loading với spinner"""
        colors = Rainbow.RAINBOW_GRADIENT
        color = colors[frame % len(colors)]
        spinner = Animation.get_spinner_frame(spinner_type, frame)
        return f"{color}{spinner}{Rainbow.RESET} {Rainbow.rainbow_text(text)}"

# ═══════════════════════════════════════════════════════════════════════════════
#                          🌍 GEO LOCATION SYSTEM 🌍
# ═══════════════════════════════════════════════════════════════════════════════

class GeoIP:
    """🌍 Hệ thống xác định quốc gia proxy"""
    
    COUNTRY_FLAGS = {
        'VN': '🇻🇳', 'US': '🇺🇸', 'CN': '🇨🇳', 'JP': '🇯🇵', 'KR': '🇰🇷',
        'SG': '🇸🇬', 'TH': '🇹🇭', 'ID': '🇮🇩', 'MY': '🇲🇾', 'PH': '🇵🇭',
        'IN': '🇮🇳', 'RU': '🇷🇺', 'DE': '🇩🇪', 'FR': '🇫🇷', 'GB': '🇬🇧',
        'BR': '🇧🇷', 'MX': '🇲🇽', 'CA': '🇨🇦', 'AU': '🇦🇺', 'NL': '🇳🇱',
        'ES': '🇪🇸', 'IT': '🇮🇹', 'PL': '🇵🇱', 'UA': '🇺🇦', 'TR': '🇹🇷',
        'AR': '🇦🇷', 'CO': '🇨🇴', 'CL': '🇨🇱', 'PE': '🇵🇪', 'VE': '🇻🇪',
        'EG': '🇪🇬', 'ZA': '🇿🇦', 'NG': '🇳🇬', 'KE': '🇰🇪', 'MA': '🇲🇦',
        'SA': '🇸🇦', 'AE': '🇦🇪', 'PK': '🇵🇰', 'BD': '🇧🇩', 'HK': '🇭🇰',
        'TW': '🇹🇼', 'FI': '🇫🇮', 'SE': '🇸🇪', 'NO': '🇳🇴', 'DK': '🇩🇰',
        'BE': '🇧🇪', 'AT': '🇦🇹', 'CH': '🇨🇭', 'CZ': '🇨🇿', 'RO': '🇷🇴',
        'HU': '🇭🇺', 'GR': '🇬🇷', 'PT': '🇵🇹', 'IL': '🇮🇱', 'NZ': '🇳🇿',
        'UNKNOWN': '🏳️'
    }
    
    COUNTRY_NAMES = {
        'VN': 'Vietnam', 'US': 'United States', 'CN': 'China', 'JP': 'Japan',
        'KR': 'South Korea', 'SG': 'Singapore', 'TH': 'Thailand', 'ID': 'Indonesia',
        'MY': 'Malaysia', 'PH': 'Philippines', 'IN': 'India', 'RU': 'Russia',
        'DE': 'Germany', 'FR': 'France', 'GB': 'United Kingdom', 'BR': 'Brazil',
        'MX': 'Mexico', 'CA': 'Canada', 'AU': 'Australia', 'NL': 'Netherlands',
        'ES': 'Spain', 'IT': 'Italy', 'PL': 'Poland', 'UA': 'Ukraine',
        'TR': 'Turkey', 'AR': 'Argentina', 'CO': 'Colombia', 'CL': 'Chile',
        'PE': 'Peru', 'VE': 'Venezuela', 'EG': 'Egypt', 'ZA': 'South Africa',
        'NG': 'Nigeria', 'KE': 'Kenya', 'MA': 'Morocco', 'SA': 'Saudi Arabia',
        'AE': 'UAE', 'PK': 'Pakistan', 'BD': 'Bangladesh', 'HK': 'Hong Kong',
        'TW': 'Taiwan', 'FI': 'Finland', 'SE': 'Sweden', 'NO': 'Norway',
        'DK': 'Denmark', 'BE': 'Belgium', 'AT': 'Austria', 'CH': 'Switzerland',
        'CZ': 'Czech Republic', 'RO': 'Romania', 'HU': 'Hungary', 'GR': 'Greece',
        'PT': 'Portugal', 'IL': 'Israel', 'NZ': 'New Zealand', 'UNKNOWN': 'Unknown'
    }
    
    GEO_APIS = [
        "http://ip-api.com/json/{ip}?fields=status,country,countryCode,city,isp,org,as,query",
        "https://ipapi.co/{ip}/json/",
        "https://ipinfo.io/{ip}/json",
        "https://freegeoip.app/json/{ip}",
    ]
    
    @staticmethod
    async def get_country_async(ip: str, session: aiohttp.ClientSession) -> Tuple[str, str, str]:
        """Lấy thông tin quốc gia từ IP (async)"""
        for api in GeoIP.GEO_APIS:
            try:
                url = api.format(ip=ip)
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=3)) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        
                        # ip-api.com format
                        if 'countryCode' in data:
                            code = data.get('countryCode', 'UNKNOWN')
                            city = data.get('city', '')
                            isp = data.get('isp', '')
                        # ipapi.co format
                        elif 'country_code' in data:
                            code = data.get('country_code', 'UNKNOWN')
                            city = data.get('city', '')
                            isp = data.get('org', '')
                        # ipinfo.io format
                        elif 'country' in data:
                            code = data.get('country', 'UNKNOWN')
                            city = data.get('city', '')
                            isp = data.get('org', '')
                        else:
                            continue
                        
                        return code.upper(), city, isp
            except:
                continue
        return 'UNKNOWN', '', ''
    
    @staticmethod
    def get_country_sync(ip: str) -> Tuple[str, str, str]:
        """Lấy thông tin quốc gia từ IP (sync)"""
        for api in GeoIP.GEO_APIS[:2]:
            try:
                url = api.format(ip=ip)
                resp = requests.get(url, timeout=3)
                if resp.status_code == 200:
                    data = resp.json()
                    if 'countryCode' in data:
                        return data.get('countryCode', 'UNKNOWN').upper(), data.get('city', ''), data.get('isp', '')
                    elif 'country_code' in data:
                        return data.get('country_code', 'UNKNOWN').upper(), data.get('city', ''), data.get('org', '')
                    elif 'country' in data:
                        return data.get('country', 'UNKNOWN').upper(), data.get('city', ''), data.get('org', '')
            except:
                continue
        return 'UNKNOWN', '', ''
    
    @staticmethod
    def get_flag(country_code: str) -> str:
        return GeoIP.COUNTRY_FLAGS.get(country_code.upper(), '🏳️')
    
    @staticmethod
    def get_name(country_code: str) -> str:
        return GeoIP.COUNTRY_NAMES.get(country_code.upper(), 'Unknown')

# ═══════════════════════════════════════════════════════════════════════════════
#                         🔧 CONFIGURATION SYSTEM 🔧
# ═══════════════════════════════════════════════════════════════════════════════

class Config:
    """⚙️ Cấu hình hệ thống"""
    
    # Performance Settings
    MAX_CONCURRENT = 500          # Số lượng check cùng lúc
    TIMEOUT_HTTP = 5              # Timeout cho HTTP
    TIMEOUT_SOCKS = 8             # Timeout cho SOCKS
    TIMEOUT_GEO = 3               # Timeout cho GeoIP
    MAX_RETRIES = 2               # Số lần thử lại
    SCRAPE_THREADS = 50           # Số thread scrape
    
    # Check Settings
    CHECK_ANONYMITY = True        # Check mức độ ẩn danh
    CHECK_SSL = True              # Check SSL support
    CHECK_SPEED = True            # Check tốc độ
    CHECK_COUNTRY = True          # Check quốc gia
    
    # Display Settings
    SHOW_ANIMATION = True         # Hiển thị animation
    RAINBOW_MODE = True           # Chế độ Rainbow
    DEBUG = False                 # Debug mode
    
    # User Agents
    USER_AGENTS = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:122.0) Gecko/20100101 Firefox/122.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 14.3; rv:122.0) Gecko/20100101 Firefox/122.0",
        "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:122.0) Gecko/20100101 Firefox/122.0",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/121.0.0.0",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Mozilla/5.0 (iPhone; CPU iPhone OS 17_3_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1",
        "Mozilla/5.0 (iPad; CPU OS 17_3_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1",
        "Mozilla/5.0 (Android 14; Mobile; rv:123.0) Gecko/123.0 Firefox/123.0",
        "Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.6261.64 Mobile Safari/537.36",
    ]
    
    # IP Check Services
    IP_CHECK_JSON = [
        "https://api.ipify.org?format=json",
        "https://api64.ipify.org?format=json",
        "https://httpbin.org/ip",
        "https://ifconfig.me/all.json",
        "https://ipinfo.io/json",
        "https://ipapi.co/json",
        "https://freeipapi.com/api/json",
        "https://api.myip.com",
        "https://ipv4.seeip.org/json",
        "https://jsonip.com",
        "https://api.seeip.org/json",
        "https://ifconfig.co/json",
        "https://ipwho.is/",
        "https://api.ip.sb/jsonip",
        "https://ident.me/.json",
        "https://ip.guide/api",
        "https://ip.tyk.nu/json",
        "https://api.bigdatacloud.net/data/client-ip",
        "https://api.my-ip.io/ip.json",
        "https://ip-api.io/json",
        "https://api.iplocation.net/?cmd=get-ip",
    ]

    IP_CHECK_TEXT = [
        "https://api.ipify.org",
        "https://icanhazip.com",
        "https://ifconfig.me/ip",
        "http://checkip.amazonaws.com",
        "https://whatismyip.akamai.com",
        "https://ipv4.icanhazip.com",
        "https://ipecho.net/plain",
        "https://trackip.net/ip",
    ]

    # Test URLs (Use TEXT endpoints for easier parsing in ProxyChecker)
    TEST_URLS = IP_CHECK_TEXT
    
    # Judge URLs (for anonymity check)
    JUDGE_URLS = [
        "http://azenv.net/",
        "http://mojeip.net.pl/asdfa/azenv.php",
    ]
    
    # Cloudflare IP Prefixes
    CF_IP_PREFIXES = (
        "104.", "172.67.", "103.21.", "103.22.", "103.23.", "103.24.", 
        "103.25.", "103.26.", "103.27.", "103.28.", "103.29.", "103.30.", 
        "103.31.", "108.162.", "131.0.", "141.101.", "162.158.", "172.64.", 
        "172.65.", "172.66.", "172.68.", "172.69.", "172.70.", "172.71.", 
        "188.114.", "190.93.", "197.234.", "198.41."
    )

# ═══════════════════════════════════════════════════════════════════════════════
#                         📋 PROXY SOURCES (70+ NGUỒN) 📋
# ═══════════════════════════════════════════════════════════════════════════════

PROXY_SOURCES = [
    # === HTTP/HTTPS SOURCES ===
    ("[API-Proxyscrape-HTTP]", "https://api.proxyscrape.com/?request=displayproxies&proxytype=http"),
    ("[API-Proxyscrape-HTTPS]", "https://api.proxyscrape.com/?request=displayproxies&proxytype=https"),
    ("[OpenProxy-HTTP]", "https://api.openproxylist.xyz/http.txt"),
    ("[SpeedX-HTTP]", "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt"),
    ("[Worm-HTTP]", "http://worm.rip/http.txt"),
    ("[Proxy4Parsing-HTTP]", "https://raw.githubusercontent.com/proxy4parsing/proxy-list/main/http.txt"),
    ("[ProxySpace-HTTP]", "https://proxyspace.pro/http.txt"),
    ("[ProxySpace-HTTPS]", "https://proxyspace.pro/https.txt"),
    ("[Jetkai-HTTPS]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-https.txt"),
    ("[Jetkai-HTTP]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-http.txt"),
    ("[MuRongPIG]", "https://raw.githubusercontent.com/MuRongPIG/Proxy-Master/main/http.txt"),
    ("[KangProxy-HTTP]", "https://raw.githubusercontent.com/officialputuid/KangProxy/KangProxy/http/http.txt"),
    ("[KangProxy-HTTPS]", "https://raw.githubusercontent.com/officialputuid/KangProxy/KangProxy/https/https.txt"),
    ("[Roosterkid-HTTPS]", "https://raw.githubusercontent.com/roosterkid/openproxylist/main/HTTPS_RAW.txt"),
    ("[mmpx12-HTTP]", "https://raw.githubusercontent.com/mmpx12/proxy-list/master/http.txt"),
    ("[mmpx12-HTTPS]", "https://raw.githubusercontent.com/mmpx12/proxy-list/master/https.txt"),
    ("[ShiftyTR-HTTP]", "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt"),
    ("[ShiftyTR-HTTPS]", "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/https.txt"),
    ("[ErcinDedeoglu-HTTP]", "https://raw.githubusercontent.com/ErcinDedeoglu/proxies/main/proxies/http.txt"),
    ("[ErcinDedeoglu-HTTPS]", "https://raw.githubusercontent.com/ErcinDedeoglu/proxies/main/proxies/https.txt"),
    ("[almroot]", "https://raw.githubusercontent.com/almroot/proxylist/master/list.txt"),
    ("[OpenProxyList-HTTP]", "https://openproxylist.xyz/http.txt"),
    ("[monosans-Anon]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/http.txt"),
    ("[monosans-HTTP]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt"),
    ("[RootJazz]", "http://rootjazz.com/proxies/proxies.txt"),
    ("[ProxyList-Download-HTTP]", "https://www.proxy-list.download/api/v1/get?type=http"),
    ("[ProxyList-Download-HTTPS]", "https://www.proxy-list.download/api/v1/get?type=https"),
    ("[SpeedX-SOCKS-HTTP]", "https://raw.githubusercontent.com/TheSpeedX/SOCKS-List/master/http.txt"),
    ("[shiftytr-Proxy]", "https://raw.githubusercontent.com/shiftytr/proxy-list/master/proxy.txt"),
    ("[clarketm-Raw]", "https://raw.githubusercontent.com/clarketm/proxy-list/master/proxy-list-raw.txt"),
    ("[sunny9577]", "https://raw.githubusercontent.com/sunny9577/proxy-scraper/master/proxies.txt"),
    ("[opsxcq]", "https://raw.githubusercontent.com/opsxcq/proxy-list/master/list.txt"),
    ("[MultiProxy-Org]", "https://multiproxy.org/txt_all/proxy.txt"),
    ("[aslisk-HTTPS]", "https://raw.githubusercontent.com/aslisk/proxyhttps/main/https.txt"),
    ("[B4RC0DE-TM]", "https://raw.githubusercontent.com/B4RC0DE-TM/proxy-list/main/HTTP.txt"),
    ("[hendrikbgr]", "https://raw.githubusercontent.com/hendrikbgr/Free-Proxy-Repo/master/proxy_list.txt"),
    ("[ALIILAPRO]", "https://raw.githubusercontent.com/ALIILAPRO/Proxy/main/http.txt"),
    ("[saisuiu-Free]", "https://raw.githubusercontent.com/saisuiu/uiu/main/free.txt"),
    ("[rdavydov-HTTP]", "https://raw.githubusercontent.com/rdavydov/proxy-list/main/proxies/http.txt"),
    ("[rdavydov-Anon]", "https://raw.githubusercontent.com/rdavydov/proxy-list/main/proxies_anonymous/http.txt"),
    ("[Lionkings-Free]", "https://raw.githubusercontent.com/saisuiu/Lionkings-Http-Proxys-Proxies/main/free.txt"),
    ("[Lionkings-CN]", "https://raw.githubusercontent.com/saisuiu/Lionkings-Http-Proxys-Proxies/main/cnfree.txt"),
    ("[zevtyardt]", "https://raw.githubusercontent.com/zevtyardt/proxy-list/main/http.txt"),
    ("[Zaeem20]", "https://raw.githubusercontent.com/Zaeem20/FREE_PROXIES_LIST/master/http.txt"),
    ("[Sunny9577-Site]", "https://sunny9577.github.io/proxy-scraper/proxies.txt"),
    ("[prxchk]", "https://raw.githubusercontent.com/prxchk/proxy-list/main/http.txt"),
    ("[ObcbO]", "https://raw.githubusercontent.com/ObcbO/getproxy/master/http.txt"),
    ("[Anonym0usWork1221]", "https://raw.githubusercontent.com/Anonym0usWork1221/Free-Proxies/main/proxy_files/http_proxies.txt"),
    ("[zloi-user]", "https://raw.githubusercontent.com/zloi-user/hideip.me/main/http.txt"),
    ("[Vann-Dev]", "https://raw.githubusercontent.com/Vann-Dev/proxy-list/main/proxies/http.txt"),
    ("[fahimscir);]", "https://raw.githubusercontent.com/fahimscirex/proxybd/master/proxylist/http.txt"),
    ("[yemixzy]", "https://raw.githubusercontent.com/yemixzy/proxy-list/main/proxies/http.txt"),
    ("[casals-ar]", "https://raw.githubusercontent.com/casals-ar/proxy-list/main/http"),
    ("[tuanminpay]", "https://raw.githubusercontent.com/tuanminpay/live-proxy/master/http.txt"),
    
    # === PROXYSCRAPE V2 - COUNTRY SPECIFIC ===
    ("[Proxyscrape-V2-CN]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=CN&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-VN]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=VN&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-US]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=US&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-UK]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=UK&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-BR]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=BR&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-ID]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=ID&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-JP]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=JP&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-DE]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=DE&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-FR]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=FR&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-RU]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=RU&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-IN]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=IN&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-KR]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=KR&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-SG]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=SG&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-TH]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=TH&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-PH]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=PH&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-MY]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=MY&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-ES]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=ES&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-NL]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=NL&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-PL]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=PL&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-UA]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=UA&ssl=all&anonymity=all"),
    
    # === SOCKS4 SOURCES ===
    ("[monosans-SOCKS4]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks4.txt"),
    ("[SpeedX-SOCKS4]", "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks4.txt"),
    ("[Proxyscrape-SOCKS4]", "https://api.proxyscrape.com/?request=displayproxies&proxytype=socks4"),
    ("[jetkai-SOCKS4]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-socks4.txt"),
    ("[roosterkid-SOCKS4]", "https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS4_RAW.txt"),
    ("[mmpx12-SOCKS4]", "https://raw.githubusercontent.com/mmpx12/proxy-list/master/socks4.txt"),
    ("[ShiftyTR-SOCKS4]", "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/socks4.txt"),
    ("[ErcinDedeoglu-SOCKS4]", "https://raw.githubusercontent.com/ErcinDedeoglu/proxies/main/proxies/socks4.txt"),
    ("[prxchk-SOCKS4]", "https://raw.githubusercontent.com/prxchk/proxy-list/main/socks4.txt"),
    ("[ALIILAPRO-SOCKS4]", "https://raw.githubusercontent.com/ALIILAPRO/Proxy/main/socks4.txt"),
    ("[Zaeem20-SOCKS4]", "https://raw.githubusercontent.com/Zaeem20/FREE_PROXIES_LIST/master/socks4.txt"),
    
    # === SOCKS5 SOURCES ===
    ("[monosans-SOCKS5]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt"),
    ("[SpeedX-SOCKS5]", "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks5.txt"),
    ("[hookzof-SOCKS5]", "https://raw.githubusercontent.com/hookzof/socks5_list/master/proxy.txt"),
    ("[Proxyscrape-SOCKS5]", "https://api.proxyscrape.com/?request=displayproxies&proxytype=socks5"),
    ("[jetkai-SOCKS5]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-socks5.txt"),
    ("[roosterkid-SOCKS5]", "https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS5_RAW.txt"),
    ("[mmpx12-SOCKS5]", "https://raw.githubusercontent.com/mmpx12/proxy-list/master/socks5.txt"),
    ("[ShiftyTR-SOCKS5]", "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/socks5.txt"),
    ("[ErcinDedeoglu-SOCKS5]", "https://raw.githubusercontent.com/ErcinDedeoglu/proxies/main/proxies/socks5.txt"),
    ("[prxchk-SOCKS5]", "https://raw.githubusercontent.com/prxchk/proxy-list/main/socks5.txt"),
    ("[ALIILAPRO-SOCKS5]", "https://raw.githubusercontent.com/ALIILAPRO/Proxy/main/socks5.txt"),
    ("[Zaeem20-SOCKS5]", "https://raw.githubusercontent.com/Zaeem20/FREE_PROXIES_LIST/master/socks5.txt"),
    
    # === NEW SOURCES ===
    ("[rooster74-HTTP]", "https://raw.githubusercontent.com/rooster74/Free-Proxy/master/http_proxies.txt"),
    ("[rooster74-HTTPS]", "https://raw.githubusercontent.com/rooster74/Free-Proxy/master/https_proxies.txt"),
    ("[proxifly-All]", "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/all/data.txt"),
    ("[ProxyScan-HTTP]", "https://www.proxyscan.io/api/proxy?format=txt&type=http"),
    ("[ProxyScan-HTTPS]", "https://www.proxyscan.io/api/proxy?format=txt&type=https"),
    ("[ProxyScan-SOCKS4]", "https://www.proxyscan.io/api/proxy?format=txt&type=socks4"),
    ("[ProxyScan-SOCKS5]", "https://www.proxyscan.io/api/proxy?format=txt&type=socks5"),
    ("[Anonym0usWork1221-SOCKS4]", "https://raw.githubusercontent.com/Anonym0usWork1221/Free-Proxies/main/proxy_files/socks4_proxies.txt"),
    ("[Anonym0usWork1221-SOCKS5]", "https://raw.githubusercontent.com/Anonym0usWork1221/Free-Proxies/main/proxy_files/socks5_proxies.txt"),
    ("[KangProxy-SOCKS4]", "https://raw.githubusercontent.com/officialputuid/KangProxy/KangProxy/socks4/socks4.txt"),
    ("[KangProxy-SOCKS5]", "https://raw.githubusercontent.com/officialputuid/KangProxy/KangProxy/socks5/socks5.txt"),
    ("[vakhov-HTTP]", "https://raw.githubusercontent.com/vakhov/fresh-proxy-list/master/http.txt"),
    ("[vakhov-HTTPS]", "https://raw.githubusercontent.com/vakhov/fresh-proxy-list/master/https.txt"),
    ("[vakhov-SOCKS4]", "https://raw.githubusercontent.com/vakhov/fresh-proxy-list/master/socks4.txt"),
    ("[vakhov-SOCKS5]", "https://raw.githubusercontent.com/vakhov/fresh-proxy-list/master/socks5.txt"),
    ("[r00tee-HTTPS]", "https://raw.githubusercontent.com/r00tee/Proxy-List/main/Https.txt"),
    ("[r00tee-SOCKS5]", "https://raw.githubusercontent.com/r00tee/Proxy-List/main/Socks5.txt"),
    ("[r00tee-SOCKS4]", "https://raw.githubusercontent.com/r00tee/Proxy-List/main/Socks4.txt"),
    ("[caliph-HTTP]", "https://raw.githubusercontent.com/caliphdev/Proxy-List/master/http.txt"),
    ("[caliph-SOCKS4]", "https://raw.githubusercontent.com/caliphdev/Proxy-List/master/socks4.txt"),
    ("[caliph-SOCKS5]", "https://raw.githubusercontent.com/caliphdev/Proxy-List/master/socks5.txt"),

    # === USER ADDED SOURCES (HIGH QUALITY) ===
    # === 1. PROXYSCRAPE API (Uy tín nhất, không bao giờ lỗi link) ===
    # Version 1 (Cổ điển, ổn định)
    ("[Proxyscrape-V1-HTTP]", "https://api.proxyscrape.com/?request=displayproxies&proxytype=http&timeout=10000&country=all&ssl=all&anonymity=all"),
    ("[Proxyscrape-V1-HTTPS]", "https://api.proxyscrape.com/?request=displayproxies&proxytype=https&timeout=10000&country=all&ssl=all&anonymity=all"),
    ("[Proxyscrape-V1-SOCKS4]", "https://api.proxyscrape.com/?request=displayproxies&proxytype=socks4&timeout=10000&country=all&ssl=all&anonymity=all"),
    ("[Proxyscrape-V1-SOCKS5]", "https://api.proxyscrape.com/?request=displayproxies&proxytype=socks5&timeout=10000&country=all&ssl=all&anonymity=all"),
    
    # Version 2 (Mới hơn, tính năng cao)
    ("[Proxyscrape-V2-HTTP]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-HTTPS]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=https&timeout=10000&country=all&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-SOCKS4]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=socks4&timeout=10000&country=all&ssl=all&anonymity=all"),
    ("[Proxyscrape-V2-SOCKS5]", "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=socks5&timeout=10000&country=all&ssl=all&anonymity=all"),

    # === 2. PROXY-LIST.DOWNLOAD API (Rất ổn định) ===
    ("[ProxyDL-HTTP]", "https://www.proxy-list.download/api/v1/get?type=http"),
    ("[ProxyDL-HTTPS]", "https://www.proxy-list.download/api/v1/get?type=https"),
    ("[ProxyDL-SOCKS4]", "https://www.proxy-list.download/api/v1/get?type=socks4"),
    ("[ProxyDL-SOCKS5]", "https://www.proxy-list.download/api/v1/get?type=socks5"),
    ("[ProxyDL-HTTP-Elite]", "https://www.proxy-list.download/api/v1/get?type=http&anonymity=elite"),
    ("[ProxyDL-HTTPS-Elite]", "https://www.proxy-list.download/api/v1/get?type=https&anonymity=elite"),
    ("[ProxyDL-SOCKS4-Elite]", "https://www.proxy-list.download/api/v1/get?type=socks4&anonymity=elite"),
    ("[ProxyDL-SOCKS5-Elite]", "https://www.proxy-list.download/api/v1/get?type=socks5&anonymity=elite"),

    # === 3. PROXYSCAN.IO API (Dịch vụ quét thời gian thực) ===
    ("[ProxyScan-HTTP]", "https://www.proxyscan.io/api/proxy?format=txt&type=http"),
    ("[ProxyScan-HTTPS]", "https://www.proxyscan.io/api/proxy?format=txt&type=https"),
    ("[ProxyScan-SOCKS4]", "https://www.proxyscan.io/api/proxy?format=txt&type=socks4"),
    ("[ProxyScan-SOCKS5]", "https://www.proxyscan.io/api/proxy?format=txt&type=socks5"),

    # === 4. GITHUB MONOSANS (Kho proxy lớn nhất, được维护 tốt nhất) ===
    ("[Monosans-HTTP]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt"),
    ("[Monosans-HTTPS]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/https.txt"),
    ("[Monosans-SOCKS4]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks4.txt"),
    ("[Monosans-SOCKS5]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt"),
    # Ẩn danh
    ("[Monosans-Anon-HTTP]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/http.txt"),
    ("[Monosans-Anon-HTTPS]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/https.txt"),
    ("[Monosans-Anon-SOCKS4]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/socks4.txt"),
    ("[Monosans-Anon-SOCKS5]", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/socks5.txt"),

    # === 5. GITHUB JETKAI (Cập nhật hàng giờ) ===
    ("[Jetkai-HTTP]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-http.txt"),
    ("[Jetkai-HTTPS]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-https.txt"),
    ("[Jetkai-SOCKS4]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-socks4.txt"),
    ("[Jetkai-SOCKS5]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-socks5.txt"),

    # === 6. OPENPROXYLIST.XYZ (Website chuyên về text list) ===
    ("[OpenProxy-HTTP]", "https://openproxylist.xyz/http.txt"),
    ("[OpenProxy-HTTPS]", "https://openproxylist.xyz/https.txt"),
    ("[OpenProxy-SOCKS4]", "https://openproxylist.xyz/socks4.txt"),
    ("[OpenProxy-SOCKS5]", "https://openproxylist.xyz/socks5.txt"),

    # === 7. GITHUB ROOSTERKID (Chuyên raw proxies) ===
    ("[Roosterkid-HTTP]", "https://raw.githubusercontent.com/roosterkid/openproxylist/main/HTTP_RAW.txt"),
    ("[Roosterkid-HTTPS]", "https://raw.githubusercontent.com/roosterkid/openproxylist/main/HTTPS_RAW.txt"),
    ("[Roosterkid-SOCKS4]", "https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS4_RAW.txt"),
    ("[Roosterkid-SOCKS5]", "https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS5_RAW.txt"),

    # === 8. GITHUB PROXY4PARSING ===
    ("[Proxy4Parsing-HTTP]", "https://raw.githubusercontent.com/proxy4parsing/proxy-list/main/http.txt"),
    ("[Proxy4Parsing-SOCKS4]", "https://raw.githubusercontent.com/proxy4parsing/proxy-list/main/socks4.txt"),
    ("[Proxy4Parsing-SOCKS5]", "https://raw.githubusercontent.com/proxy4parsing/proxy-list/main/socks5.txt"),

    # === 9. GITHUB THE SPEED X (Cổ điển) ===
    ("[SpeedX-HTTP]", "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt"),
    ("[SpeedX-SOCKS4]", "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks4.txt"),
    ("[SpeedX-SOCKS5]", "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks5.txt"),

    # === 10. NGUỒN WEB CŨ (Vẫn sống sót) ===
    ("[RootJazz]", "http://rootjazz.com/proxies/proxies.txt"),
    ("[MultiProxy-Org]", "https://multiproxy.org/txt_all/proxy.txt"),
    
    # === 11. GITHUB KHÁC (Đã verify còn sống) ===
    ("[Fate0-Proxy]", "https://raw.githubusercontent.com/fate0/proxylist/master/proxy.list"),
    ("[ShiftyTR-Mix]", "https://raw.githubusercontent.com/shiftytr/proxy-list/master/proxy.txt"),
    ("[Sunny9577]", "https://raw.githubusercontent.com/sunny9577/proxy-scraper/master/proxies.txt"),
    ("[Opsxcq]", "https://raw.githubusercontent.com/opsxcq/proxy-list/master/list.txt"),

    # === USER ADDED: API / TEXT RAW ===
    ("[Geonode-Limit]", "https://proxylist.geonode.com/api/proxy-list?limit=500&page=1&sort_by=lastChecked&sort_type=desc"),
    ("[Geonode-HTTP-HTTPS]", "https://proxylist.geonode.com/api/proxy-list?protocols=http,https"),
    ("[HyperBeats-HTTP]", "https://raw.githubusercontent.com/HyperBeats/proxy-list/main/http.txt"),
    ("[HyperBeats-HTTPS]", "https://raw.githubusercontent.com/HyperBeats/proxy-list/main/https.txt"),
    ("[HyperBeats-SOCKS5]", "https://raw.githubusercontent.com/HyperBeats/proxy-list/main/socks5.txt"),
    ("[Rdavydov-SOCKS5]", "https://raw.githubusercontent.com/rdavydov/proxy-list/main/proxies/socks5.txt"),

    # === USER ADDED: WEBSITE + EXPORT ===
    ("[FreeProxyList-Net]", "https://free-proxy-list.net"),
    ("[SSLProxies-Org]", "https://sslproxies.org"),
    ("[SocksProxy-Net]", "https://socks-proxy.net"),
    ("[USProxy-Org]", "https://www.us-proxy.org"),
    ("[ProxyListen-De]", "https://www.proxy-listen.de/Proxy/Proxyliste.html"),
    ("[ProxyNova-All]", "https://www.proxynova.com/proxy-server-list/"),
    ("[ProxyNova-US]", "https://www.proxynova.com/proxy-server-list/country-us/"),
    ("[ProxyDB-Net]", "https://proxydb.net"),
    ("[HideMyName]", "https://hidemy.name/en/proxy-list/"),
    ("[IPAddress-Com]", "https://www.ipaddress.com/proxy-list/"),

    # === USER ADDED: API JSON ===
    ("[Geonode-API-Base]", "https://proxylist.geonode.com/api/proxy-list"),
    ("[GetProxyList-API]", "https://api.getproxylist.com/proxy"),
    ("[CheckerProxy-Archive]", "https://checkerproxy.net/api/archive"),
    ("[ProxyListPlus-API]", "https://proxylist.plus/api/proxy-list"),
    ("[ProxiFly-API-Get]", "https://api.proxifly.dev/get-proxies"),

    # === USER ADDED: GITHUB ARCHIVE/OTHER ===
    ("[Jetkai-Archive-HTTP]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/archive/txt/proxies-http.txt"),
    ("[Jetkai-Archive-HTTPS]", "https://raw.githubusercontent.com/jetkai/proxy-list/main/archive/txt/proxies-https.txt"),
    ("[MertGuvencli-Data]", "https://raw.githubusercontent.com/mertguvencli/http-proxy-list/main/proxy-list/data.txt"),

    # === USER ADDED: REGION/V2 API ===
    ("[ProxyDL-V2-HTTP]", "https://www.proxy-list.download/api/v2/get?protocol=http"),
    ("[ProxyDL-V2-HTTPS]", "https://www.proxy-list.download/api/v2/get?protocol=https"),
    ("[ProxyDL-V2-SOCKS4]", "https://www.proxy-list.download/api/v2/get?protocol=socks4"),
    ("[ProxyDL-V2-SOCKS5]", "https://www.proxy-list.download/api/v2/get?protocol=socks5"),
    ("[FreeProxyUpdate]", "https://freeproxyupdate.com/proxy-list"),

    # === USER ADDED: RARE/UNDERRATED ===
    ("[OpenProxySpace-HTTP]", "https://openproxy.space/list/http"),
    ("[OpenProxySpace-SOCKS5]", "https://openproxy.space/list/socks5"),
    ("[ProxyHub-Me]", "https://proxyhub.me/en/free-proxy-list.html"),
    ("[SpysOne-HTTP]", "https://spys.one/en/http-proxy-list/"),
    ("[SpysOne-SOCKS]", "https://spys.one/en/socks-proxy-list/"),

    # === USER ADDED: BONUS/OTHERS ===
    ("[ALIILAPRO-HTTPS]", "https://raw.githubusercontent.com/ALIILAPRO/Proxy/main/https.txt"),
    ("[ProxySpider]", "https://proxy-spider.com/api/proxies.example.txt"),
    ("[MyProxy-Com]", "https://www.my-proxy.com/free-proxy-list.html"),
    ("[ProxyDaily]", "https://proxy-daily.com"),
    ("[ProxyTools]", "https://proxy-tools.com/proxy"),
    ("[FreeProxyWorld]", "https://freeproxy.world/"),

    # === UPGRADED SOURCES (LATEST) ===
    ("[UptimerBot-HTTP]", "https://raw.githubusercontent.com/UptimerBot/proxy-list/main/proxies/http.txt"),
    ("[UptimerBot-SOCKS4]", "https://raw.githubusercontent.com/UptimerBot/proxy-list/main/proxies/socks4.txt"),
    ("[UptimerBot-SOCKS5]", "https://raw.githubusercontent.com/UptimerBot/proxy-list/main/proxies/socks5.txt"),
    ("[Yakumo-HTTP]", "https://raw.githubusercontent.com/elliottophellia/yakumo/master/results/http/global/http_checked.txt"),
    ("[Yakumo-SOCKS4]", "https://raw.githubusercontent.com/elliottophellia/yakumo/master/results/socks4/global/socks4_checked.txt"),
    ("[Yakumo-SOCKS5]", "https://raw.githubusercontent.com/elliottophellia/yakumo/master/results/socks5/global/socks5_checked.txt"),
    ("[Sascha-HTTP]", "https://raw.githubusercontent.com/saschazesiger/Free-Proxies/master/proxies/http.txt"),
    ("[Sascha-SOCKS4]", "https://raw.githubusercontent.com/saschazesiger/Free-Proxies/master/proxies/socks4.txt"),
    ("[Sascha-SOCKS5]", "https://raw.githubusercontent.com/saschazesiger/Free-Proxies/master/proxies/socks5.txt"),
    ("[Sevenworks-HTTP]", "https://raw.githubusercontent.com/SevenworksDev/proxy-list/main/proxies/http.txt"),
    ("[Sevenworks-HTTPS]", "https://raw.githubusercontent.com/SevenworksDev/proxy-list/main/proxies/https.txt"),
    ("[Sevenworks-SOCKS4]", "https://raw.githubusercontent.com/SevenworksDev/proxy-list/main/proxies/socks4.txt"),
    ("[Sevenworks-SOCKS5]", "https://raw.githubusercontent.com/SevenworksDev/proxy-list/main/proxies/socks5.txt"),
    ("[ProxyScrape-Free-HTTP]", "https://raw.githubusercontent.com/proxyscrape/proxy-list/main/http.txt"),
    ("[ProxyScrape-Free-SOCKS4]", "https://raw.githubusercontent.com/proxyscrape/proxy-list/main/socks4.txt"),
    ("[ProxyScrape-Free-SOCKS5]", "https://raw.githubusercontent.com/proxyscrape/proxy-list/main/socks5.txt"),
    ("[Github-Proxy-List-HTTP]", "https://raw.githubusercontent.com/aslisk/proxyhttps/main/https.txt"),
]

# ═══════════════════════════════════════════════════════════════════════════════
#                          📊 STATISTICS TRACKER 📊
# ═══════════════════════════════════════════════════════════════════════════════

class Stats:
    """📊 Theo dõi thống kê real-time"""
    
    def __init__(self):
        self.lock = threading.Lock()
        self.total_scraped = 0
        self.total_checked = 0
        self.total_live = 0
        self.total_dead = 0
        self.by_type = defaultdict(lambda: {'live': 0, 'dead': 0, 'proxies': []})
        self.by_country = defaultdict(lambda: {'live': 0, 'proxies': []})
        self.by_speed = {'fast': [], 'medium': [], 'slow': []}
        self.by_anonymity = {'elite': [], 'anonymous': [], 'transparent': []}
        self.start_time = time.time()
        self.speeds = []
    
    def add_live(self, proxy: str, p_type: str, latency: float, country: str, anonymity: str = ''):
        with self.lock:
            self.total_live += 1
            self.by_type[p_type]['live'] += 1
            self.by_type[p_type]['proxies'].append((proxy, latency, country))
            
            if country:
                self.by_country[country]['live'] += 1
                self.by_country[country]['proxies'].append((proxy, latency))
            
            if latency < 500:
                self.by_speed['fast'].append((proxy, latency, country, p_type))
            elif latency < 1500:
                self.by_speed['medium'].append((proxy, latency, country, p_type))
            else:
                self.by_speed['slow'].append((proxy, latency, country, p_type))
            
            if anonymity:
                if anonymity in self.by_anonymity:
                    self.by_anonymity[anonymity].append((proxy, latency, country, p_type))
            
            self.speeds.append(latency)
    
    def add_dead(self, p_type: str):
        with self.lock:
            self.total_dead += 1
            self.by_type[p_type]['dead'] += 1
    
    def increment_checked(self):
        with self.lock:
            self.total_checked += 1
    
    def get_rate(self) -> float:
        elapsed = time.time() - self.start_time
        return self.total_checked / max(elapsed, 1)
    
    def get_avg_speed(self) -> float:
        if not self.speeds:
            return 0
        return sum(self.speeds) / len(self.speeds)

# ═══════════════════════════════════════════════════════════════════════════════
#                          🖥️ DISPLAY MANAGER 🖥️
# ═══════════════════════════════════════════════════════════════════════════════

class Display:
    """🖥️ Quản lý hiển thị giao diện đẹp"""
    
    @staticmethod
    def clear():
        os.system("cls" if os.name == "nt" else "clear")
    
    @staticmethod
    def banner():
        """Hiển thị banner Rainbow cực đẹp"""
        banner_art = r"""

╭━━━┳━━━┳━━━┳━╮╭━┳╮╱╱╭╮╭╮╱╱╭┳━━┳━━━╮╭╮╱╭┳╮╱╭━━━━┳━━━┳━━━╮
┃╭━╮┃╭━╮┃╭━╮┣╮╰╯╭┫╰╮╭╯┃┃╰╮╭╯┣┫┣┫╭━╮┃┃┃╱┃┃┃╱┃╭╮╭╮┃╭━╮┃╭━╮┃
┃╰━╯┃╰━╯┃┃╱┃┃╰╮╭╯╰╮╰╯╭╯╰╮┃┃╭╯┃┃┃╰━╯┃┃┃╱┃┃┃╱╰╯┃┃╰┫╰━╯┃┃╱┃┃
┃╭━━┫╭╮╭┫┃╱┃┃╭╯╰╮╱╰╮╭╯╱╱┃╰╯┃╱┃┃┃╭━━╯┃┃╱┃┃┃╱╭╮┃┃╱┃╭╮╭┫╰━╯┃
┃┃╱╱┃┃┃╰┫╰━╯┣╯╭╮╰╮╱┃┃╱╱╱╰╮╭╯╭┫┣┫┃╱╱╱┃╰━╯┃╰━╯┃┃┃╱┃┃┃╰┫╭━╮┃
╰╯╱╱╰╯╰━┻━━━┻━╯╰━╯╱╰╯╱╱╱╱╰╯╱╰━━┻╯╱╱╱╰━━━┻━━━╯╰╯╱╰╯╰━┻╯╱╰╯
╭━━━┳━━━┳━━━┳━╮╭━┳╮╱╱╭╮╭━━━┳╮╱╭┳━━━┳━━━┳╮╭━╮╭━━━┳╮╱╭┳━━━╮╭━╮╭━┳━━━┳━╮╱╭┳╮╱╭╮
┃╭━╮┃╭━╮┃╭━╮┣╮╰╯╭┫╰╮╭╯┃┃╭━╮┃┃╱┃┃╭━━┫╭━╮┃┃┃╭╯┃╭━╮┃┃╱┃┃╭━╮┃┃┃╰╯┃┃╭━╮┃┃╰╮┃┃┃╱┃┃
┃╰━╯┃╰━╯┃┃╱┃┃╰╮╭╯╰╮╰╯╭╯┃┃╱╰┫╰━╯┃╰━━┫┃╱╰┫╰╯╯╱┃┃╱╰┫┃╱┃┃┃╱╰╯┃╭╮╭╮┃┃╱┃┃╭╮╰╯┃╰━╯┃
┃╭━━┫╭╮╭┫┃╱┃┃╭╯╰╮╱╰╮╭╯╱┃┃╱╭┫╭━╮┃╭━━┫┃╱╭┫╭╮┃╱┃┃╱╭┫┃╱┃┃┃╱╭╮┃┃┃┃┃┃╰━╯┃┃╰╮┃┃╭━╮┃
┃┃╱╱┃┃┃╰┫╰━╯┣╯╭╮╰╮╱┃┃╱╱┃╰━╯┃┃╱┃┃╰━━┫╰━╯┃┃┃╰╮┃╰━╯┃╰━╯┃╰━╯┃┃┃┃┃┃┃╭━╮┃┃╱┃┃┃┃╱┃┃
╰╯╱╱╰╯╰━┻━━━┻━╯╰━╯╱╰╯╱╱╰━━━┻╯╱╰┻━━━┻━━━┻╯╰━╯╰━━━┻━━━┻━━━╯╰╯╰╯╰┻╯╱╰┻╯╱╰━┻╯╱╰╯
        """
        
        lines = banner_art.strip().split('\n')
        for i, line in enumerate(lines):
            print(Rainbow.rainbow_text(line))
        
        subtitle = "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        print(Rainbow.gradient_text(subtitle, 255, 0, 255, 0, 255, 255))
        
        info = f"""
    {Rainbow.NEON_YELLOW}★{Rainbow.RESET} {Rainbow.BOLD}VERSION:{Rainbow.RESET} {Rainbow.NEON_GREEN}6.0 Siu nét {Rainbow.RESET}   
    {Rainbow.NEON_PINK}★{Rainbow.RESET} {Rainbow.BOLD}FEATURES:{Rainbow.RESET} {Rainbow.NEON_BLUE}Đa lường | GeoIP | Deep Check | Nét hơn người iu{Rainbow.RESET}
    {Rainbow.NEON_PURPLE}★{Rainbow.RESET} {Rainbow.BOLD}SOURCES:{Rainbow.RESET} {Rainbow.NEON_ORANGE}{len(PROXY_SOURCES)}+ Proxy Sources{Rainbow.RESET}
        """
        print(info)
        print(Rainbow.gradient_text(subtitle, 0, 255, 255, 255, 0, 255))
        print()
    
    @staticmethod
    def section_header(title: str, emoji: str = "🔹"):
        """Hiển thị header cho mỗi section"""
        line = "═" * 80
        print(f"\n{Rainbow.gradient_text(line, 0, 255, 255, 255, 0, 255)}")
        centered = f"{emoji} {title} {emoji}".center(80)
        print(Rainbow.rainbow_text(centered))
        print(Rainbow.gradient_text(line, 255, 0, 255, 0, 255, 255))
    
    @staticmethod
    def log_live(proxy: str, p_type: str, latency: float, country: str = '', city: str = '', 
                 total_live: int = 0, total_checked: int = 0, rate: float = 0):
        """Log proxy live với giao diện đẹp"""
        flag = GeoIP.get_flag(country) if country else '🌐'
        country_name = GeoIP.get_name(country) if country else 'Unknown'
        
        # Color based on latency
        if latency < 300:
            speed_color = Rainbow.NEON_GREEN
            speed_text = "⚡ ULTRA FAST"
        elif latency < 500:
            speed_color = Rainbow.GREEN
            speed_text = "🚀 FAST"
        elif latency < 1000:
            speed_color = Rainbow.YELLOW
            speed_text = "📶 MEDIUM"
        elif latency < 2000:
            speed_color = Rainbow.ORANGE
            speed_text = "🐢 SLOW"
        else:
            speed_color = Rainbow.RED
            speed_text = "🦥 VERY SLOW"
        
        # Type color
        type_colors = {
            'http': Rainbow.NEON_BLUE,
            'https': Rainbow.NEON_GREEN,
            'socks4': Rainbow.NEON_ORANGE,
            'socks5': Rainbow.NEON_PURPLE
        }
        type_color = type_colors.get(p_type.lower(), Rainbow.WHITE)
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        log_line = (
            f"{Rainbow.DIM}[{timestamp}]{Rainbow.RESET} "
            f"{Rainbow.NEON_GREEN}{Rainbow.BOLD}✓ LIVE{Rainbow.RESET} "
            f"{type_color}[{p_type.upper():6}]{Rainbow.RESET} "
            f"{Rainbow.BOLD}{proxy:21}{Rainbow.RESET} "
            f"{speed_color}{latency:>6.0f}ms{Rainbow.RESET} "
            f"{flag} {country_name:15} "
            f"{speed_text}"
        )
        print(log_line)
    
    @staticmethod
    def log_progress(checked: int, total: int, live: int, dead: int, rate: float, frame: int):
        """Hiển thị progress với animation"""
        progress = Animation.progress_bar(checked, total, width=35, rainbow=True)
        spinner = Animation.get_spinner_frame('braille', frame)
        
        colors = Rainbow.RAINBOW_GRADIENT
        color = colors[frame % len(colors)]
        
        sys.stdout.write(
            f"\r{color}{spinner}{Rainbow.RESET} "
            f"{progress} "
            f"{Rainbow.NEON_GREEN}✓{live}{Rainbow.RESET} "
            f"{Rainbow.RED}✗{dead}{Rainbow.RESET} "
            f"{Rainbow.NEON_YELLOW}⚡{rate:.1f}/s{Rainbow.RESET} "
            f"{Rainbow.CYAN}[{checked}/{total}]{Rainbow.RESET}  "
        )
        sys.stdout.flush()
    
    @staticmethod
    def log_scraping(source_name: str, count: int, p_type: str, frame: int):
        """Log nguồn proxy được scrape"""
        spinner = Animation.get_spinner_frame('dots', frame)
        color = Rainbow.RAINBOW_GRADIENT[frame % len(Rainbow.RAINBOW_GRADIENT)]
        
        type_colors = {
            'http': Rainbow.NEON_BLUE,
            'https': Rainbow.NEON_GREEN,
            'socks4': Rainbow.NEON_ORANGE,
            'socks5': Rainbow.NEON_PURPLE
        }
        type_color = type_colors.get(p_type.lower(), Rainbow.WHITE)
        
        print(
            f"{color}{spinner}{Rainbow.RESET} "
            f"{Rainbow.NEON_GREEN}+{count:5}{Rainbow.RESET} "
            f"{type_color}[{p_type.upper():6}]{Rainbow.RESET} "
            f"{Rainbow.DIM}{source_name}{Rainbow.RESET}"
        )
    
    @staticmethod
    def summary(stats: Stats, output_dir: str):
        """Hiển thị summary cuối cùng"""
        elapsed = time.time() - stats.start_time
        
        Display.section_header("📊 KẾT QUẢ TỔNG HỢP", "🎯")
        
        # Main stats box
        box_width = 60
        print(f"\n{Rainbow.CYAN}╔{'═' * box_width}╗{Rainbow.RESET}")
        print(f"{Rainbow.CYAN}║{Rainbow.RESET}{'🎉 HOÀN THÀNH KIỂM TRA 🎉'.center(box_width)}{Rainbow.CYAN}║{Rainbow.RESET}")
        print(f"{Rainbow.CYAN}╠{'═' * box_width}╣{Rainbow.RESET}")
        
        stats_lines = [
            (f"⏱️  Thời gian", f"{elapsed:.2f}s"),
            (f"📊 Tổng đã check", f"{stats.total_checked:,}"),
            (f"✅ Tổng LIVE", f"{stats.total_live:,}"),
            (f"❌ Tổng DEAD", f"{stats.total_dead:,}"),
            (f"📈 Tỷ lệ sống", f"{(stats.total_live/max(stats.total_checked,1)*100):.2f}%"),
            (f"⚡ Tốc độ check", f"{stats.get_rate():.1f} proxy/s"),
            (f"📶 Ping trung bình", f"{stats.get_avg_speed():.0f}ms"),
        ]
        
        for label, value in stats_lines:
            label_str = f"  {label}".ljust(25)
            value_str = f"{value}".rjust(box_width - 27)
            print(f"{Rainbow.CYAN}║{Rainbow.RESET}{Rainbow.YELLOW}{label_str}{Rainbow.RESET}:{Rainbow.NEON_GREEN}{value_str}{Rainbow.RESET}{Rainbow.CYAN}║{Rainbow.RESET}")
        
        print(f"{Rainbow.CYAN}╚{'═' * box_width}╝{Rainbow.RESET}")
        
        # Stats by type
        print(f"\n{Rainbow.BOLD}{Rainbow.NEON_PURPLE}📁 THỐNG KÊ THEO LOẠI:{Rainbow.RESET}")
        for p_type, data in stats.by_type.items():
            if data['live'] > 0:
                type_color = {'http': Rainbow.NEON_BLUE, 'https': Rainbow.NEON_GREEN, 
                              'socks4': Rainbow.NEON_ORANGE, 'socks5': Rainbow.NEON_PURPLE}.get(p_type, Rainbow.WHITE)
                print(f"  {type_color}▸ {p_type.upper():8}{Rainbow.RESET}: "
                      f"{Rainbow.NEON_GREEN}{data['live']:5} live{Rainbow.RESET} / "
                      f"{Rainbow.RED}{data['dead']:5} dead{Rainbow.RESET}")
        
        # Top countries
        print(f"\n{Rainbow.BOLD}{Rainbow.NEON_PURPLE}🌍 TOP QUỐC GIA:{Rainbow.RESET}")
        sorted_countries = sorted(stats.by_country.items(), key=lambda x: x[1]['live'], reverse=True)[:10]
        for country, data in sorted_countries:
            flag = GeoIP.get_flag(country)
            name = GeoIP.get_name(country)
            print(f"  {flag} {name:20}: {Rainbow.NEON_GREEN}{data['live']:5} proxies{Rainbow.RESET}")
        
        # Speed distribution
        print(f"\n{Rainbow.BOLD}{Rainbow.NEON_PURPLE}⚡ PHÂN BỐ TỐC ĐỘ:{Rainbow.RESET}")
        print(f"  {Rainbow.NEON_GREEN}🚀 Fast (<500ms):{Rainbow.RESET}     {len(stats.by_speed['fast']):5} proxies")
        print(f"  {Rainbow.YELLOW}📶 Medium (500-1500ms):{Rainbow.RESET} {len(stats.by_speed['medium']):5} proxies")
        print(f"  {Rainbow.RED}🐢 Slow (>1500ms):{Rainbow.RESET}     {len(stats.by_speed['slow']):5} proxies")
        
        # Output files
        print(f"\n{Rainbow.BOLD}{Rainbow.NEON_PURPLE}📂 FILE ĐÃ LƯU:{Rainbow.RESET}")
        print(f"  {Rainbow.DIM}Thư mục: {output_dir}{Rainbow.RESET}")
        
        Display.section_header("🙏 CẢM ƠN ĐÃ SỬ DỤNG", "💖")
        
# ═══════════════════════════════════════════════════════════════════════════════
#                          🚀 OPTIMIZATION SYSTEMS 🚀
# ═══════════════════════════════════════════════════════════════════════════════

class DNSCache:
    """🗂️ Cache DNS để tránh resolve lại nhiều lần"""
    
    def __init__(self, maxsize: int = 10000, ttl: int = 3600):
        self.cache = {}
        self.ttl = ttl
        self.maxsize = maxsize
        self.lock = asyncio.Lock()
        self.hits = 0
        self.misses = 0
    
    async def resolve(self, hostname: str) -> str:
        """Resolve hostname với caching"""
        async with self.lock:
            now = time.time()
            if hostname in self.cache:
                ip, expiry = self.cache[hostname]
                if now < expiry:
                    self.hits += 1
                    return ip
                else:
                    del self.cache[hostname]
        
        try:
            loop = asyncio.get_running_loop()
            ip = await loop.run_in_executor(None, lambda: socket.gethostbyname(hostname))
            
            async with self.lock:
                if len(self.cache) < self.maxsize:
                    self.cache[hostname] = (ip, time.time() + self.ttl)
                self.misses += 1
            return ip
        except:
            return None
    
    def get_stats(self) -> dict:
        total = self.hits + self.misses
        hit_rate = (self.hits / total * 100) if total > 0 else 0
        return {
            'hits': self.hits,
            'misses': self.misses,
            'hit_rate': f"{hit_rate:.1f}%",
            'cached_entries': len(self.cache)
        }

class BatchGeoIP:
    """🌍 Batch lookup GeoIP - gom nhóm IP lookup 1 lần"""
    
    BATCH_API = "http://ip-api.com/batch"
    MAX_BATCH_SIZE = 100
    
    def __init__(self):
        self.cache = {}
        self.lock = asyncio.Lock()
    
    async def batch_lookup(self, ips: List[str], session: aiohttp.ClientSession) -> Dict[str, Tuple[str, str, str]]:
        results = {}
        uncached_ips = []
        
        for ip in ips:
            if ip in self.cache:
                results[ip] = self.cache[ip]
            else:
                uncached_ips.append(ip)
        
        if not uncached_ips:
            return results
        
        # Deduplicate IPs for lookup
        uncached_ips = list(set(uncached_ips))
        
        batches = [uncached_ips[i:i + self.MAX_BATCH_SIZE] 
                   for i in range(0, len(uncached_ips), self.MAX_BATCH_SIZE)]
        
        for batch in batches:
            try:
                payload = [{"query": ip, "fields": "status,countryCode,city,isp"} for ip in batch]
                async with session.post(self.BATCH_API, json=payload, timeout=aiohttp.ClientTimeout(total=10)) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        for item in data:
                            ip = item.get('query')
                            if item.get('status') == 'success':
                                val = (item.get('countryCode', 'UNKNOWN'), item.get('city', ''), item.get('isp', ''))
                            else:
                                val = ('UNKNOWN', '', '')
                            results[ip] = val
                            self.cache[ip] = val
            except:
                pass
        
        return results
    
    async def get_country(self, ip: str, session: aiohttp.ClientSession) -> Tuple[str, str, str]:
        if ip in self.cache:
            return self.cache[ip]
        # Fallback to single lookup if not in batch cache
        return await GeoIP.get_country_async(ip, session)

class ConnectionPoolManager:
    """🔌 Quản lý Connection Pool"""
    
    def __init__(self, pool_size: int = 200, keepalive_timeout: int = 30):
        self.pool_size = pool_size
        self.keepalive_timeout = keepalive_timeout
        self.http_connector = None
        self.socks_connectors = {}
        self.socks_lock = asyncio.Lock()
        
    async def get_http_connector(self) -> TCPConnector:
        if self.http_connector is None or self.http_connector.closed:
            self.http_connector = TCPConnector(
                limit=self.pool_size,
                limit_per_host=20,
                keepalive_timeout=self.keepalive_timeout,
                enable_cleanup_closed=True,
                ttl_dns_cache=300,
                use_dns_cache=True,
            )
        return self.http_connector
    
    async def close_all(self):
        if self.http_connector:
            await self.http_connector.close()
        
        # Close any remaining socks connectors if we were caching them (removed for optimization)
        async with self.socks_lock:
            for connector in self.socks_connectors.values():
                await connector.close()
            self.socks_connectors.clear()

class BloomFilter:
    """🎯 Bloom Filter - Loại duplicate cực nhanh"""
    
    def __init__(self, expected_elements: int = 1000000, false_positive_rate: float = 0.01):
        self.size = int(-(expected_elements * math.log(false_positive_rate)) / (math.log(2) ** 2))
        self.hash_count = int((self.size / expected_elements) * math.log(2))
        self.bit_array = bytearray(math.ceil(self.size / 8))
        self.count = 0
        self.use_mmh3 = False
        try:
            import mmh3
            self.use_mmh3 = True
        except ImportError:
            pass
    
    def _hashes(self, item: str) -> List[int]:
        if self.use_mmh3:
            import mmh3
            h1 = mmh3.hash(item, 0)
            h2 = mmh3.hash(item, h1)
        else:
            h1 = int(hashlib.md5(item.encode()).hexdigest(), 16)
            h2 = int(hashlib.sha1(item.encode()).hexdigest(), 16)
        return [(h1 + i * h2) % self.size for i in range(self.hash_count)]
    
    def add(self, item: str):
        for index in self._hashes(item):
            self.bit_array[index // 8] |= (1 << (index % 8))
        self.count += 1
    
    def contains(self, item: str) -> bool:
        for index in self._hashes(item):
            if not (self.bit_array[index // 8] & (1 << (index % 8))):
                return False
        return True
        
    def add_if_not_exists(self, item: str) -> bool:
        if self.contains(item):
            return False
        self.add(item)
        return True

class ProxyStream:
    """💾 Xử lý proxy theo chunks"""
    @staticmethod
    def chunk_list(lst: List, chunk_size: int):
        it = iter(lst)
        while True:
            chunk = list(islice(it, chunk_size))
            if not chunk:
                break
            yield chunk

# ═══════════════════════════════════════════════════════════════════════════════
#                           PROXY CHECKER ENGINE 🔍
# ═══════════════════════════════════════════════════════════════════════════════

class ProxyChecker:
    """🔍 Engine kiểm tra proxy mạnh mẽ (Optimized)"""
    
    def __init__(self, real_ip: str, stats: Stats, output_manager):
        self.real_ip = real_ip
        self.stats = stats
        self.output = output_manager
        
        # Optimization Components
        self.dns_cache = DNSCache(maxsize=10000, ttl=3600)
        self.batch_geo = BatchGeoIP()
        self.pool_manager = ConnectionPoolManager(pool_size=Config.MAX_CONCURRENT)
        self._http_session = None
    
    @staticmethod
    def is_cloudflare_ip(ip: str) -> bool:
        """Kiểm tra có phải IP Cloudflare không"""
        return any(ip.startswith(prefix) for prefix in Config.CF_IP_PREFIXES)
    
    @staticmethod
    def get_random_headers() -> dict:
        return {
            "User-Agent": random.choice(Config.USER_AGENTS),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "close",
        }
        
    async def get_http_session(self) -> aiohttp.ClientSession:
        if self._http_session is None or self._http_session.closed:
            connector = await self.pool_manager.get_http_connector()
            self._http_session = aiohttp.ClientSession(
                connector=connector,
                timeout=aiohttp.ClientTimeout(total=Config.TIMEOUT_HTTP),
                headers=self.get_random_headers()
            )
        return self._http_session
    
    async def cleanup(self):
        """Dọn dẹp tài nguyên"""
        if self._http_session and not self._http_session.closed:
            await self._http_session.close()
        await self.pool_manager.close_all()

    async def check_proxy_deep(self, proxy: str, p_type: str, session: aiohttp.ClientSession) -> Dict:
        """Kiểm tra proxy sâu đến cốt lõi"""
        result = {
            'proxy': proxy,
            'type': p_type,
            'alive': False,
            'latency': 0,
            'country': '',
            'city': '',
            'isp': '',
            'anonymity': 'unknown',
            'ssl_support': False,
            'response_ip': ''
        }
        
        # DNS Cache Resolution
        ip_part = proxy.split(':')[0]
        if not re.match(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', ip_part):
            resolved_ip = await self.dns_cache.resolve(ip_part)
            if not resolved_ip:
                return result
            ip_part = resolved_ip
            
        if self.is_cloudflare_ip(ip_part):
            return result
        
        timeout_val = Config.TIMEOUT_SOCKS if p_type.startswith("socks") else Config.TIMEOUT_HTTP
        headers = self.get_random_headers()
        target = random.choice(Config.TEST_URLS)
        
        for attempt in range(Config.MAX_RETRIES):
            t0 = time.time()
            try:
                if p_type in ['http', 'https']:
                    proxy_url = f"http://{proxy}"
                    async with session.get(
                        target, 
                        proxy=proxy_url, 
                        headers=headers, 
                        timeout=aiohttp.ClientTimeout(total=timeout_val), 
                        ssl=False
                    ) as resp:
                        if resp.status == 200:
                            response_text = await resp.text()
                            # Extract IP from response to be safe
                            ip_match = re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', response_text)
                            if ip_match:
                                response_ip = ip_match.group(0)
                            else:
                                response_ip = response_text.strip()
                            latency = round((time.time() - t0) * 1000, 2)
                            
                            # Check if transparent (shows real IP)
                            if response_ip == self.real_ip:
                                result['anonymity'] = 'transparent'
                                return result  # Skip transparent proxies
                            
                            result['alive'] = True
                            result['latency'] = latency
                            result['response_ip'] = response_ip
                            result['anonymity'] = 'anonymous'  # Basic anonymity
                            
                            # Get country info
                            # Use BatchGeoIP cache
                            result['country'], result['city'], result['isp'] = await self.batch_geo.get_country(ip_part, session)
                            
                            # Check SSL support (for HTTP proxies)
                            if p_type == 'http' and Config.CHECK_SSL:
                                try:
                                    async with session.get(
                                        "https://www.google.com",
                                        proxy=proxy_url,
                                        headers=headers,
                                        timeout=aiohttp.ClientTimeout(total=3),
                                        ssl=False
                                    ) as ssl_resp:
                                        if ssl_resp.status == 200:
                                            result['ssl_support'] = True
                                except:
                                    pass
                            
                            return result
                else:
                    # SOCKS proxy
                    connector = aiohttp_socks.ProxyConnector.from_url(f"{p_type}://{proxy}", rdns=True, ssl=False)
                    async with aiohttp.ClientSession(connector=connector, headers=headers) as socks_session:
                        async with socks_session.get(
                            target, 
                            timeout=aiohttp.ClientTimeout(total=timeout_val), 
                            ssl=False
                        ) as resp:
                            if resp.status == 200:
                                response_text = await resp.text()
                                # Extract IP from response to be safe
                                ip_match = re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', response_text)
                                if ip_match:
                                    response_ip = ip_match.group(0)
                                else:
                                    response_ip = response_text.strip()
                                latency = round((time.time() - t0) * 1000, 2)
                                
                                if response_ip == self.real_ip:
                                    result['anonymity'] = 'transparent'
                                    return result
                                
                                result['alive'] = True
                                result['latency'] = latency
                                result['response_ip'] = response_ip
                                result['anonymity'] = 'anonymous'
                                
                                # Get country
                                result['country'], result['city'], result['isp'] = await self.batch_geo.get_country(ip_part, session)
                                
                                return result
                                
                    # Connector is closed when session context exits
                    pass
                    
            except Exception as e:
                if Config.DEBUG:
                    print(f"[DEBUG] {proxy}: {e}")
                continue
        
        return result
    
    async def check_batch(self, proxies: List[str], p_type: str):
        """Check batch proxy với đa luồng mạnh mẽ"""
        sem = asyncio.Semaphore(Config.MAX_CONCURRENT)
        total = len(proxies)
        checked = [0]
        frame = [0]
        
        async def worker(proxy: str):
            async with sem:
                async with aiohttp.ClientSession() as session:
                    result = await self.check_proxy_deep(proxy, p_type, session)
                    
                    checked[0] += 1
                    frame[0] += 1
                    self.stats.increment_checked()
                    
                    if result['alive']:
                        self.stats.add_live(
                            result['proxy'], 
                            result['type'], 
                            result['latency'], 
                            result['country'],
                            result['anonymity']
                        )
                        
                        # Save immediately
                        self.output.save_live(result)
                        
                        # Display log
                        Display.log_live(
                            result['proxy'], 
                            result['type'], 
                            result['latency'],
                            result['country'],
                            result['city'],
                            self.stats.total_live,
                            self.stats.total_checked,
                            self.stats.get_rate()
                        )
                    else:
                        self.stats.add_dead(p_type)
                        self.output.save_dead(result['proxy'], p_type)
                    
                    # Update progress every 10 checks
                    if checked[0] % 10 == 0:
                        Display.log_progress(
                            checked[0], total, 
                            self.stats.total_live, 
                            self.stats.total_dead,
                            self.stats.get_rate(),
                            frame[0]
                        )
        
        tasks = [worker(p) for p in proxies]
        await asyncio.gather(*tasks, return_exceptions=True)
        print()  # New line after progress

# ═══════════════════════════════════════════════════════════════════════════════
#                          💾 OUTPUT MANAGER 💾
# ═══════════════════════════════════════════════════════════════════════════════

class OutputManager:
    """💾 Quản lý lưu file output"""
    
    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.lock = threading.Lock()
        
        # Create directories
        self.dirs = {
            'main': output_dir,
            'live': os.path.join(output_dir, 'live'),
            'dead': os.path.join(output_dir, 'dead'),
            'countries': os.path.join(output_dir, 'countries'),
            'types': os.path.join(output_dir, 'types'),
            'speed': os.path.join(output_dir, 'speed'),
        }
        
        for d in self.dirs.values():
            os.makedirs(d, exist_ok=True)
        
        # File handles
        self.files = {}
    
    def _get_file(self, category: str, name: str):
        """Get or create file handle"""
        key = f"{category}_{name}"
        if key not in self.files:
            if category == 'countries':
                filepath = os.path.join(self.dirs['countries'], f"{name.lower()}_proxy.txt")
            elif category == 'types':
                filepath = os.path.join(self.dirs['types'], f"{name.lower()}_proxy.txt")
            elif category == 'speed':
                filepath = os.path.join(self.dirs['speed'], f"{name}_proxy.txt")
            else:
                filepath = os.path.join(self.dirs['main'], f"{name}.txt")
            
            self.files[key] = filepath
        return self.files[key]
    
    def save_live(self, result: Dict):
        """Lưu proxy live vào các file tương ứng"""
        proxy = result['proxy']
        p_type = result['type']
        country = result.get('country', 'UNKNOWN')
        latency = result.get('latency', 0)
        
        with self.lock:
            # Save to all live
            with open(self._get_file('main', 'all_live_proxy'), 'a') as f:
                f.write(f"{proxy}\n")
            
            # Save to type-specific file
            with open(self._get_file('types', p_type), 'a') as f:
                f.write(f"{proxy}\n")
            
            # Save to country-specific file
            if country and country != 'UNKNOWN':
                with open(self._get_file('countries', country), 'a') as f:
                    f.write(f"{proxy}\n")
                
                # Special file for VN
                if country == 'VN':
                    with open(os.path.join(self.dirs['main'], 'vnproxy.txt'), 'a') as f:
                        f.write(f"{proxy}\n")
            
            # Save to speed category
            if latency < 500:
                with open(self._get_file('speed', 'fast'), 'a') as f:
                    f.write(f"{proxy}\n")
            elif latency < 1500:
                with open(self._get_file('speed', 'medium'), 'a') as f:
                    f.write(f"{proxy}\n")
            else:
                with open(self._get_file('speed', 'slow'), 'a') as f:
                    f.write(f"{proxy}\n")
    
    def save_dead(self, proxy: str, p_type: str):
        """Lưu proxy dead"""
        with self.lock:
            with open(self._get_file('main', 'all_dead_proxy'), 'a') as f:
                f.write(f"{proxy}\n")
    
    def save_all_scraped(self, proxies: Dict[str, List[str]]):
        """Lưu tất cả proxy đã scrape"""
        all_proxies = []
        for p_type, proxy_list in proxies.items():
            all_proxies.extend(proxy_list)
            # Save by type
            with open(os.path.join(self.dirs['main'], f'all_{p_type}_scraped.txt'), 'w') as f:
                for p in proxy_list:
                    f.write(f"{p}\n")
        
        # Save all
        with open(os.path.join(self.dirs['main'], 'all_proxy.txt'), 'w') as f:
            for p in all_proxies:
                f.write(f"{p}\n")

# ═══════════════════════════════════════════════════════════════════════════════
#                          🕷️ PROXY SCRAPER 🕷️
# ═══════════════════════════════════════════════════════════════════════════════

class ProxyScraper:
    """🕷️ Engine scrape proxy siêu nhanh"""
    
    @staticmethod
    def detect_proxy_type(name: str, url: str) -> str:
        """Xác định loại proxy từ tên và URL"""
        name_lower = name.lower()
        url_lower = url.lower()
        
        if 'socks5' in name_lower or 'socks5' in url_lower:
            return 'socks5'
        elif 'socks4' in name_lower or 'socks4' in url_lower:
            return 'socks4'
        elif 'https' in name_lower and 'http' not in name_lower.replace('https', ''):
            return 'https'
        else:
            return 'http'
    
    @staticmethod
    def fetch_from_source(source_data: Tuple[str, str], frame: int) -> Tuple[str, int, List[str], str, bool]:
        """Fetch proxy từ một nguồn"""
        name, url = source_data
        proxies = []
        p_type = ProxyScraper.detect_proxy_type(name, url)
        
        try:
            response = requests.get(url, timeout=15, headers={
                'User-Agent': random.choice(Config.USER_AGENTS)
            })
            
            if response.status_code != 200:
                return name, 0, [], p_type, False
            
            content = response.text
            
            # Try Base64 decode if content looks like base64
            try:
                if ' ' not in content and len(content) > 20:
                    import base64
                    decoded = base64.b64decode(content).decode('utf-8', errors='ignore')
                    if re.search(r'\d+\.\d+\.\d+\.\d+', decoded):
                        content = decoded
            except:
                pass

            # Parse proxies
            proxy_pattern = re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}):(\d{1,5})')
            matches = proxy_pattern.findall(content)
            
            for ip, port in matches:
                # Basic validation
                port_int = int(port)
                if 1 <= port_int <= 65535:
                    proxies.append(f"{ip}:{port}")
            
            # Try JSON parsing if regex returns few results
            if len(proxies) < 5:
                try:
                    json_data = response.json()
                    items = []
                    if isinstance(json_data, dict):
                        if 'data' in json_data and isinstance(json_data['data'], list):
                            items = json_data['data']
                        elif 'items' in json_data and isinstance(json_data['items'], list):
                            items = json_data['items']
                    elif isinstance(json_data, list):
                        items = json_data
                    
                    for item in items:
                        if isinstance(item, dict):
                            ip = item.get('ip') or item.get('ipAddress')
                            port = item.get('port')
                            if ip and port:
                                proxies.append(f"{ip}:{port}")
                except:
                    pass
            
            return name, len(proxies), proxies, p_type, True
        except Exception as e:
            if Config.DEBUG:
                print(f"[DEBUG] Failed {name}: {e}")
            return name, 0, [], p_type, False
    
    @staticmethod
    def scrape_all(sources: List[Tuple[str, str]], num_sources: int = 0) -> Dict[str, List[str]]:
        """Scrape từ tất cả nguồn"""
        Display.section_header("🕷️ ĐANG THU THẬP PROXY", "📥")
        
        if 0 < num_sources < len(sources):
            selected = random.sample(sources, num_sources)
        else:
            selected = sources
        
        print(f"\n{Rainbow.NEON_YELLOW}📊 Sử dụng {len(selected)}/{len(sources)} nguồn{Rainbow.RESET}\n")
        
        candidates = {'http': [], 'https': [], 'socks4': [], 'socks5': []}
        total_raw = 0
        total_duplicates = 0
        frame = [0]
        
        # Bloom Filter for deduplication
        bloom = BloomFilter(expected_elements=500000, false_positive_rate=0.001)
        
        with ThreadPoolExecutor(max_workers=Config.SCRAPE_THREADS) as executor:
            futures = [executor.submit(ProxyScraper.fetch_from_source, src, frame[0]) for src in selected]
            
            for future in concurrent.futures.as_completed(futures):
                frame[0] += 1
                name, count, site_proxies, p_type, success = future.result()
                
                if success and count > 0:
                    total_raw += count
                    
                    unique_proxies = []
                    for proxy in site_proxies:
                        normalized = proxy.strip().lower()
                        if bloom.add_if_not_exists(normalized):
                            unique_proxies.append(proxy)
                        else:
                            total_duplicates += 1
                            
                    candidates[p_type].extend(unique_proxies)
                    Display.log_scraping(name, count, p_type, frame[0])
        
        # Summary
        print(f"\n{Rainbow.BOLD}{Rainbow.NEON_GREEN}📊 TỔNG HỢP THU THẬP:{Rainbow.RESET}")
        print(f"  {Rainbow.GOLD}Raw:{Rainbow.RESET}    {total_raw:,}")
        print(f"  {Rainbow.RED}Dupes:{Rainbow.RESET}  {total_duplicates:,}")
        print(f"  {Rainbow.NEON_BLUE}HTTP:{Rainbow.RESET}   {len(candidates['http']):,} proxies")
        print(f"  {Rainbow.NEON_GREEN}HTTPS:{Rainbow.RESET}  {len(candidates['https']):,} proxies")
        print(f"  {Rainbow.NEON_ORANGE}SOCKS4:{Rainbow.RESET} {len(candidates['socks4']):,} proxies")
        print(f"  {Rainbow.NEON_PURPLE}SOCKS5:{Rainbow.RESET} {len(candidates['socks5']):,} proxies")
        total_unique = sum(len(v) for v in candidates.values())
        print(f"  {Rainbow.GOLD}TỔNG:{Rainbow.RESET}   {total_unique:,} unique / {total_raw:,} raw")
        
        return candidates

# ═══════════════════════════════════════════════════════════════════════════════
#                          🛠️ UTILITIES 🛠️
# ═══════════════════════════════════════════════════════════════════════════════

def check_internet():
    """Kiểm tra kết nối Internet"""
    try:
        requests.get("https://www.google.com/", timeout=5)
        return True
    except:
        print(f"{Rainbow.RED}[!] Không có kết nối Internet!{Rainbow.RESET}")
        sys.exit(1)

def get_real_ip() -> str:
    """Lấy IP thật của máy"""
    # Combine lists for fallback
    targets = Config.IP_CHECK_JSON + Config.IP_CHECK_TEXT
    random.shuffle(targets)
    
    print(f"\n{Rainbow.NEON_YELLOW}🔍 Đang xác định IP máy...{Rainbow.RESET}", end="")
    
    for url in targets:
        try:
            resp = requests.get(url, timeout=5)
            if resp.status_code == 200:
                # Extract IP using regex to handle both JSON and Text responses
                ip_match = re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', resp.text)
                if ip_match:
                    ip = ip_match.group(0)
                    print(f"\r{Rainbow.NEON_GREEN}✓ IP Máy: {ip}{Rainbow.RESET}          ")
                    return ip
        except:
            continue
    
    print(f"\r{Rainbow.RED}[!] Không thể lấy IP thật{Rainbow.RESET}          ")
    return "0.0.0.0"

def get_user_config(total_sources: int) -> Tuple[int, int, int, int]:
    """Lấy cấu hình từ người dùng"""
    Display.section_header("⚙️ CẤU HÌNH CHƯƠNG TRÌNH", "🔧")
    
    print(f"\n{Rainbow.NEON_YELLOW}📊 Tổng nguồn có sẵn: {total_sources}{Rainbow.RESET}")
    
    # Number of sources
    while True:
        try:
            num = input(f"{Rainbow.CYAN}➤ Số nguồn sử dụng (0 = tất cả, mặc định 20): {Rainbow.RESET}").strip()
            if not num:
                num_sources = 20
            else:
                num_sources = int(num)
            
            if num_sources == 0 or 1 <= num_sources <= total_sources:
                break
            print(f"{Rainbow.RED}⚠ Nhập từ 0 đến {total_sources}{Rainbow.RESET}")
        except ValueError:
            print(f"{Rainbow.RED}⚠ Vui lòng nhập số!{Rainbow.RESET}")
    
    # Concurrent connections
    while True:
        try:
            conc = input(f"{Rainbow.CYAN}➤ Số kết nối đồng thời (mặc định {Config.MAX_CONCURRENT}): {Rainbow.RESET}").strip()
            if not conc:
                concurrent = Config.MAX_CONCURRENT
            else:
                concurrent = int(conc)
            
            if concurrent > 0:
                break
        except ValueError:
            pass
    
    # Timeout
    while True:
        try:
            tout = input(f"{Rainbow.CYAN}➤ Timeout giây (mặc định {Config.TIMEOUT_HTTP}): {Rainbow.RESET}").strip()
            if not tout:
                t_http, t_socks = Config.TIMEOUT_HTTP, Config.TIMEOUT_SOCKS
            else:
                t = int(tout)
                t_http, t_socks = t, t + 3
            break
        except ValueError:
            pass
    
    print(f"\n{Rainbow.NEON_GREEN}✓ Cấu hình đã lưu!{Rainbow.RESET}")
    return num_sources, concurrent, t_http, t_socks

# ═══════════════════════════════════════════════════════════════════════════════
#                          🚀 MAIN FUNCTION 🚀
# ═══════════════════════════════════════════════════════════════════════════════

async def main_async():
    """Hàm chính chạy async"""
    Display.clear()
    Display.banner()
    
    print("🔌 Đang kiểm tra server...")
    if not check_server():
        print("⛔ Server đang TẮT – Tool không thể chạy")
        input("Nhấn Enter để thoát...")
        sys.exit(0)

    print("✅ Server đang MỞ – Tool bắt đầu chạy\n")
    time.sleep(1)
    
    # Check internet
    check_internet()
    
    # Get real IP
    real_ip = get_real_ip()
    
    # Deduplicate PROXY_SOURCES based on URL
    global PROXY_SOURCES
    seen_urls = set()
    unique_sources = []
    for name, url in PROXY_SOURCES:
        if url.strip() not in seen_urls:
            seen_urls.add(url.strip())
            unique_sources.append((name, url))
    PROXY_SOURCES = unique_sources
    
    # Get user config
    num_sources, concurrent, t_http, t_socks = get_user_config(len(PROXY_SOURCES))
    
    # Update config
    Config.MAX_CONCURRENT = concurrent
    Config.TIMEOUT_HTTP = t_http
    Config.TIMEOUT_SOCKS = t_socks
    
    # Initialize
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = f"proxy_output_{timestamp}"
    
    stats = Stats()
    output = OutputManager(output_dir)
    checker = ProxyChecker(real_ip, stats, output)
    
    # Scrape proxies
    candidates = ProxyScraper.scrape_all(PROXY_SOURCES, num_sources)
    
    # Save all scraped
    output.save_all_scraped(candidates)
    
    # Check proxies
    Display.section_header("🔍 KIỂM TRA PROXY", "⚡")
    
    total_proxies = sum(len(v) for v in candidates.values())
    stats.total_scraped = total_proxies # Set total for progress
    print(f"\n{Rainbow.NEON_YELLOW}📊 Tổng cần kiểm tra: {total_proxies:,} proxies{Rainbow.RESET}")
    print(f"{Rainbow.NEON_YELLOW}⚡ Đa luồng: {Config.MAX_CONCURRENT} concurrent{Rainbow.RESET}\n")
    
    stats.start_time = time.time()
    
    for p_type in ['http', 'https', 'socks4', 'socks5']:
        if candidates[p_type]:
            type_colors = {
                'http': Rainbow.NEON_BLUE,
                'https': Rainbow.NEON_GREEN,
                'socks4': Rainbow.NEON_ORANGE,
                'socks5': Rainbow.NEON_PURPLE
            }
            color = type_colors.get(p_type, Rainbow.WHITE)
            
            print(f"\n{color}{Rainbow.BOLD}{'='*60}{Rainbow.RESET}")
            print(f"{color}{Rainbow.BOLD}▶ CHECKING {p_type.upper()} ({len(candidates[p_type]):,} proxies){Rainbow.RESET}")
            print(f"{color}{Rainbow.BOLD}{'='*60}{Rainbow.RESET}\n")
            
            # Process in chunks using ProxyStream
            chunk_size = 500
            for chunk in ProxyStream.chunk_list(candidates[p_type], chunk_size):
                await checker.check_batch(chunk, p_type)
    
    # Cleanup resources
    await checker.cleanup()
    
    # Display summary
    Display.summary(stats, output_dir)

def main():
    """Entry point"""
    try:
        if sys.platform == 'win32':
            asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        
        asyncio.run(main_async())
    except KeyboardInterrupt:
        print(f"\n\n{Rainbow.RED}{Rainbow.BOLD}[!] Đã dừng bởi người dùng{Rainbow.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Rainbow.RED}[ERROR] {e}{Rainbow.RESET}")
        if Config.DEBUG:
            import traceback
            traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()