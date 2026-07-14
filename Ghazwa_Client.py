import socket
import json
import time
import threading
import queue
import random
import sys
import re
import os
from colorama import Fore, Style, init, Back

init(autoreset=True)

def get_terminal_width():
    """Get terminal width for centering"""
    try:
        return os.get_terminal_size().columns
    except:
        return 80

def center_text(text):
    """Center text in terminal"""
    width = get_terminal_width()
    return text.center(width)

def print_flashing_star_loading():
    """Flashing star loading screen with red hacker theme"""
    print("\033[2J\033[H")
    
    star_lines = [
        ".'                                               ",
        "     xMNd'                                      ,l.   ",
        "      oMMMNx,                               .:kNMx    ",
        "       :WK.:ONx,                         'oKWWMW:     ",
        "        'N0.  :ONk;                  .:kNOc..NX.      ",
        "         .KX.    ;kNk;            'oKXd,   ,NO        ",
        "           ON,      ;kNO:     .:kNOc.     lWo         ",
        "            dWc        ,xWOloKXd,        OW;          ",
        "             cWd       .cNWKNMo.       .XX.           ",
        "              ,NO   ,dXKd'   'dXKl.   ;Wk             ",
        "               'WN0Nk:.         .oXKoxWo              ",
        "             ,dXXNM:               :MMMd.             ",
        "         .cONk:.  xW:             .XK'.lKXo.          ",
        "      ,dXXo'       lMo           :Wk     .lKXd'       ",
        "   .OWMMM0xxxxxxxxxOMMKxxxxxxxxx0MM0xxxxxxx0MMMX'     ",
        "    .................:NMo.....oMN:..............      ",
        "                      .KX.   'N0.                     ",
        "                        kW; cWx                       ",
        "                         oMWW:                        ",
        "                          xXc                         "
    ]
    
    colors = [
        "\033[91m", "\033[31m", "\033[38;5;196m", 
        "\033[38;5;88m", "\033[38;5;124m", "\033[38;5;160m",
    ]
    
    for frame in range(10):
        print("\033[2J\033[H")
        current_color = random.choice(colors)
        
        for line in star_lines:
            centered_line = center_text(line)
            print(f"{current_color}{centered_line}\033[0m")
        
        loading_dots = "." * (frame % 4)
        loading_text = f"INITIALIZING GHAZWA SYSTEM{loading_dots}"
        print(f"\n\033[38;5;196m{center_text(loading_text)}\033[0m")
        
        progress = min(100, frame * 12)
        bar_length = 40
        filled = int(bar_length * progress / 100)
        bar = "█" * filled + "░" * (bar_length - filled)
        progress_text = f"[{bar}] {progress}%"
        print(f"\n\033[91m{center_text(progress_text)}\033[0m")
        
        status_messages = [
            "BREACHING SECURITY PROTOCOLS", "LOADING CYBER WEAPONS", "INITIALIZING NEURAL NETWORK", 
            "COMPROMISING TARGET SYSTEMS", "ESTABLISHING ENCRYPTED CHANNEL", "ACTIVATING STEALTH MODE",
            "LOADING EXPLOIT DATABASE", "INITIALIZING MISSION CONTROL", "SYNCING WITH COMMAND SERVER", "READY FOR DEPLOYMENT"
        ]
        
        if frame < len(status_messages):
            status = status_messages[frame]
            print(f"\n\033[38;5;88m{center_text('▶ ' + status)}\033[0m")
        
        time.sleep(0.3)
    
    for flash in range(3):
        print("\033[2J\033[H")
        if flash % 2 == 0:
            color = "\033[91m"
        else:
            color = "\033[38;5;196m"
            
        for line in star_lines:
            centered_line = center_text(line)
            print(f"{color}{centered_line}\033[0m")
        
        print(f"\n\033[91m{center_text('⚠ SYSTEM READY ⚠')}\033[0m")
        time.sleep(0.2)

def print_ghazwa_banner():
    """Main banner after loading"""
    print("\033[2J\033[H")
    
    banner_lines = [
        r" ██████╗ ██╗  ██╗ █████╗ ███████╗██╗    ██╗ █████╗ ",
        r"██╔════╝ ██║  ██║██╔══██╗╚══███╔╝██║    ██║██╔══██╗",
        r"██║  ███╗███████║███████║  ███╔╝ ██║ █╗ ██║███████║",
        r"██║   ██║██╔══██║██╔══██║ ███╔╝  ██║███╗██║██╔══██║",
        r"╚██████╔╝██║  ██║██║  ██║███████╗╚███╔███╔╝██║  ██║",
        r" ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═╝"
    ]
    
    colors = ["\033[31m", "\033[91m", "\033[38;5;196m", "\033[38;5;88m"]
    
    for i, line in enumerate(banner_lines):
        color = colors[i % len(colors)]
        print(f"{color}{center_text(line)}\033[0m")
    
    print(f"\033[91m{center_text('[SYSTEM COMPROMISED] ACCESS: UNAUTHORIZED STATUS: [RED ALERT]')}\033[0m")

def matrix_rain_loading():
    """Matrix-style code rain loading"""
    print("\033[2J\033[H")
    
    chars = "01█▓▒░║╬╔╗╝╚╣╠"
    width = get_terminal_width()
    
    for frame in range(15):
        print("\033[H")
        
        for line in range(12):
            rain_line = "".join(random.choice(chars) if random.random() > 0.6 else " " for _ in range(min(80, width)))
            color = random.choice(["\033[92m", "\033[32m"]) if random.random() > 0.8 else "\033[91m"
            print(f"{color}{center_text(rain_line)}\033[0m")
        
        statuses = ["DECRYPTING", "ANALYZING", "COMPILING", "EXECUTING", "CONNECTING"]
        status = statuses[frame % len(statuses)]
        dots = "." * (frame % 4)
        
        print(f"\n\033[38;5;196m{center_text(f'» {status} GHAZWA PROTOCOL{dots} «')}\033[0m")
        
        progress = min(100, (frame + 1) * 7)
        bar_length = 30
        filled = int(bar_length * progress / 100)
        bar = "█" * filled + "░" * (bar_length - filled)
        print(f"\033[92m{center_text(f'[{bar}] {progress}%')}\033[0m")
        
        time.sleep(0.2)

class InputValidator:
    """Client-side input validation"""
    
    @staticmethod
    def validate_username(username):
        if not username or len(username) < 3 or len(username) > 20:
            return False, "Username must be 3-20 characters long"
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            return False, "Username can only contain letters, numbers, and underscores"
        return True, "Valid username"
    
    @staticmethod
    def validate_password(password):
        if not password or len(password) < 4:
            return False, "Password must be at least 4 characters long"
        return True, "Valid password"
    
    @staticmethod
    def validate_mission_title(title):
        if not title or len(title.strip()) < 5 or len(title) > 100:
            return False, "Mission title must be 5-100 characters long"
        return True, "Valid mission title"
    
    @staticmethod
    def validate_mission_description(description):
        if not description or len(description.strip()) < 10 or len(description) > 1000:
            return False, "Mission description must be 10-1000 characters long"
        return True, "Valid mission description"
    
    @staticmethod
    def validate_points(points):
        try:
            points_int = int(points)
            if points_int <= 0 or points_int > 10000:
                return False, "Points must be between 1 and 10000"
            return True, "Valid points amount"
        except (ValueError, TypeError):
            return False, "Points must be a valid number"
    
    @staticmethod
    def validate_message(text):
        if not text or len(text.strip()) == 0 or len(text) > 1000:
            return False, "Message must be 1-1000 characters long"
        return True, "Valid message"

class ConnectionManager:
    """Enhanced connection management with exponential backoff"""
    
    def __init__(self, client):
        self.client = client
        self.base_delay = 1
        self.max_delay = 60
        self.max_attempts = 5
    
    def exponential_backoff(self, attempt):
        delay = min(self.max_delay, self.base_delay * (2 ** attempt))
        jitter = random.uniform(0, delay * 0.1)
        return delay + jitter
    
    def attempt_reconnection(self):
        for attempt in range(self.max_attempts):
            delay = self.exponential_backoff(attempt)
            self.client.print_color(f"Reconnection attempt {attempt + 1}/{self.max_attempts} in {delay:.1f}s...", Fore.YELLOW)
            time.sleep(delay)
            
            try:
                if self.client.connect_to_server():
                    self.client.print_color("Reconnected successfully!", Fore.GREEN)
                    return True
            except Exception as e:
                self.client.print_color(f"Reconnection failed: {e}", Fore.RED)
                continue
        
        self.client.print_color("Maximum reconnection attempts reached.", Fore.RED)
        return False

class GhazwaClient:
    def __init__(self):
        self.connected = False
        self.username = None
        self.socket = None
        self.server_host = None
        self.server_port = 31331
        self.current_room = None
        self.online_users = []
        self.chat_rooms = []
        self.room_users = {}
        self.typing_users = set()
        self.is_admin = False
        self.user_points = 0
        self.user_reputation = 100
        self.user_rating = 5.0
        self.reconnect_attempts = 0
        self.max_reconnect_attempts = 5
        self.response_queue = queue.Queue()
        self.response_event = threading.Event()
        self.expected_response = None
        self.validator = InputValidator()
        self.connection_manager = ConnectionManager(self)
        
    def print_section_header(self, title, subtitle=""):
        print(f"\n{Fore.CYAN}>>> {Fore.RED}{title} {Fore.CYAN}<<<")
        if subtitle:
            print(f"{Fore.YELLOW}> {subtitle}")
        print(f"{Fore.CYAN}{'=' * 60}{Style.RESET_ALL}")

    def print_color(self, text, color=Fore.WHITE, style=Style.NORMAL, end="\n"):
        print(f"{style}{color}{text}{Style.RESET_ALL}", end=end)

    def get_server_info(self):
        self.print_section_header("SERVER CONNECTION", "Enter target server details")
        
        while True:
            self.server_host = input(f"{Fore.RED}[{Fore.WHITE}TARGET_IP{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ").strip()
            if not self.server_host:
                self.server_host = "localhost"
                break
            if self.server_host == "localhost" or re.match(r'^(\d{1,3}\.){3}\d{1,3}$', self.server_host):
                break
            else:
                self.print_color("Please enter a valid IP address or 'localhost'", Fore.RED)
        
        while True:
            port_input = input(f"{Fore.RED}[{Fore.WHITE}TARGET_PORT{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ").strip()
            if not port_input:
                self.server_port = 31331
                break
            try:
                port = int(port_input)
                if 1 <= port <= 65535:
                    self.server_port = port
                    break
                else:
                    self.print_color("Port must be between 1 and 65535", Fore.RED)
            except ValueError:
                self.print_color("Please enter a valid port number", Fore.RED)

    def connect_to_server(self):
        try:
            matrix_rain_loading()
            
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(10)
            
            self.print_color(f"TARGET: {self.server_host}:{self.server_port}", Fore.YELLOW)
            self.print_color("ESTABLISHING CONNECTION...", Fore.RED)
            
            self.socket.connect((self.server_host, self.server_port))
            self.socket.settimeout(0.5)
            self.connected = True
            self.reconnect_attempts = 0
            
            self.print_color("CONNECTION SECURED", Fore.GREEN)
            self.print_color("ENCRYPTION ACTIVE", Fore.GREEN)
            self.print_color("MISSION VERIFICATION: READY", Fore.GREEN)
            
            self.start_listener()
            return True
                
        except socket.timeout:
            self.print_color("CONNECTION TIMEOUT - TARGET UNREACHABLE", Fore.RED)
            return False
        except ConnectionRefusedError:
            self.print_color("CONNECTION REFUSED - TARGET ACTIVE?", Fore.RED)
            return False
        except socket.gaierror as e:
            self.print_color(f"NETWORK ERROR - CANNOT RESOLVE HOST: {e}", Fore.RED)
            return False
        except Exception as e:
            self.print_color(f"CONNECTION FAILED: {str(e)}", Fore.RED)
            return False

    def print_main_menu(self):
        self.print_section_header("MAIN TERMINAL", f"User: {self.username} | Points: {self.user_points} | Rep: {self.user_reputation}")
        
        menu_items = [
            f"{Fore.RED}[1]{Fore.WHITE} SYSTEM STATUS",
            f"{Fore.RED}[2]{Fore.WHITE} BROWSE MISSIONS", 
            f"{Fore.RED}[3]{Fore.WHITE} CREATE MISSION",
            f"{Fore.RED}[4]{Fore.WHITE} ACCEPT MISSION",
            f"{Fore.RED}[5]{Fore.WHITE} MY MISSIONS",
            f"{Fore.RED}[6]{Fore.WHITE} PENDING APPROVALS",
            f"{Fore.RED}[7]{Fore.WHITE} GENERAL CHAT",
            f"{Fore.RED}[8]{Fore.WHITE} USER NETWORK",
            f"{Fore.RED}[9]{Fore.WHITE} DIRECT MESSAGE"
        ]
        # Minimal transaction trigger - server will deliver as private message
        menu_items.append(f"{Fore.RED}[T]{Fore.WHITE} TRANSACTIONS")
        
        if self.is_admin:
            menu_items.append(f"{Fore.RED}[10]{Fore.WHITE} ADMIN CONSOLE")
            menu_items.append(f"{Fore.YELLOW}[11]{Fore.WHITE} DISCONNECT")
        else:
            menu_items.append(f"{Fore.YELLOW}[10]{Fore.WHITE} DISCONNECT")
        
        for i in range(0, len(menu_items), 2):
            line = "   " + menu_items[i].ljust(35)
            if i + 1 < len(menu_items):
                line += menu_items[i + 1]
            print(line)

    def print_chat_header(self):
        print(f"\n{Fore.CYAN}GENERAL CHAT ROOM - LIVE MESSAGES")
        print(f"{Fore.CYAN}{'=' * 60}{Style.RESET_ALL}")
        if self.current_room in self.room_users:
            users_count = len(self.room_users[self.current_room])
            print(f"{Fore.YELLOW}Online Users: {users_count}{Style.RESET_ALL}")

    def display_chat_message(self, message):
        if not self.current_room:
            return
            
        room_name = message.get("room_name", self.current_room)
        
        if room_name == self.current_room:
            time_str = message.get("time", "Unknown")[11:19] if "time" in message else "Unknown"
            
            if message.get("type") == "system":
                print(f"{Fore.YELLOW}[{time_str}] SYSTEM: {message['text']}{Style.RESET_ALL}")
            else:
                from_user = message.get('from_user') or message.get('from', 'Unknown')
                user_color = Fore.CYAN if from_user == self.username else Fore.RED
                print(f"{user_color}[{time_str}] {from_user}: {message['text']}{Style.RESET_ALL}")

    def display_private_message(self, message):
        time_str = message.get("time", "Unknown")[11:19]
        print(f"{Fore.MAGENTA}[{time_str}] PM from {message['from']}: {message['text']}{Style.RESET_ALL}")

    def handle_typing_indicator(self, message):
        if message["room_name"] == self.current_room:
            if message["typing"]:
                self.typing_users.add(message["username"])
            else:
                self.typing_users.discard(message["username"])
            
            if self.typing_users:
                typing_text = f"{Fore.YELLOW}TYPING: {', '.join(self.typing_users)}...{Style.RESET_ALL}"
                print(f"\r{typing_text.ljust(80)}", end="")
                print(f"\n{Fore.CYAN}[CHAT]{Fore.RED}>{Fore.WHITE} ", end="", flush=True)
            elif not self.typing_users:
                print("\r" + " " * 80 + "\r", end="")

    def start_listener(self):
        def listener():
            buffer = ""
            while self.connected:
                try:
                    data = self.socket.recv(4096).decode('utf-8')
                    if not data:
                        self.connected = False
                        self.print_color("DISCONNECTED FROM SERVER", Fore.RED)
                        break
                    
                    buffer += data
                    messages = []
                    
                    while buffer:
                        try:
                            message, idx = json.JSONDecoder().raw_decode(buffer)
                            messages.append(message)
                            buffer = buffer[idx:].lstrip()
                        except json.JSONDecodeError:
                            break
                    
                    for message in messages:
                        if (self.expected_response and 
                            not message.get('action') in ['chat_message', 'private_message', 'user_online', 'user_offline', 'server_log', 'mission_completion_pending', 'mission_confirmed', 'mission_rejected', 'rate_mission_completer', 'received_rating', 'mission_auto_approved', 'user_joined_room', 'user_left_room', 'user_typing', 'online_users_update']):
                            self.response_queue.put(message)
                            self.response_event.set()
                            self.expected_response = None
                        else:
                            self.handle_realtime_message(message)
                            
                except socket.timeout:
                    continue
                except BlockingIOError:
                    continue
                except ConnectionResetError:
                    self.connected = False
                    self.print_color("CONNECTION RESET BY SERVER", Fore.RED)
                    break
                except Exception as e:
                    if self.connected:
                        self.print_color(f"CONNECTION ERROR: {str(e)}", Fore.RED)
                    self.connected = False
                    break
        
        listener_thread = threading.Thread(target=listener, daemon=True)
        listener_thread.start()
    def handle_realtime_message(self, message):
        action = message.get("action")
        
        if action == "chat_message":
            if self.typing_users:
                print("\r" + " " * 80 + "\r", end="")
                self.typing_users.clear()
            self.display_chat_message(message)
            if self.current_room:
                print(f"{Fore.CYAN}[CHAT]{Fore.RED}>{Fore.WHITE} ", end="", flush=True)
        elif action == "user_joined_room":
            if message["room_name"] == self.current_room:
                self.room_users[self.current_room].add(message["username"])
                if self.typing_users:
                    print("\r" + " " * 80 + "\r", end="")
                print(f"{Fore.YELLOW}[SYSTEM] {message['username']} joined the chat{Style.RESET_ALL}")
                if self.current_room:
                    print(f"{Fore.CYAN}[CHAT]{Fore.RED}>{Fore.WHITE} ", end="", flush=True)
        elif action == "user_left_room":
            if message["room_name"] == self.current_room and message["username"] in self.room_users.get(self.current_room, set()):
                self.room_users[self.current_room].discard(message["username"])
                if self.typing_users:
                    print("\r" + " " * 80 + "\r", end="")
                print(f"{Fore.YELLOW}[SYSTEM] {message['username']} left the chat{Style.RESET_ALL}")
                if self.current_room:
                    print(f"{Fore.CYAN}[CHAT]{Fore.RED}>{Fore.WHITE} ", end="", flush=True)
        elif action == "user_typing":
            self.handle_typing_indicator(message)
        elif action == "user_online":
            self.online_users = message.get("online_users", [])
            if message["username"] != self.username:
                if self.typing_users:
                    print("\r" + " " * 80 + "\r", end="")
                print(f"{Fore.GREEN}[SYSTEM] {message['username']} is now online{Style.RESET_ALL}")
                if self.current_room:
                    print(f"{Fore.CYAN}[CHAT]{Fore.RED}>{Fore.WHITE} ", end="", flush=True)
        elif action == "user_offline":
            self.online_users = message.get("online_users", [])
            if message["username"] != self.username:
                if self.typing_users:
                    print("\r" + " " * 80 + "\r", end="")
                print(f"{Fore.RED}[SYSTEM] {message['username']} went offline{Style.RESET_ALL}")
                if self.current_room:
                    print(f"{Fore.CYAN}[CHAT]{Fore.RED}>{Fore.WHITE} ", end="", flush=True)
        elif action == "private_message":
            self.display_private_message(message)
        elif action == "server_log":
            if self.is_admin:
                self.display_server_log(message)
        elif action == "mission_completion_pending":
            self.handle_mission_pending(message)
        elif action == "mission_confirmed":
            self.handle_mission_confirmed(message)
        elif action == "mission_rejected":
            self.handle_mission_rejected(message)
        elif action == "rate_mission_completer":
            self.handle_rate_request(message)
        elif action == "received_rating":
            self.handle_received_rating(message)
        elif action == "mission_auto_approved":
            self.handle_mission_auto_approved(message)
        elif action == "online_users_update":
            if message["room_name"] == self.current_room:
                self.room_users[self.current_room] = set(message.get("users", []))

    def handle_mission_pending(self, message):
        mission_id = message.get("mission_id")
        mission_title = message.get("mission_title")
        completer = message.get("completer")
        
        self.print_section_header("MISSION PENDING APPROVAL", "Action Required")
        print(f"{Fore.YELLOW}Mission: {mission_title} (ID: {mission_id})")
        print(f"{Fore.CYAN}Completer: {completer}")
        print(f"{Fore.WHITE}Please confirm or reject this mission completion.")
        print(f"{Fore.GREEN}Use option [6] in main menu to manage pending approvals.{Style.RESET_ALL}")

    def handle_mission_confirmed(self, message):
        mission_id = message.get("mission_id")
        mission_title = message.get("mission_title")
        reward = message.get("reward", 0)
        
        self.print_section_header("MISSION CONFIRMED", "Points Awarded")
        print(f"{Fore.GREEN}Mission '{mission_title}' confirmed by publisher!")
        print(f"{Fore.YELLOW}You earned {reward} points!{Style.RESET_ALL}")
        self.user_points += reward

    def handle_mission_rejected(self, message):
        mission_id = message.get("mission_id")
        mission_title = message.get("mission_title")
        
        self.print_section_header("MISSION REJECTED", "Publisher did not confirm")
        print(f"{Fore.RED}Mission '{mission_title}' was not confirmed by the publisher.")
        print(f"{Fore.YELLOW}No points were awarded. The mission is available again.{Style.RESET_ALL}")

    def handle_mission_auto_approved(self, message):
        mission_id = message.get("mission_id")
        mission_title = message.get("mission_title")
        
        self.print_section_header("MISSION AUTO-APPROVED", "24 Hour Timeout")
        print(f"{Fore.GREEN}Mission '{mission_title}' was automatically approved!")
        print(f"{Fore.YELLOW}Publisher did not respond within 24 hours.{Style.RESET_ALL}")

    def handle_rate_request(self, message):
        mission_id = message.get("mission_id")
        mission_title = message.get("mission_title")
        completer = message.get("completer")
        
        self.print_section_header("RATE MISSION COMPLETION", "Your feedback is important")
        print(f"{Fore.CYAN}Mission: {mission_title}")
        print(f"{Fore.GREEN}Completer: {completer}")
        
        try:
            while True:
                rating_input = input(f"{Fore.YELLOW}Rate {completer}'s performance (1-5 stars): {Style.RESET_ALL}")
                try:
                    rating = int(rating_input)
                    if 1 <= rating <= 5:
                        response = self.send_request({
                            "action": "rate_mission_completion",
                            "username": self.username,
                            "mission_id": mission_id,
                            "completer": completer,
                            "rating": rating
                        })
                        
                        if response and response.get("status") == "success":
                            self.print_color("Rating submitted successfully!", Fore.GREEN)
                        else:
                            error_msg = response.get('message') if response else 'Unknown error'
                            self.print_color(f"Error submitting rating: {error_msg}", Fore.RED)
                        break
                    else:
                        self.print_color("Rating must be between 1 and 5", Fore.RED)
                except ValueError:
                    self.print_color("Please enter a valid number", Fore.RED)
        except KeyboardInterrupt:
            self.print_color("\nRating cancelled", Fore.YELLOW)

    def handle_received_rating(self, message):
        rater = message.get("rater")
        rating = message.get("rating")
        mission_id = message.get("mission_id")
        
        self.print_section_header("NEW RATING RECEIVED", "Reputation Updated")
        print(f"{Fore.GREEN}You received a {rating}-star rating from {rater}!")
        print(f"{Fore.YELLOW}Your reputation has been updated accordingly.{Style.RESET_ALL}")

    def display_server_log(self, message):
        log = message.get("log", {})
        time_str = log.get("timestamp", "Unknown")[11:19]
        log_type = log.get("type", "UNKNOWN")
        log_msg = log.get("message", "")
        username = log.get("username", "SYSTEM")
        print(f"{Fore.BLUE}[{time_str}] {log_type} ({username}): {log_msg}{Style.RESET_ALL}")

    def send_request(self, request, wait_for_response=True):
        if not self.connected:
            if not self.connection_manager.attempt_reconnection():
                self.print_color("NOT CONNECTED TO SERVER - RECONNECTION FAILED", Fore.RED)
                return None
            
        try:
            json_str = json.dumps(request)
            self.socket.sendall(json_str.encode('utf-8'))
            
            if not wait_for_response or request.get("action") in ["send_chat_message", "typing"]:
                return {"status": "success"}
                
            self.expected_response = request.get("action")
            self.response_event.clear()
            
            try:
                if self.response_event.wait(10):
                    response = self.response_queue.get_nowait()
                    return response
                else:
                    self.print_color("REQUEST TIMEOUT - NO RESPONSE FROM SERVER", Fore.RED)
                    self.expected_response = None
                    return None
            except queue.Empty:
                self.print_color("NO RESPONSE RECEIVED FROM SERVER", Fore.RED)
                return None
            
        except ConnectionResetError:
            self.print_color("CONNECTION LOST - ATTEMPTING TO RECONNECT...", Fore.RED)
            self.connected = False
            if self.connection_manager.attempt_reconnection():
                return self.send_request(request, wait_for_response)
            else:
                return None
        except BrokenPipeError:
            self.print_color("CONNECTION BROKEN - ATTEMPTING TO RECONNECT...", Fore.RED)
            self.connected = False
            if self.connection_manager.attempt_reconnection():
                return self.send_request(request, wait_for_response)
            else:
                return None
        except Exception as e:
            self.print_color(f"ERROR COMMUNICATING WITH SERVER: {str(e)}", Fore.RED)
            self.connected = False
            return None

    def login(self):
        self.print_section_header("AUTHENTICATION", "Enter your credentials")
        
        while True:
            username = input(f"{Fore.RED}[{Fore.WHITE}USERNAME{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_username(username)
            if is_valid:
                break
            else:
                self.print_color(message, Fore.RED)
        
        while True:
            password = input(f"{Fore.RED}[{Fore.WHITE}PASSWORD{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_password(password)
            if is_valid:
                break
            else:
                self.print_color(message, Fore.RED)
        
        response = self.send_request({
            "action": "login",
            "username": username,
            "password": password
        })
        
        if response and response.get("status") == "success":
            self.username = username
            self.online_users = response.get("online_users", [])
            self.is_admin = response.get("is_admin", False)
            self.user_points = response.get("points", 0)
            self.user_reputation = response.get("reputation", 100)
            self.user_rating = response.get("rating", 5.0)
            self.print_color("LOGIN SUCCESSFUL", Fore.GREEN)
            self.print_color(f"WELCOME {username}!", Fore.CYAN)
            self.print_color(f"POINTS: {self.user_points} | REPUTATION: {self.user_reputation} | RATING: {self.user_rating}", Fore.YELLOW)
            if self.is_admin:
                self.print_color("ADMIN PRIVILEGES GRANTED", Fore.GREEN)
            return True
        else:
            error_msg = response.get('message') if response else 'Server did not respond'
            self.print_color(f"LOGIN FAILED: {error_msg}", Fore.RED)
            return False

    def register(self):
        self.print_section_header("REGISTRATION", "Create new account")
        
        while True:
            username = input(f"{Fore.RED}[{Fore.WHITE}CHOOSE USERNAME{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_username(username)
            if is_valid:
                break
            else:
                self.print_color(message, Fore.RED)
        
        while True:
            password = input(f"{Fore.RED}[{Fore.WHITE}CHOOSE PASSWORD{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_password(password)
            if is_valid:
                break
            else:
                self.print_color(message, Fore.RED)
        
        response = self.send_request({
            "action": "register",
            "username": username,
            "password": password
        })
        
        if response and response.get("status") == "success":
            self.print_color("REGISTRATION SUCCESSFUL! You can now login.", Fore.GREEN)
            return True
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"REGISTRATION FAILED: {error_msg}", Fore.RED)
            return False

    def get_balance(self):
        if not self.username:
            self.print_color("PLEASE LOGIN FIRST", Fore.RED)
            return
            
        response = self.send_request({
            "action": "get_balance",
            "username": self.username
        })
        
        if response and response.get("status") == "success":
            points = response.get('points')
            reputation = response.get('reputation', 100)
            rating = response.get('rating', 5.0)
            completed_missions = response.get('completed_missions', 0)
            
            self.user_points = points
            self.user_reputation = reputation
            
            self.print_section_header("SYSTEM STATUS", f"User: {self.username}")
            print(f"{Fore.CYAN}CREDIT BALANCE: {Fore.GREEN}{points} POINTS{Style.RESET_ALL}")
            print(f"{Fore.CYAN}REPUTATION: {Fore.GREEN}{reputation}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}RATING: {Fore.YELLOW}{rating} STARS{Style.RESET_ALL}")
            print(f"{Fore.CYAN}COMPLETED MISSIONS: {Fore.GREEN}{completed_missions}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}ONLINE USERS: {Fore.GREEN}{len(self.online_users)}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}ACTIVE MISSIONS: {Fore.GREEN}{self.get_mission_count()}{Style.RESET_ALL}")
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR: {error_msg}", Fore.RED)

    def get_mission_count(self):
        response = self.send_request({"action": "get_missions"})
        if response and response.get("status") == "success":
            return len(response.get("missions", []))
        return 0

    def browse_missions(self):
        response = self.send_request({"action": "get_missions"})
        
        if response and response.get("status") == "success":
            missions = response.get("missions", [])
            if not missions:
                self.print_section_header("MISSION CONTROL", "No active missions available")
                return
                
            self.print_section_header("AVAILABLE MISSIONS", f"Total: {len(missions)} missions")
            
            for mission in missions:
                if mission['status'] == 'open':
                    status_color = Fore.GREEN
                    status_text = "OPEN"
                elif mission['status'] == 'pending_review':
                    status_color = Fore.YELLOW
                    status_text = "PENDING APPROVAL"
                else:
                    status_color = Fore.WHITE
                    status_text = mission.get('status', 'UNKNOWN').upper()
                    
                print(f"{Fore.CYAN}MISSION ID: {mission['id']}")
                print(f"{Fore.GREEN}  TITLE: {mission['title']}")
                print(f"{Fore.BLUE}  DESCRIPTION: {mission['description']}")
                print(f"{Fore.YELLOW}  REWARD: {mission['reward']} points")
                print(f"{Fore.WHITE}  POSTED BY: {mission['creator']} (Rep: {mission.get('creator_reputation', 100)})")
                print(f"{status_color}  STATUS: {status_text}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}{'-' * 50}{Style.RESET_ALL}")
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR: {error_msg}", Fore.RED)

    def create_mission(self):
        if not self.username:
            self.print_color("PLEASE LOGIN FIRST", Fore.RED)
            return
            
        self.print_section_header("CREATE MISSION", "Post a new mission (requires publisher confirmation)")
        
        while True:
            title = input(f"{Fore.RED}[{Fore.WHITE}MISSION TITLE{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_mission_title(title)
            if is_valid:
                break
            else:
                self.print_color(message, Fore.RED)
        
        while True:
            description = input(f"{Fore.RED}[{Fore.WHITE}MISSION DESCRIPTION{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_mission_description(description)
            if is_valid:
                break
            else:
                self.print_color(message, Fore.RED)
        
        while True:
            reward_input = input(f"{Fore.RED}[{Fore.WHITE}POINT REWARD{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_points(reward_input)
            if is_valid:
                reward = int(reward_input)
                break
            else:
                self.print_color(message, Fore.RED)
            
        response = self.send_request({
            "action": "create_mission",
            "username": self.username,
            "title": title,
            "description": description,
            "reward": reward
        })
        
        if response and response.get("status") == "success":
            self.print_color("MISSION CREATED SUCCESSFULLY!", Fore.GREEN)
            self.print_color("Mission completion requires your confirmation.", Fore.YELLOW)
            mission = response.get("mission", {})
            print(f"{Fore.CYAN}Mission ID: {mission.get('id')}")
            print(f"{Fore.GREEN}Title: {mission.get('title')}")
            print(f"{Fore.YELLOW}Reward: {mission.get('reward')} points{Style.RESET_ALL}")
            self.user_points -= reward
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR CREATING MISSION: {error_msg}", Fore.RED)

    def accept_mission(self):
        if not self.username:
            self.print_color("PLEASE LOGIN FIRST", Fore.RED)
            return
            
        self.browse_missions()
        
        try:
            mission_id_input = input(f"{Fore.RED}[{Fore.WHITE}MISSION ID TO ACCEPT{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            mission_id = int(mission_id_input)
            
            if mission_id <= 0:
                self.print_color("Please enter a valid mission ID", Fore.RED)
                return
                
        except ValueError:
            self.print_color("PLEASE ENTER A VALID MISSION ID", Fore.RED)
            return
            
        confirm = input(f"{Fore.YELLOW}Confirm acceptance of mission {mission_id}? (y/n): {Style.RESET_ALL}").lower()
        if confirm != 'y':
            self.print_color("Mission acceptance cancelled", Fore.YELLOW)
            return
            
        response = self.send_request({
            "action": "complete_mission",
            "mission_id": mission_id,
            "completer": self.username
        })
        
        if response and response.get("status") == "success":
            if response.get("requires_confirmation"):
                self.print_color("MISSION COMPLETION SUBMITTED!", Fore.GREEN)
                self.print_color("Waiting for publisher confirmation...", Fore.YELLOW)
                self.print_color("You will be notified when the publisher responds.", Fore.CYAN)
            else:
                reward = response.get('reward')
                self.print_color(f"MISSION COMPLETED SUCCESSFULLY!", Fore.GREEN)
                self.print_color(f"You earned {reward} points!", Fore.YELLOW)
                self.user_points += reward
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR COMPLETING MISSION: {error_msg}", Fore.RED)

    def view_my_missions(self):
        if not self.username:
            self.print_color("PLEASE LOGIN FIRST", Fore.RED)
            return
            
        response = self.send_request({"action": "get_missions"})
        
        if response and response.get("status") == "success":
            all_missions = response.get("missions", [])
            my_missions = [m for m in all_missions if m.get('creator') == self.username]
            
            if not my_missions:
                self.print_section_header("MY MISSIONS", "You haven't created any missions yet")
                return
                
            self.print_section_header("MY MISSIONS", f"Total: {len(my_missions)} missions")
            
            for mission in my_missions:
                if mission['status'] == 'open':
                    status_color = Fore.GREEN
                elif mission['status'] == 'pending_review':
                    status_color = Fore.YELLOW
                else:
                    status_color = Fore.WHITE
                    
                print(f"{Fore.CYAN}MISSION ID: {mission['id']}")
                print(f"{Fore.GREEN}  TITLE: {mission['title']}")
                print(f"{Fore.BLUE}  DESCRIPTION: {mission['description']}")
                print(f"{Fore.YELLOW}  REWARD: {mission['reward']} points")
                print(f"{status_color}  STATUS: {mission.get('status', 'open').upper()}{Style.RESET_ALL}")
                if mission.get('status') == 'pending_review':
                    print(f"{Fore.YELLOW}  PENDING COMPLETER: {mission.get('pending_completer')}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}{'-' * 50}{Style.RESET_ALL}")
                
            total_reward = sum(m['reward'] for m in my_missions if m.get('status') == 'open')
            pending_count = len([m for m in my_missions if m.get('status') == 'pending_review'])
            print(f"{Fore.YELLOW}TOTAL POINTS AT STAKE: {total_reward} points{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}PENDING APPROVALS: {pending_count} missions{Style.RESET_ALL}")
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR: {error_msg}", Fore.RED)

    def manage_pending_approvals(self):
        if not self.username:
            self.print_color("PLEASE LOGIN FIRST", Fore.RED)
            return
            
        response = self.send_request({
            "action": "get_pending_missions",
            "username": self.username
        })
        
        if response and response.get("status") == "success":
            pending_missions = response.get("pending_missions", [])
            count = response.get("count", 0)
            
            if count == 0:
                self.print_section_header("PENDING APPROVALS", "No missions pending your confirmation")
                return
                
            self.print_section_header("PENDING APPROVALS", f"Total: {count} missions awaiting confirmation")
            
            for mission in pending_missions:
                print(f"{Fore.CYAN}MISSION ID: {mission['id']}")
                print(f"{Fore.GREEN}TITLE: {mission['title']}")
                print(f"{Fore.BLUE}DESCRIPTION: {mission['description']}")
                print(f"{Fore.YELLOW}REWARD: {mission['reward']} points")
                print(f"{Fore.WHITE}COMPLETER: {mission.get('pending_completer')}")
                print(f"{Fore.CYAN}{'-' * 50}{Style.RESET_ALL}")
                
                try:
                    action = input(f"{Fore.YELLOW}Confirm completion? (y/n/skip): {Style.RESET_ALL}").lower()
                    
                    if action == 'y':
                        confirm_response = self.send_request({
                            "action": "confirm_mission_completion",
                            "username": self.username,
                            "mission_id": mission["id"],
                            "confirmed": True
                        })
                        
                        if confirm_response and confirm_response.get("status") == "success":
                            self.print_color("Mission completion CONFIRMED!", Fore.GREEN)
                            self.print_color(f"{mission['reward']} points awarded to {mission.get('pending_completer')}", Fore.YELLOW)
                        else:
                            error_msg = confirm_response.get('message') if confirm_response else 'Unknown error'
                            self.print_color(f"Error confirming mission: {error_msg}", Fore.RED)
                            
                    elif action == 'n':
                        confirm_response = self.send_request({
                            "action": "confirm_mission_completion",
                            "username": self.username,
                            "mission_id": mission["id"],
                            "confirmed": False
                        })
                        
                        if confirm_response and confirm_response.get("status") == "success":
                            self.print_color("Mission completion REJECTED!", Fore.RED)
                            self.print_color("Points returned to your account.", Fore.YELLOW)
                            self.user_points += mission['reward']
                        else:
                            error_msg = confirm_response.get('message') if confirm_response else 'Unknown error'
                            self.print_color(f"Error rejecting mission: {error_msg}", Fore.RED)
                    elif action == 'skip':
                        self.print_color("Skipped this mission", Fore.YELLOW)
                        continue
                    else:
                        self.print_color("Invalid option, skipping...", Fore.RED)
                        continue
                except KeyboardInterrupt:
                    self.print_color("\nApproval process interrupted", Fore.YELLOW)
                    break
                    
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR: {error_msg}", Fore.RED)

    def join_chat_room(self):
        if not self.username:
            self.print_color("PLEASE LOGIN FIRST", Fore.RED)
            return False
        
        room_name = "general"
        
        response = self.send_request({
            "action": "join_chat_room",
            "username": self.username,
            "room_name": room_name
        })
        
        if response and response.get("status") == "success":
            self.current_room = room_name
            self.room_users[room_name] = set(response.get("room_users", []))
            self.print_color(f"JOINED GENERAL CHAT ROOM", Fore.GREEN)
            
            messages = response.get("room_messages", [])
            for message in messages:
                self.display_chat_message(message)
            
            return True
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR: {error_msg}", Fore.RED)
            return False

    def leave_chat_room(self):
        if not self.current_room:
            self.print_color("NOT IN ANY CHAT ROOM", Fore.RED)
            return
        
        response = self.send_request({
            "action": "leave_chat_room",
            "username": self.username,
            "room_name": self.current_room
        })
        
        if response and response.get("status") == "success":
            self.print_color(f"LEFT GENERAL CHAT ROOM", Fore.GREEN)
            self.current_room = None
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR: {error_msg}", Fore.RED)

    def send_chat_message(self):
        if not self.current_room:
            self.print_color("PLEASE JOIN THE CHAT ROOM FIRST", Fore.RED)
            return
        
        while True:
            text = input(f"{Fore.RED}[{Fore.WHITE}MESSAGE{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_message(text)
            if is_valid:
                break
            else:
                self.print_color(message, Fore.RED)
        
        response = self.send_request({
            "action": "send_chat_message",
            "username": self.username,
            "room_name": self.current_room,
            "text": text
        }, wait_for_response=False)

    def get_online_users(self):
        response = self.send_request({"action": "get_online_users"})
        
        if response and response.get("status") == "success":
            users = response.get("users", [])
            self.print_section_header("USER NETWORK", f"Online users: {len(users)}")
            for user in users:
                status = " (you)" if user == self.username else ""
                print(f"{Fore.GREEN}  {user}{status}{Style.RESET_ALL}")
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR: {error_msg}", Fore.RED)

    def send_private_message(self):
        if not self.username:
            self.print_color("PLEASE LOGIN FIRST", Fore.RED)
            return
        
        while True:
            target_user = input(f"{Fore.RED}[{Fore.WHITE}SEND TO USER{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_username(target_user)
            if is_valid:
                break
            else:
                self.print_color(message, Fore.RED)
        
        while True:
            text = input(f"{Fore.RED}[{Fore.WHITE}MESSAGE{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ")
            is_valid, message = self.validator.validate_message(text)
            if is_valid:
                break
            else:
                self.print_color(message, Fore.RED)
        
        response = self.send_request({
            "action": "send_private_message",
            "from": self.username,
            "to": target_user,
            "text": text
        })
        
        if response and response.get("status") == "success":
            self.print_color("PRIVATE MESSAGE SENT", Fore.GREEN)
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR: {error_msg}", Fore.RED)

    def view_server_logs(self):
        if not self.username:
            self.print_color("PLEASE LOGIN FIRST", Fore.RED)
            return
        
        if not self.is_admin:
            self.print_color("ADMIN ACCESS REQUIRED", Fore.RED)
            return
        
        response = self.send_request({
            "action": "get_server_logs",
            "username": self.username
        })
        
        if response and response.get("status") == "success":
            logs = response.get("logs", [])
            total_logs = response.get("total_logs", 0)
            
            self.print_section_header("ADMIN CONSOLE", f"Showing {len(logs)} of {total_logs} logs")
            
            for log in logs:
                time_str = log.get("timestamp", "Unknown")[11:19]
                log_type = log.get("type", "UNKNOWN")
                log_msg = log.get("message", "")
                username = log.get("username", "SYSTEM")
                
                print(f"{Fore.BLUE}[{time_str}] {log_type} ({username}): {log_msg}{Style.RESET_ALL}")
        else:
            error_msg = response.get('message') if response else 'Unknown error'
            self.print_color(f"ERROR: {error_msg}", Fore.RED)

    def chat_interface(self):
        if not self.current_room:
            if not self.join_chat_room():
                return
        
        self.print_chat_header()
        self.print_color(f"{Fore.YELLOW}Type your messages below (type '/leave' to exit, '/users' to see online users, '/clear' to clear screen){Style.RESET_ALL}")
        
        self.typing_users.clear()
        
        while self.current_room and self.connected:
            try:
                if self.typing_users:
                    typing_text = f"{Fore.YELLOW}TYPING: {', '.join(self.typing_users)}...{Style.RESET_ALL}"
                    print(f"\r{typing_text.ljust(80)}", end="\n")
                
                prompt = f"{Fore.CYAN}[CHAT]{Fore.RED}>{Fore.WHITE} "
                message = input(prompt)
                
                print("\033[1A\033[2K", end="")
                
                if message == '/leave':
                    self.leave_chat_room()
                    break
                elif message == '/users':
                    if self.current_room in self.room_users:
                        users = list(self.room_users[self.current_room])
                        self.print_section_header(f"ONLINE USERS ({len(users)})", "General Chat")
                        for user in users:
                            status = " (you)" if user == self.username else ""
                            print(f"{Fore.GREEN}  {user}{status}{Style.RESET_ALL}")
                    continue
                elif message == '/clear':
                    print("\033[2J\033[H")
                    self.print_chat_header()
                    continue
                elif message == '/help':
                    self.print_section_header("CHAT COMMANDS", "Available commands")
                    print(f"{Fore.GREEN}/leave{Fore.WHITE} - Exit chat room")
                    print(f"{Fore.GREEN}/users{Fore.WHITE} - Show users in room")
                    print(f"{Fore.GREEN}/clear{Fore.WHITE} - Clear screen")
                    print(f"{Fore.GREEN}/help{Fore.WHITE} - Show this help")
                    continue
                elif message.startswith('/'):
                    self.print_color("UNKNOWN COMMAND - TYPE /help", Fore.RED)
                    continue
                
                is_valid, validation_msg = self.validator.validate_message(message)
                if not is_valid:
                    self.print_color(validation_msg, Fore.RED)
                    continue
                
                self.send_request({
                    "action": "typing",
                    "username": self.username,
                    "room_name": self.current_room,
                    "typing": True
                }, wait_for_response=False)
                
                time.sleep(0.1)
                
                self.send_request({
                    "action": "send_chat_message",
                    "username": self.username,
                    "room_name": self.current_room,
                    "text": message
                }, wait_for_response=False)
                
                time.sleep(0.1)
                
                self.send_request({
                    "action": "typing",
                    "username": self.username,
                    "room_name": self.current_room,
                    "typing": False
                }, wait_for_response=False)
                
            except KeyboardInterrupt:
                self.leave_chat_room()
                break
            except Exception as e:
                self.print_color(f"ERROR: {str(e)}", Fore.RED)
                break

    def main_menu(self):
        while self.connected:
            self.print_main_menu()
            
            prompt = f"{Fore.CYAN}[MAIN]{Fore.RED}>{Fore.WHITE} "
            try:
                choice = input(prompt)
            except KeyboardInterrupt:
                self.print_color("\nDisconnecting...", Fore.YELLOW)
                self.connected = False
                break
            
            if choice == '1':
                self.get_balance()
            elif choice == '2':
                self.browse_missions()
            elif choice == '3':
                self.create_mission()
            elif choice == '4':
                self.accept_mission()
            elif choice == '5':
                self.view_my_missions()
            elif choice == '6':
                self.manage_pending_approvals()
            elif choice == '7':
                self.chat_interface()
            elif choice == '8':
                self.get_online_users()
            elif choice == '9':
                self.send_private_message()
            elif choice.lower() == 't':
                self.request_transaction_history()
            elif choice == '10' and self.is_admin:
                self.view_server_logs()
            elif (choice == '10' and not self.is_admin) or (choice == '11' and self.is_admin):
                self.connected = False
                self.print_color("DISCONNECTED FROM SERVER", Fore.BLUE)
                break
            else:
                self.print_color("INVALID OPTION", Fore.RED)

    def request_transaction_history(self):
        """Request transaction history from the server. The server will deliver the history as a private message
           (so the client does not need special parsing/display code)."""
        if not self.username:
            self.print_color("PLEASE LOGIN FIRST", Fore.RED)
            return

        try:
            peer = input(f"{Fore.RED}[{Fore.WHITE}FILTER BY USER (leave empty for all){Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ").strip()
            if peer == '':
                peer = None
            else:
                is_valid, msg = self.validator.validate_username(peer)
                if not is_valid:
                    self.print_color(msg, Fore.RED)
                    return

            # Choose mode: history (human readable PMs), summary (short PM), export (CSV PM)
            self.print_color("Choose mode: [1] History (PM), [2] Summary (PM), [3] Export CSV (PM)", Fore.YELLOW)
            mode_choice = input(f"{Fore.RED}[{Fore.WHITE}MODE{Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ").strip()
            if mode_choice == '2':
                mode = 'summary'
            elif mode_choice == '3':
                mode = 'export'
            else:
                mode = 'history'

            limit_input = input(f"{Fore.RED}[{Fore.WHITE}MAX RECORDS (default 100){Fore.RED}]{Style.RESET_ALL}\n{Fore.RED}>{Fore.WHITE} ").strip()
            try:
                limit = int(limit_input) if limit_input else 100
            except ValueError:
                self.print_color("Invalid number for limit", Fore.RED)
                return

            # Ask server to deliver as a private message so client does not need transaction parsing code
            response = self.send_request({
                "action": "get_transactions",
                "username": self.username,
                "peer": peer,
                "limit": limit,
                "mode": mode,
                "deliver_as_private_message": True
            })

            if response and response.get("status") == "success":
                self.print_color("Transaction history request sent. Check your private messages.", Fore.GREEN)
            else:
                error_msg = response.get('message') if response else 'Unknown error'
                self.print_color(f"ERROR: {error_msg}", Fore.RED)
        except KeyboardInterrupt:
            self.print_color("\nCancelled", Fore.YELLOW)

    def start(self):
        print_flashing_star_loading()
        time.sleep(1)
        print_ghazwa_banner()
        time.sleep(2)
        
        self.get_server_info()
        
        if not self.connect_to_server():
            self.print_color("FAILED TO CONNECT TO SERVER. Please make sure the server is running.", Fore.RED)
            return
        
        while True:
            self.print_section_header("GHAZWA TERMINAL", "Secure access system")
            
            print(f"{Fore.RED}[1]{Fore.WHITE} Login")
            print(f"{Fore.RED}[2]{Fore.WHITE} Register")
            print(f"{Fore.RED}[3]{Fore.WHITE} Exit")
            
            prompt = f"{Fore.CYAN}[AUTH]{Fore.RED}>{Fore.WHITE} "
            try:
                choice = input(prompt)
            except KeyboardInterrupt:
                self.print_color("\nGoodbye!", Fore.BLUE)
                break
            
            if choice == '1':
                if self.login():
                    self.main_menu()
                    self.username = None
                    self.is_admin = False
                    self.current_room = None
                    self.user_points = 0
                    self.user_reputation = 100
            elif choice == '2':
                self.register()
            elif choice == '3':
                self.connected = False
                self.print_color("GOODBYE!", Fore.BLUE)
                break
            else:
                self.print_color("INVALID OPTION", Fore.RED)

if __name__ == "__main__":
    client = GhazwaClient()
    try:
        client.start()
    except KeyboardInterrupt:
        print(f"\n{Fore.BLUE}Client terminated by user.{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}Unexpected error: {str(e)}{Style.RESET_ALL}")