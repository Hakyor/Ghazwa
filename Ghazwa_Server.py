import socket
import threading
import json
import time
import random
from datetime import datetime, timedelta
from collections import defaultdict
import select
import sys
import sqlite3
import hashlib
import re
import csv
import io

class GhazwaDatabase:
    def __init__(self, db_path="ghazwa.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL,
                points INTEGER DEFAULT 100,
                reputation INTEGER DEFAULT 100,
                completed_missions INTEGER DEFAULT 0,
                created_missions INTEGER DEFAULT 0,
                rating REAL DEFAULT 5.0,
                total_ratings INTEGER DEFAULT 0,
                is_admin INTEGER DEFAULT 0,
                created_at TEXT,
                last_login TEXT
            )
        ''')
        
        # Missions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS missions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                reward INTEGER NOT NULL,
                creator TEXT NOT NULL,
                status TEXT DEFAULT 'open',
                accepted_by TEXT,
                requires_confirmation INTEGER DEFAULT 1,
                verification_method TEXT DEFAULT 'publisher_confirmation',
                pending_completer TEXT,
                pending_since TEXT,
                completed_at TEXT,
                created_at TEXT,
                FOREIGN KEY (creator) REFERENCES users (username),
                FOREIGN KEY (accepted_by) REFERENCES users (username)
            )
        ''')
        
        # Transactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                from_user TEXT NOT NULL,
                to_user TEXT NOT NULL,
                amount INTEGER NOT NULL,
                mission_title TEXT,
                mission_id INTEGER,
                timestamp TEXT,
                FOREIGN KEY (from_user) REFERENCES users (username),
                FOREIGN KEY (to_user) REFERENCES users (username)
            )
        ''')
        
        # Chat messages table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_name TEXT NOT NULL,
                from_user TEXT NOT NULL,
                text TEXT NOT NULL,
                message_type TEXT DEFAULT 'user',
                timestamp TEXT,
                FOREIGN KEY (from_user) REFERENCES users (username)
            )
        ''')
        
        # Private messages table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS private_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                from_user TEXT NOT NULL,
                to_user TEXT NOT NULL,
                text TEXT NOT NULL,
                timestamp TEXT,
                FOREIGN KEY (from_user) REFERENCES users (username),
                FOREIGN KEY (to_user) REFERENCES users (username)
            )
        ''')
        
        # Server logs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS server_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                log_type TEXT,
                username TEXT,
                message TEXT,
                online_users INTEGER,
                total_connections INTEGER
            )
        ''')
        
        # Indexes for transactions lookup performance
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_transactions_from ON transactions(from_user)
        ''')
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_transactions_to ON transactions(to_user)
        ''')
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_transactions_time ON transactions(timestamp)
        ''')
        conn.commit()
        conn.close()
        
        # Insert default admin user if not exists
        self.create_default_users()
    
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def create_default_users(self):
        """Create default admin user"""
        default_users = [
            ("admin", self.hash_password("admin"), 1000, 100, 5, 0, 5.0, 0, 1, datetime.now().isoformat()),
            ("user1", self.hash_password("pass1"), 500, 85, 3, 0, 4.5, 0, 0, datetime.now().isoformat()),
            ("user2", self.hash_password("pass2"), 750, 92, 7, 0, 4.8, 0, 0, datetime.now().isoformat())
        ]
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for user in default_users:
            cursor.execute('''
                INSERT OR IGNORE INTO users 
                (username, password, points, reputation, completed_missions, created_missions, rating, total_ratings, is_admin, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', user)
        
        conn.commit()
        conn.close()
    
    # User methods
    def get_user(self, username):
        """Get user by username using parameterized query"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
            user = cursor.fetchone()
            if user:
                return dict(user)
            return None
        except sqlite3.Error as e:
            print(f"Database error in get_user: {e}")
            return None
        finally:
            conn.close()
    
    def create_user(self, username, password):
        """Create new user with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            hashed_password = self.hash_password(password)
            cursor.execute('''
                INSERT INTO users 
                (username, password, created_at)
                VALUES (?, ?, ?)
            ''', (username, hashed_password, datetime.now().isoformat()))
            
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        except sqlite3.Error as e:
            print(f"Database error in create_user: {e}")
            return False
        finally:
            conn.close()
    
    def update_user_points(self, username, points_change):
        """Update user points with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE users 
                SET points = points + ? 
                WHERE username = ?
            ''', (points_change, username))
            
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Database error in update_user_points: {e}")
            return False
        finally:
            conn.close()
    
    def update_user_stats(self, username, completed_missions=0, created_missions=0):
        """Update user mission statistics with parameterized queries"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            if completed_missions > 0:
                cursor.execute('''
                    UPDATE users 
                    SET completed_missions = completed_missions + ? 
                    WHERE username = ?
                ''', (completed_missions, username))
            
            if created_missions > 0:
                cursor.execute('''
                    UPDATE users 
                    SET created_missions = created_missions + ? 
                    WHERE username = ?
                ''', (created_missions, username))
            
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Database error in update_user_stats: {e}")
            return False
        finally:
            conn.close()
    
    def update_user_rating(self, username, new_rating):
        """Update user rating and reputation with parameterized queries"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Get current rating data
            cursor.execute('SELECT rating, total_ratings, reputation FROM users WHERE username = ?', (username,))
            user_data = cursor.fetchone()
            
            if user_data:
                current_rating, total_ratings, reputation = user_data
                
                # Calculate new average rating
                new_total_ratings = total_ratings + 1
                new_avg_rating = (current_rating * total_ratings + new_rating) / new_total_ratings
                
                # Update reputation based on rating
                new_reputation = reputation
                if new_rating >= 4:
                    new_reputation = min(200, reputation + 10)
                elif new_rating <= 2:
                    new_reputation = max(0, reputation - 15)
                
                cursor.execute('''
                    UPDATE users 
                    SET rating = ?, total_ratings = ?, reputation = ?
                    WHERE username = ?
                ''', (new_avg_rating, new_total_ratings, new_reputation, username))
            
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Database error in update_user_rating: {e}")
            return False
        finally:
            conn.close()
    
    # Mission methods
    def create_mission(self, title, description, reward, creator):
        """Create new mission with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO missions 
                (title, description, reward, creator, status, created_at)
                VALUES (?, ?, ?, ?, 'open', ?)
            ''', (title, description, reward, creator, datetime.now().isoformat()))
            
            mission_id = cursor.lastrowid
            
            # Update creator's created missions count
            cursor.execute('''
                UPDATE users 
                SET created_missions = created_missions + 1 
                WHERE username = ?
            ''', (creator,))
            
            conn.commit()
            return mission_id
        except sqlite3.Error as e:
            print(f"Database error in create_mission: {e}")
            return None
        finally:
            conn.close()
    
    def get_missions(self, status=None):
        """Get all missions or missions by status with parameterized queries"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            if status:
                cursor.execute('''
                    SELECT m.*, u.points as creator_points, u.reputation as creator_reputation, u.rating as creator_rating
                    FROM missions m
                    JOIN users u ON m.creator = u.username
                    WHERE m.status = ?
                    ORDER BY m.created_at DESC
                ''', (status,))
            else:
                cursor.execute('''
                    SELECT m.*, u.points as creator_points, u.reputation as creator_reputation, u.rating as creator_rating
                    FROM missions m
                    JOIN users u ON m.creator = u.username
                    ORDER BY m.created_at DESC
                ''')
            
            missions = [dict(row) for row in cursor.fetchall()]
            return missions
        except sqlite3.Error as e:
            print(f"Database error in get_missions: {e}")
            return []
        finally:
            conn.close()
    
    def get_mission(self, mission_id):
        """Get mission by ID with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT m.*, u.points as creator_points, u.reputation as creator_reputation, u.rating as creator_rating
                FROM missions m
                JOIN users u ON m.creator = u.username
                WHERE m.id = ?
            ''', (mission_id,))
            
            mission = cursor.fetchone()
            if mission:
                return dict(mission)
            return None
        except sqlite3.Error as e:
            print(f"Database error in get_mission: {e}")
            return None
        finally:
            conn.close()
    
    def update_mission_status(self, mission_id, status, accepted_by=None, pending_completer=None):
        """Update mission status with parameterized queries"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            if status == 'pending_review':
                cursor.execute('''
                    UPDATE missions 
                    SET status = ?, pending_completer = ?, pending_since = ?
                    WHERE id = ?
                ''', (status, pending_completer, datetime.now().isoformat(), mission_id))
            elif status == 'completed':
                cursor.execute('''
                    UPDATE missions 
                    SET status = ?, accepted_by = ?, completed_at = ?, pending_completer = NULL, pending_since = NULL
                    WHERE id = ?
                ''', (status, accepted_by, datetime.now().isoformat(), mission_id))
            else:
                cursor.execute('''
                    UPDATE missions 
                    SET status = ?, accepted_by = ?, pending_completer = NULL, pending_since = NULL
                    WHERE id = ?
                ''', (status, accepted_by, mission_id))
            
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Database error in update_mission_status: {e}")
            return False
        finally:
            conn.close()
    
    def get_pending_missions(self, username):
        """Get missions pending confirmation for a user with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT * FROM missions 
                WHERE creator = ? AND status = 'pending_review'
                ORDER BY pending_since DESC
            ''', (username,))
            
            missions = [dict(row) for row in cursor.fetchall()]
            return missions
        except sqlite3.Error as e:
            print(f"Database error in get_pending_missions: {e}")
            return []
        finally:
            conn.close()
    
    # Transaction methods
    def create_transaction(self, from_user, to_user, amount, mission_title, mission_id):
        """Create transaction record with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO transactions 
                (from_user, to_user, amount, mission_title, mission_id, timestamp)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (from_user, to_user, amount, mission_title, mission_id, datetime.now().isoformat()))
            
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Database error in create_transaction: {e}")
            return False
        finally:
            conn.close()
    
    def get_transactions_for_user(self, username, peer=None, limit=100):
        """Retrieve transactions involving `username` with filters:
           peer: other username to filter to
           limit: max records
           offset: offset for pagination
           since, until: ISO datetime strings to filter timestamps
           mission_id: filter by mission_id
           min_amount: filter by minimum amount
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        try:
            # Build dynamic query safely with params
            where_clauses = []
            params = []

            # username is involved either as from_user or to_user
            where_clauses.append('(from_user = ? OR to_user = ?)')
            params.extend([username, username])

            if peer:
                where_clauses.append('((from_user = ? AND to_user = ?) OR (from_user = ? AND to_user = ?))')
                params.extend([username, peer, peer, username])

            # optional filters will be appended by caller (pass via args)
            # For convenience default limit handling here
            limit = int(limit) if limit else 100
            offset = 0

            query = 'SELECT * FROM transactions'
            if where_clauses:
                query += ' WHERE ' + ' AND '.join(where_clauses)

            query += ' ORDER BY timestamp DESC LIMIT ? OFFSET ?'
            params.extend([limit, offset])

            cursor.execute(query, tuple(params))
            rows = [dict(row) for row in cursor.fetchall()]
            return rows
        except sqlite3.Error as e:
            print(f"Database error in get_transactions_for_user: {e}")
            return []
        finally:
            conn.close()
    
    # Chat methods
    def save_chat_message(self, room_name, from_user, text, message_type='user'):
        """Save chat message to database with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO chat_messages 
                (room_name, from_user, text, message_type, timestamp)
                VALUES (?, ?, ?, ?, ?)
            ''', (room_name, from_user, text, message_type, datetime.now().isoformat()))
            
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Database error in save_chat_message: {e}")
            return False
        finally:
            conn.close()
    
    def get_chat_messages(self, room_name, limit=100):
        """Get chat messages for a room with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT * FROM chat_messages 
                WHERE room_name = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (room_name, limit))
            
            messages = [dict(row) for row in cursor.fetchall()]
            return messages[::-1]  # Return in chronological order
        except sqlite3.Error as e:
            print(f"Database error in get_chat_messages: {e}")
            return []
        finally:
            conn.close()
    
    def save_private_message(self, from_user, to_user, text):
        """Save private message with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO private_messages 
                (from_user, to_user, text, timestamp)
                VALUES (?, ?, ?, ?)
            ''', (from_user, to_user, text, datetime.now().isoformat()))
            
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Database error in save_private_message: {e}")
            return False
        finally:
            conn.close()
    
    def get_private_messages(self, user1, user2, limit=50):
        """Get private messages between two users with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT * FROM private_messages 
                WHERE (from_user = ? AND to_user = ?) OR (from_user = ? AND to_user = ?)
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (user1, user2, user2, user1, limit))
            
            messages = [dict(row) for row in cursor.fetchall()]
            return messages[::-1]  # Return in chronological order
        except sqlite3.Error as e:
            print(f"Database error in get_private_messages: {e}")
            return []
        finally:
            conn.close()
    
    # Logging methods
    def log_event(self, log_type, message, username=None, online_users=0, total_connections=0):
        """Log server event with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO server_logs 
                (timestamp, log_type, username, message, online_users, total_connections)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (datetime.now().isoformat(), log_type, username, message, online_users, total_connections))
            
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Database error in log_event: {e}")
            return False
        finally:
            conn.close()
    
    def get_server_logs(self, limit=100):
        """Get server logs with parameterized query"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT * FROM server_logs 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (limit,))
            
            logs = [dict(row) for row in cursor.fetchall()]
            return logs[::-1]  # Return in chronological order
        except sqlite3.Error as e:
            print(f"Database error in get_server_logs: {e}")
            return []
        finally:
            conn.close()

# Database instance
db = GhazwaDatabase()

class InputValidator:
    """Input validation utilities"""
    
    @staticmethod
    def validate_username(username):
        """Validate username format"""
        if not username or len(username) < 3 or len(username) > 20:
            return False, "Username must be 3-20 characters long"
        
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            return False, "Username can only contain letters, numbers, and underscores"
        
        return True, "Valid username"
    
    @staticmethod
    def validate_password(password):
        """Validate password strength"""
        if not password or len(password) < 4:
            return False, "Password must be at least 4 characters long"
        
        return True, "Valid password"
    
    @staticmethod
    def validate_mission_title(title):
        """Validate mission title"""
        if not title or len(title.strip()) < 5 or len(title) > 100:
            return False, "Mission title must be 5-100 characters long"
        
        return True, "Valid mission title"
    
    @staticmethod
    def validate_mission_description(description):
        """Validate mission description"""
        if not description or len(description.strip()) < 10 or len(description) > 1000:
            return False, "Mission description must be 10-1000 characters long"
        
        return True, "Valid mission description"
    
    @staticmethod
    def validate_points(points):
        """Validate points amount"""
        try:
            points_int = int(points)
            if points_int <= 0 or points_int > 10000:
                return False, "Points must be between 1 and 10000"
            return True, "Valid points amount"
        except (ValueError, TypeError):
            return False, "Points must be a valid number"

class GhazwaServer:
    def __init__(self, host='0.0.0.0', port=31331):
        self.host = host
        self.port = port
        self.server_socket = None
        self.running = False
        self.online_users = {}  # username -> client_socket
        self.typing_users = {}
        self.clients = []  # All connected client sockets
        self.chat_rooms = {
            "general": {"name": "General Chat", "users": set(), "messages": []}
        }
        self.private_chats = defaultdict(list)  # (user1, user2) -> messages
        self.admin_connections = []  # Admin client connections for live logs
        self.validator = InputValidator()
        
        # Rate limiting
        self.rate_limits = defaultdict(list)
        
        db.log_event("SERVER_START", "Server initialized with database")
    
    def check_rate_limit(self, client_id, max_requests=10, window_seconds=60):
        """Check if client has exceeded rate limit"""
        now = time.time()
        client_requests = self.rate_limits[client_id]
        
        # Remove old requests outside the window
        client_requests = [req_time for req_time in client_requests if now - req_time < window_seconds]
        self.rate_limits[client_id] = client_requests
        
        if len(client_requests) >= max_requests:
            return False
        
        client_requests.append(now)
        return True
    
    def print_matrix_effect(self, duration=2):
        """Matrix-style loading effect"""
        chars = "01█▓▒░│┃┆┇╎╏┊┋╱╲╳"
        width = 80
        height = 20
        end_time = time.time() + duration
        
        while time.time() < end_time:
            print("\033[H", end="")
            for _ in range(height):
                line = ''.join(random.choice(chars) if random.random() > 0.7 else ' ' for _ in range(width))
                print(f"\033[92m{line}\033[0m")
            time.sleep(0.1)
        print("\033[2J\033[H")

    def print_hacker_banner(self):
        """Hacker-style server banner"""
        print("\033[2J\033[H")
        print("\033[92m▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄\033[0m")
        print("\033[92m█▓▒░\033[0m" + " " * 38 + "\033[92m░▒▓█\033[0m")
        
        banner_lines = [
            r" ██████╗ ██╗  ██╗ █████╗ ███████╗██╗    ██╗ █████╗ ",
            r"██╔════╝ ██║  ██║██╔══██╗╚══███╔╝██║    ██║██╔══██╗",
            r"██║  ███╗███████║███████║  ███╔╝ ██║ █╗ ██║███████║",
            r"██║   ██║██╔══██║██╔══██║ ███╔╝  ██║███╗██║██╔══██║",
            r"╚██████╔╝██║  ██║██║  ██║███████╗╚███╔███╔╝██║  ██║",
            r" ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═╝"
        ]
        
        colors = ["\033[92m", "\033[96m", "\033[97m"]
        for i, line in enumerate(banner_lines):
            color = colors[i % len(colors)]
            print(f"\033[92m█▓▒░  {color}{line}\033[92m  ░▒▓█\033[0m")
            time.sleep(0.1)
        
        print("\033[92m█▓▒░\033[0m" + " " * 38 + "\033[92m░▒▓█\033[0m")
        print(f"\033[92m█▓▒░  \033[96mSERVER CONTROL v4.0.0\033[92m{' ' * 10}░▒▓█\033[0m")
        print(f"\033[92m█▓▒░  \033[93mDEVELOPED BY: 313K!48YM024\033[92m{' ' * 5}░▒▓█\033[0m")
        print(f"\033[92m█▓▒░  \033[92mPORT: {self.port} | STATUS: ACTIVE\033[92m{' ' * 5}░▒▓█\033[0m")
        print(f"\033[92m█▓▒░  \033[95mMISSION VERIFICATION SYSTEM: ENABLED\033[92m░▒▓█\033[0m")
        print("\033[92m▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀\033[0m")
        print()

    def print_scanning_effect(self, text, duration=1.5):
        """Matrix-style scanning text effect"""
        result = ""
        for char in text:
            result += char
            print(f"\r\033[92m{result}\033[0m", end="", flush=True)
            time.sleep(duration / len(text))
        print()

    def print_glitch_text(self, text, iterations=3):
        """Glitch text effect"""
        original_text = text
        for _ in range(iterations):
            glitched = ''.join(random.choice("01█▓▒░║╬╔╗╝╚╣╠") if random.random() < 0.3 else char for char in text)
            print(f"\r\033[91m{glitched}\033[0m", end="", flush=True)
            time.sleep(0.1)
        print(f"\r\033[92m{original_text}\033[0m")

    def print_status_bar(self, status, percentage):
        """Animated status bar"""
        bar_length = 30
        filled = int(bar_length * percentage / 100)
        bar = "█" * filled + "░" * (bar_length - filled)
        print(f"\r\033[96m[{bar}] {status} {percentage}%\033[0m", end="", flush=True)

    def animate_startup(self):
        """Animated server startup sequence"""
        print(f"\n\033[96mINITIALIZING SERVER SYSTEMS...\033[0m")
        
        steps = [
            ("LOADING CORE MODULES", 20),
            ("INITIALIZING DATABASE", 40),
            ("STARTING NETWORK SERVICES", 60),
            ("SECURING COMMUNICATIONS", 80),
            ("ACTIVATING MISSION VERIFICATION", 100)
        ]
        
        for step, target in steps:
            for i in range(target-20, target+1):
                self.print_status_bar(step, i)
                time.sleep(0.03)
            print()

    def print_section_header(self, title, subtitle=""):
        """Print a stylish section header"""
        print(f"\n\033[96m>>> \033[92m{title} \033[96m<<<\033[0m")
        if subtitle:
            print(f"\033[93m> {subtitle}\033[0m")
        print(f"\033[96m{'=' * 60}\033[0m")

    def print_color(self, text, color_code="\033[97m"):
        """Enhanced color printing"""
        print(f"{color_code}{text}\033[0m")

    def log_event(self, event_type, message, username=None):
        """Log server events for admin viewing"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "type": event_type,
            "username": username,
            "message": message,
            "online_users": len(self.online_users),
            "total_connections": len(self.clients)
        }
        
        # Save to database
        db.log_event(event_type, message, username, len(self.online_users), len(self.clients))
        
        # Broadcast to admin connections
        self.broadcast_to_admins({
            "action": "server_log",
            "log": log_entry
        })
        
        time_str = datetime.now().strftime("%H:%M:%S")
        username_display = f"@{username}" if username else "SYSTEM"
        
        if "ERROR" in event_type:
            color = "\033[91m"
        elif "LOGIN" in event_type or "REGISTER" in event_type:
            color = "\033[92m"
        elif "MISSION" in event_type:
            color = "\033[93m"
        elif "CHAT" in event_type:
            color = "\033[96m"
        else:
            color = "\033[97m"
            
        print(f"{color}[{time_str}] {event_type} ({username_display}): {message}\033[0m")
    
    def broadcast_to_admins(self, message):
        """Send message to all admin connections"""
        for admin_socket in self.admin_connections[:]:
            try:
                admin_socket.sendall(json.dumps(message).encode('utf-8'))
            except:
                self.admin_connections.remove(admin_socket)
    
    def print_banner(self):
        """Enhanced server banner with animations"""
        self.print_matrix_effect(1.5)
        self.print_hacker_banner()
        
        for i in range(3):
            progress = "■" * (i + 1) + " " * (2 - i)
            self.print_color(f"[{progress}] STARTING SECURE SERVICES...", "\033[94m")
            time.sleep(0.3)
        
        self.print_color("[■■■] SERVER SYSTEMS READY", "\033[92m")
        print()
    
    def broadcast_to_room(self, room_name, message, exclude_user=None):
        """Broadcast message to all users in a chat room"""
        if room_name in self.chat_rooms:
            room = self.chat_rooms[room_name]
            for username in list(room["users"]):
                if username != exclude_user and username in self.online_users:
                    try:
                        client_socket = self.online_users[username]
                        client_socket.sendall(json.dumps(message).encode('utf-8'))
                    except Exception as e:
                        self.log_event("BROADCAST_ERROR", f"Failed to send to {username}: {e}")
                        if username in self.online_users:
                            del self.online_users[username]
                        room["users"].discard(username)
    
    def broadcast_to_all(self, message, exclude_user=None):
        """Broadcast message to all connected clients"""
        for username, client_socket in list(self.online_users.items()):
            if username != exclude_user:
                try:
                    client_socket.sendall(json.dumps(message).encode('utf-8'))
                except Exception as e:
                    self.log_event("BROADCAST_ERROR", f"Failed to send to {username}: {e}")
                    if username in self.online_users:
                        del self.online_users[username]
    
    def send_to_user(self, username, message):
        """Send message to specific user"""
        if username in self.online_users:
            try:
                client_socket = self.online_users[username]
                client_socket.sendall(json.dumps(message).encode('utf-8'))
                return True
            except Exception as e:
                self.log_event("SEND_ERROR", f"Failed to send to {username}: {e}")
                if username in self.online_users:
                    del self.online_users[username]
        return False
    
    def start_server(self):
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(10)
            self.server_socket.settimeout(1.0)
            self.running = True
            
            self.print_banner()
            self.animate_startup()
            
            self.print_color(f"SERVER ACTIVE ON {self.host}:{self.port}", "\033[94m")
            self.print_color("LISTENING FOR INCOMING CONNECTIONS...", "\033[97m")
            self.print_color("DATABASE: SQLITE - READY", "\033[92m")
            self.print_color("MISSION VERIFICATION: ENABLED", "\033[95m")
            self.print_color("GENERAL CHAT: ACTIVE", "\033[96m")
            print()
            
            self.log_event("SERVER_START", f"Server started on {self.host}:{self.port}")
            
            admin_thread = threading.Thread(target=self.admin_interface, daemon=True)
            admin_thread.start()
            
            mission_checker_thread = threading.Thread(target=self.check_pending_missions, daemon=True)
            mission_checker_thread.start()
            
            accept_thread = threading.Thread(target=self.accept_connections)
            accept_thread.daemon = True
            accept_thread.start()
            
            while self.running:
                time.sleep(1)
                
        except Exception as e:
            self.log_event("SERVER_ERROR", f"Failed to start server: {e}")
            self.print_color(f"CRITICAL ERROR: {e}", "\033[91m")
        finally:
            self.stop_server()
    
    def check_pending_missions(self):
        """Background task to auto-resolve pending missions after 24 hours"""
        while self.running:
            try:
                current_time = datetime.now()
                pending_missions = db.get_missions("pending_review")
                
                for mission in pending_missions:
                    if mission.get("pending_since"):
                        pending_time = datetime.fromisoformat(mission["pending_since"])
                        hours_pending = (current_time - pending_time).total_seconds() / 3600
                        
                        if hours_pending >= 24:
                            completer = mission["pending_completer"]
                            self._finalize_mission_completion(mission, completer)
                            self.log_event("MISSION_AUTO_APPROVED", 
                                          f"Mission '{mission['title']}' auto-approved after 24 hours", 
                                          completer)
                            
                            auto_approve_msg = {
                                "action": "mission_auto_approved",
                                "mission_id": mission["id"],
                                "mission_title": mission["title"],
                                "text": f"Mission '{mission['title']}' was automatically approved after 24 hours without publisher response.",
                                "time": datetime.now().isoformat()
                            }
                            self.send_to_user(mission["creator"], auto_approve_msg)
                            self.send_to_user(completer, auto_approve_msg)
                
                time.sleep(300)  # Check every 5 minutes
            except Exception as e:
                self.log_event("BACKGROUND_ERROR", f"Mission checker error: {e}")
                time.sleep(60)
    
    def admin_interface(self):
        """Admin interface with mission management"""
        while self.running:
            try:
                print("\n\033[93mADMIN CONSOLE > [s]tatus, [l]ogs, [c]lients, [m]issions, [p]ending, [k]ick, [q]uit:\033[0m ", end="")
                command = input().strip().lower()
                
                if command == 's' or command == 'status':
                    self.print_section_header("SERVER STATUS", "Real-time system metrics")
                    self.print_color(f"ONLINE USERS: {len(self.online_users)}", "\033[97m")
                    self.print_color(f"TOTAL CONNECTIONS: {len(self.clients)}", "\033[97m")
                    self.print_color(f"CHAT ROOMS: {len(self.chat_rooms)}", "\033[97m")
                    
                    missions = db.get_missions()
                    active_missions = len([m for m in missions if m['status'] == 'open'])
                    pending_missions = len([m for m in missions if m['status'] == 'pending_review'])
                    
                    self.print_color(f"ACTIVE MISSIONS: {active_missions}", "\033[97m")
                    self.print_color(f"PENDING MISSIONS: {pending_missions}", "\033[93m")
                    self.print_color(f"USERS IN CHAT: {len(self.chat_rooms['general']['users'])}", "\033[96m")
                    
                elif command == 'l' or command == 'logs':
                    self.print_section_header("RECENT SERVER LOGS", "Last 10 events")
                    logs = db.get_server_logs(10)
                    for log in logs:
                        time_str = log['timestamp'][11:19]
                        event_type = log['log_type']
                        message = log['message']
                        username = log.get('username', 'SYSTEM')
                        
                        if "ERROR" in event_type:
                            color = "\033[91m"
                        elif "LOGIN" in event_type:
                            color = "\033[92m"
                        else:
                            color = "\033[97m"
                            
                        print(f"{color}[{time_str}] {event_type} (@{username}): {message}\033[0m")
                        
                elif command == 'c' or command == 'clients':
                    self.print_section_header("CONNECTED CLIENTS", f"Total: {len(self.clients)}")
                    for i, client in enumerate(self.clients):
                        try:
                            peer = client.getpeername()
                            self.print_color(f"Client {i+1}: {peer[0]}:{peer[1]}", "\033[97m")
                        except:
                            self.print_color(f"Client {i+1}: [DISCONNECTED]", "\033[91m")
                
                elif command == 'm' or command == 'missions':
                    missions = db.get_missions()
                    self.print_section_header("ACTIVE MISSIONS", f"Total: {len(missions)}")
                    for mission in missions:
                        if mission['status'] == 'open':
                            status_color = "\033[92m"
                        elif mission['status'] == 'pending_review':
                            status_color = "\033[93m"
                        else:
                            status_color = "\033[97m"
                            
                        print(f"{status_color}ID: {mission['id']} | {mission['title']} | Reward: {mission['reward']} | Status: {mission['status']}\033[0m")
                        print(f"  Creator: {mission['creator']} | Description: {mission['description'][:50]}...")
                        print("  " + "-" * 50)
                
                elif command == 'p' or command == 'pending':
                    pending_missions = db.get_missions("pending_review")
                    self.print_section_header("PENDING MISSION APPROVALS", f"Total: {len(pending_missions)}")
                    for mission in pending_missions:
                        print(f"\033[93mID: {mission['id']} | {mission['title']} | Reward: {mission['reward']}\033[0m")
                        print(f"  Creator: {mission['creator']} | Completer: {mission.get('pending_completer', 'Unknown')}")
                        if mission.get('pending_since'):
                            pending_time = datetime.fromisoformat(mission['pending_since'])
                            hours_pending = (datetime.now() - pending_time).total_seconds() / 3600
                            print(f"  Pending for: {hours_pending:.1f} hours")
                        print("  " + "-" * 50)
                            
                elif command == 'k' or command == 'kick':
                    username = input("Enter username to kick: ").strip()
                    if username in self.online_users:
                        try:
                            self.online_users[username].close()
                            self.print_color(f"Kicked user: {username}", "\033[92m")
                        except:
                            self.print_color(f"Failed to kick user: {username}", "\033[91m")
                    else:
                        self.print_color(f"User not found or offline: {username}", "\033[91m")
                            
                elif command == 'q' or command == 'quit':
                    self.print_color("SHUTTING DOWN SERVER...", "\033[91m")
                    self.running = False
                    break
                    
            except (KeyboardInterrupt, EOFError):
                self.print_color("\nSHUTTING DOWN SERVER...", "\033[91m")
                self.running = False
                break
            except Exception as e:
                self.print_color(f"ADMIN INTERFACE ERROR: {e}", "\033[91m")
    
    def stop_server(self):
        self.running = False
        self.log_event("SERVER_STOP", "Server shutting down")
        if self.server_socket:
            self.server_socket.close()
        self.print_color("SERVER STOPPED", "\033[91m")
    
    def accept_connections(self):
        while self.running:
            try:
                client_socket, address = self.server_socket.accept()
                client_socket.settimeout(1.0)
                self.clients.append(client_socket)
                
                self.print_color(f"NEW CONNECTION: {address[0]}:{address[1]}", "\033[92m")
                self.log_event("CLIENT_CONNECT", f"New connection from {address[0]}:{address[1]}")
                
                client_thread = threading.Thread(target=self.handle_client, args=(client_socket, address))
                client_thread.daemon = True
                client_thread.start()
                
            except socket.timeout:
                continue
            except Exception as e:
                if self.running:
                    self.log_event("CONNECTION_ERROR", f"Accept error: {e}")
    
    def handle_client(self, client_socket, address):
        client_id = f"{address[0]}:{address[1]}"
        username = None
        
        try:
            while self.running:
                try:
                    ready = select.select([client_socket], [], [], 1.0)
                    if not ready[0]:
                        continue
                    
                    data = client_socket.recv(4096).decode('utf-8').strip()
                    if not data:
                        break
                    
                    # Check rate limiting
                    if not self.check_rate_limit(client_id):
                        error_msg = {"status": "error", "message": "Rate limit exceeded. Please wait before making more requests."}
                        client_socket.sendall(json.dumps(error_msg).encode('utf-8'))
                        time.sleep(1)
                        continue
                    
                    request = json.loads(data)
                    response = self.process_request(request, client_socket)
                    
                    if request.get("action") == "login" and response.get("status") == "success":
                        username = response.get("username")
                        if username:
                            self.online_users[username] = client_socket
                            self.log_event("USER_LOGIN", f"User {username} logged in", username)
                            
                            user_data = db.get_user(username)
                            if user_data and user_data.get('is_admin'):
                                self.admin_connections.append(client_socket)
                                self.log_event("ADMIN_LOGIN", f"Admin {username} connected", username)
                            
                            online_msg = {
                                "action": "user_online",
                                "username": username,
                                "online_users": list(self.online_users.keys())
                            }
                            self.broadcast_to_all(online_msg, exclude_user=username)
                    
                    try:
                        client_socket.sendall(json.dumps(response).encode('utf-8'))
                    except Exception as e:
                        self.log_event("SEND_ERROR", f"Failed to send response to {client_id}: {e}")
                        break
                    
                except socket.timeout:
                    continue
                except json.JSONDecodeError:
                    error_msg = {"status": "error", "message": "Invalid JSON format"}
                    try:
                        client_socket.sendall(json.dumps(error_msg).encode('utf-8'))
                    except:
                        break
                except Exception as e:
                    error_msg = {"status": "error", "message": f"Server error: {str(e)}"}
                    try:
                        client_socket.sendall(json.dumps(error_msg).encode('utf-8'))
                    except:
                        break
                    
        except Exception as e:
            self.log_event("CLIENT_ERROR", f"Client {client_id} error: {e}", username)
        finally:
            if username:
                if username in self.online_users:
                    del self.online_users[username]
                if client_socket in self.admin_connections:
                    self.admin_connections.remove(client_socket)
                
                for room_name, room in self.chat_rooms.items():
                    room["users"].discard(username)
                
                self.log_event("USER_LOGOUT", f"User {username} disconnected", username)
                
                offline_msg = {
                    "action": "user_offline",
                    "username": username,
                    "online_users": list(self.online_users.keys())
                }
                self.broadcast_to_all(offline_msg)
            
            if client_socket in self.clients:
                self.clients.remove(client_socket)
            try:
                client_socket.close()
            except:
                pass
            self.log_event("CLIENT_DISCONNECT", f"Client {client_id} disconnected", username)
    
    def process_request(self, request, client_socket=None):
        try:
            action = request.get("action")
            
            if action == "login":
                return self.handle_login(request)
            elif action == "register":
                return self.handle_register(request)
            elif action == "get_balance":
                return self.handle_get_balance(request)
            elif action == "get_missions":
                return self.handle_get_missions(request)
            elif action == "create_mission":
                return self.handle_create_mission(request)
            elif action == "complete_mission":
                return self.handle_complete_mission(request)
            elif action == "confirm_mission_completion":
                return self.handle_confirm_mission_completion(request)
            elif action == "send_message":
                return self.handle_send_message(request)
            elif action == "get_messages":
                return self.handle_get_messages(request)
            elif action == "join_chat_room":
                return self.handle_join_chat_room(request, client_socket)
            elif action == "leave_chat_room":
                return self.handle_leave_chat_room(request)
            elif action == "send_chat_message":
                return self.handle_send_chat_message(request)
            elif action == "get_chat_rooms":
                return self.handle_get_chat_rooms(request)
            elif action == "get_online_users":
                return self.handle_get_online_users(request)
            elif action == "typing":
                return self.handle_typing(request)
            elif action == "create_private_chat":
                return self.handle_create_private_chat(request)
            elif action == "send_private_message":
                return self.handle_send_private_message(request)
            elif action == "get_server_logs":
                return self.handle_get_server_logs(request)
            elif action == "get_transactions":
                return self.handle_get_transactions(request)
            elif action == "get_pending_missions":
                return self.handle_get_pending_missions(request)
            elif action == "rate_mission_completion":
                return self.handle_rate_mission_completion(request)
            else:
                return {"status": "error", "message": "Unknown command"}
        except Exception as e:
            self.log_event("REQUEST_ERROR", f"Error processing request: {e}")
            return {"status": "error", "message": "Internal server error"}
    
    def handle_login(self, request):
        username = request.get("username")
        password = request.get("password")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        is_valid, message = self.validator.validate_password(password)
        if not is_valid:
            return {"status": "error", "message": message}
        
        user = db.get_user(username)
        if user and user["password"] == db.hash_password(password):
            return {
                "status": "success", 
                "message": "Login successful",
                "username": username,
                "online_users": list(self.online_users.keys()),
                "is_admin": bool(user.get('is_admin', False)),
                "points": user.get('points', 0),
                "reputation": user.get('reputation', 100),
                "rating": user.get('rating', 5.0)
            }
        else:
            self.log_event("LOGIN_FAILED", f"Failed login attempt for user {username}")
            return {"status": "error", "message": "Invalid credentials"}
    
    def handle_register(self, request):
        username = request.get("username")
        password = request.get("password")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        is_valid, message = self.validator.validate_password(password)
        if not is_valid:
            return {"status": "error", "message": message}
        
        if db.create_user(username, password):
            self.log_event("USER_REGISTER", f"New user registered: {username}")
            return {"status": "success", "message": "Registration successful"}
        else:
            return {"status": "error", "message": "Username already exists"}
    
    def handle_get_balance(self, request):
        username = request.get("username")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        user = db.get_user(username)
        if user:
            return {
                "status": "success", 
                "points": user["points"],
                "reputation": user.get("reputation", 100),
                "rating": user.get("rating", 5.0),
                "completed_missions": user.get("completed_missions", 0)
            }
        else:
            return {"status": "error", "message": "User not found"}
    
    def handle_get_missions(self, request):
        """Return all missions with enhanced information"""
        missions = db.get_missions()
        return {"status": "success", "missions": missions}
    
    def handle_create_mission(self, request):
        username = request.get("username")
        title = request.get("title")
        description = request.get("description")
        reward = request.get("reward")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        is_valid, message = self.validator.validate_mission_title(title)
        if not is_valid:
            return {"status": "error", "message": message}
        
        is_valid, message = self.validator.validate_mission_description(description)
        if not is_valid:
            return {"status": "error", "message": message}
        
        is_valid, message = self.validator.validate_points(reward)
        if not is_valid:
            return {"status": "error", "message": message}
        
        user = db.get_user(username)
        if not user:
            return {"status": "error", "message": "User not found"}
        
        if user["points"] < reward:
            return {"status": "error", "message": "Not enough points to create this mission"}
        
        # Deduct points and create mission
        if db.update_user_points(username, -reward):
            mission_id = db.create_mission(title, description, reward, username)
            
            if mission_id:
                self.log_event("MISSION_CREATE", f"Mission '{title}' created with {reward} point reward", username)
                
                # Broadcast to chat room
                mission_msg = {
                    "action": "chat_message",
                    "room_name": "general",
                    "from": "system",
                    "text": f"New mission posted by {username}: {title} - {reward} points reward!",
                    "time": datetime.now().isoformat(),
                    "type": "system"
                }
                self.broadcast_to_room("general", mission_msg)
                
                return {
                    "status": "success", 
                    "message": "Mission created successfully", 
                    "mission_id": mission_id
                }
            else:
                return {"status": "error", "message": "Failed to create mission in database"}
        else:
            return {"status": "error", "message": "Failed to deduct points"}
    
    def handle_complete_mission(self, request):
        mission_id = request.get("mission_id")
        completer = request.get("completer")
        
        # Input validation
        is_valid, message = self.validator.validate_username(completer)
        if not is_valid:
            return {"status": "error", "message": message}
        
        if not mission_id or not isinstance(mission_id, int) or mission_id <= 0:
            return {"status": "error", "message": "Invalid mission ID"}
        
        mission = db.get_mission(mission_id)
        if not mission:
            return {"status": "error", "message": "Mission not found"}
        
        if mission["status"] != "open":
            return {"status": "error", "message": "Mission is not available"}
        
        creator_user = db.get_user(mission["creator"])
        completer_user = db.get_user(completer)
        if not creator_user or not completer_user:
            return {"status": "error", "message": "User not found"}
        
        if mission["creator"] == completer:
            return {"status": "error", "message": "Cannot complete your own mission"}
        
        if mission.get("requires_confirmation", True):
            if db.update_mission_status(mission_id, "pending_review", pending_completer=completer):
                confirmation_msg = {
                    "action": "mission_completion_pending",
                    "mission_id": mission_id,
                    "mission_title": mission["title"],
                    "completer": completer,
                    "text": f"User {completer} claims to have completed your mission '{mission['title']}'. Please confirm completion to award {mission['reward']} points.",
                    "time": datetime.now().isoformat()
                }
                self.send_to_user(mission["creator"], confirmation_msg)
                
                self.log_event("MISSION_PENDING", 
                              f"Mission '{mission['title']}' completion pending confirmation from {mission['creator']}", 
                              completer)
                
                return {
                    "status": "success", 
                    "message": "Mission completion submitted for publisher confirmation",
                    "requires_confirmation": True
                }
            else:
                return {"status": "error", "message": "Failed to update mission status"}
        else:
            return self._finalize_mission_completion(mission, completer)
    
    def handle_confirm_mission_completion(self, request):
        """Handle publisher confirmation of mission completion"""
        mission_id = request.get("mission_id")
        publisher = request.get("username")
        confirmed = request.get("confirmed")
        
        # Input validation
        is_valid, message = self.validator.validate_username(publisher)
        if not is_valid:
            return {"status": "error", "message": message}
        
        if not mission_id or not isinstance(mission_id, int) or mission_id <= 0:
            return {"status": "error", "message": "Invalid mission ID"}
        
        if confirmed not in [True, False]:
            return {"status": "error", "message": "Invalid confirmation value"}
        
        mission = db.get_mission(mission_id)
        if not mission or mission["creator"] != publisher:
            return {"status": "error", "message": "Mission not found or not authorized"}
        
        if mission["status"] != "pending_review":
            return {"status": "error", "message": "Mission not pending review"}
        
        completer = mission.get("pending_completer")
        if not completer:
            return {"status": "error", "message": "No completer found for this mission"}
        
        if confirmed:
            result = self._finalize_mission_completion(mission, completer)
            
            completion_msg = {
                "action": "mission_confirmed",
                "mission_id": mission_id,
                "mission_title": mission["title"],
                "text": f"Publisher confirmed your mission completion! {mission['reward']} points awarded.",
                "time": datetime.now().isoformat()
            }
            self.send_to_user(completer, completion_msg)
            
            rating_msg = {
                "action": "rate_mission_completer",
                "mission_id": mission_id,
                "mission_title": mission["title"],
                "completer": completer,
                "text": f"Please rate {completer}'s performance on mission '{mission['title']}' (1-5 stars).",
                "time": datetime.now().isoformat()
            }
            self.send_to_user(publisher, rating_msg)
            
            self.log_event("MISSION_CONFIRMED", 
                          f"Mission '{mission['title']}' completion confirmed by publisher", 
                          publisher)
            
            return result
        else:
            if db.update_mission_status(mission_id, "open"):
                # Return points to mission creator
                db.update_user_points(publisher, mission["reward"])
                
                # Notify completer
                rejection_msg = {
                    "action": "mission_rejected",
                    "mission_id": mission_id,
                    "mission_title": mission["title"],
                    "text": f"Publisher did not confirm your mission completion. Mission is available again.",
                    "time": datetime.now().isoformat()
                }
                self.send_to_user(completer, rejection_msg)
                
                self.log_event("MISSION_REJECTED", 
                              f"Mission '{mission['title']}' completion rejected by publisher", 
                              publisher)
                
                return {"status": "success", "message": "Mission completion rejected"}
            else:
                return {"status": "error", "message": "Failed to update mission status"}
    
    def _finalize_mission_completion(self, mission, completer):
        """Helper method to finalize mission completion"""
        reward = mission["reward"]
        
        if db.update_mission_status(mission["id"], "completed", accepted_by=completer):
            # Transfer points to completer
            if db.update_user_points(completer, reward):
                # Update user stats
                db.update_user_stats(completer, completed_missions=1)
                
                # Record transaction
                db.create_transaction(mission["creator"], completer, reward, mission["title"], mission["id"])
                
                self.log_event("MISSION_COMPLETE", 
                              f"Mission '{mission['title']}' completed by {completer} for {reward} points", 
                              completer)
                
                # Notify mission chat room
                mission_msg = {
                    "action": "chat_message",
                    "room_name": "general",
                    "from": "system",
                    "text": f"Mission '{mission['title']}' completed by {completer}! {reward} points transferred.",
                    "time": datetime.now().isoformat(),
                    "type": "system"
                }
                self.broadcast_to_room("general", mission_msg)
                
                return {
                    "status": "success", 
                    "message": "Mission completed successfully", 
                    "reward": reward
                }
            else:
                return {"status": "error", "message": "Failed to transfer points"}
        else:
            return {"status": "error", "message": "Failed to update mission status"}
    
    def handle_get_pending_missions(self, request):
        """Get missions pending confirmation for a user"""
        username = request.get("username")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        user = db.get_user(username)
        if not user:
            return {"status": "error", "message": "User not found"}
        
        pending_missions = db.get_pending_missions(username)
        
        return {
            "status": "success", 
            "pending_missions": pending_missions,
            "count": len(pending_missions)
        }
    
    def handle_rate_mission_completion(self, request):
        """Handle rating of mission completion"""
        mission_id = request.get("mission_id")
        rater = request.get("username")
        rating = request.get("rating")
        completer = request.get("completer")
        
        # Input validation
        is_valid, message = self.validator.validate_username(rater)
        if not is_valid:
            return {"status": "error", "message": message}
        
        is_valid, message = self.validator.validate_username(completer)
        if not is_valid:
            return {"status": "error", "message": message}
        
        if not mission_id or not isinstance(mission_id, int) or mission_id <= 0:
            return {"status": "error", "message": "Invalid mission ID"}
        
        if not isinstance(rating, int) or not (1 <= rating <= 5):
            return {"status": "error", "message": "Rating must be an integer between 1 and 5"}
        
        rater_user = db.get_user(rater)
        completer_user = db.get_user(completer)
        if not rater_user or not completer_user:
            return {"status": "error", "message": "User not found"}
        
        # Update completer's rating
        if db.update_user_rating(completer, rating):
            self.log_event("MISSION_RATED", 
                          f"Rated {completer} {rating} stars for mission completion", 
                          rater)
            
            # Notify completer about rating
            rating_msg = {
                "action": "received_rating",
                "mission_id": mission_id,
                "rater": rater,
                "rating": rating,
                "text": f"You received a {rating}-star rating from {rater} for your mission completion.",
                "time": datetime.now().isoformat()
            }
            self.send_to_user(completer, rating_msg)
            
            return {"status": "success", "message": "Rating submitted successfully"}
        else:
            return {"status": "error", "message": "Failed to update rating"}
    
    def handle_send_message(self, request):
        from_user = request.get("from")
        to_user = request.get("to")
        text = request.get("text")
        
        # Input validation
        is_valid, message = self.validator.validate_username(from_user)
        if not is_valid:
            return {"status": "error", "message": message}
        
        is_valid, message = self.validator.validate_username(to_user)
        if not is_valid:
            return {"status": "error", "message": message}
        
        if not text or len(text.strip()) == 0 or len(text) > 1000:
            return {"status": "error", "message": "Message must be 1-1000 characters long"}
        
        from_user_data = db.get_user(from_user)
        to_user_data = db.get_user(to_user)
        if not from_user_data or not to_user_data:
            return {"status": "error", "message": "User not found"}
        
        # Store message in database
        if db.save_private_message(from_user, to_user, text):
            return {"status": "success", "message": "Message sent"}
        else:
            return {"status": "error", "message": "Failed to save message"}
    
    def handle_get_messages(self, request):
        username = request.get("username")
        with_user = request.get("with_user")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        user = db.get_user(username)
        if not user:
            return {"status": "error", "message": "User not found"}
        
        if with_user:
            is_valid, message = self.validator.validate_username(with_user)
            if not is_valid:
                return {"status": "error", "message": message}
                
            messages = db.get_private_messages(username, with_user)
        else:
            # Get all conversations for the user
            messages = []
            # This would require a more complex query to get all unique conversations
        
        return {"status": "success", "messages": messages}
    
    def handle_join_chat_room(self, request, client_socket):
        username = request.get("username")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        user = db.get_user(username)
        if not user:
            return {"status": "error", "message": "User not found"}
        
        room_name = "general"
        room = self.chat_rooms[room_name]
        room["users"].add(username)
        
        self.log_event("CHAT_JOIN", f"User {username} joined general chat", username)
        
        join_msg = {
            "action": "user_joined_room",
            "room_name": room_name,
            "username": username,
            "message": f"{username} joined the chat",
            "type": "system",
            "time": datetime.now().isoformat()
        }
        self.broadcast_to_room(room_name, join_msg, exclude_user=username)
        
        # Get chat history from database
        chat_messages = db.get_chat_messages(room_name)
        
        welcome_msg = {
            "action": "chat_message",
            "room_name": room_name,
            "from": "system",
            "text": f"Welcome to General Chat, {username}! Type your messages below.",
            "time": datetime.now().isoformat(),
            "type": "system"
        }
        self.send_to_user(username, welcome_msg)
        
        online_users_msg = {
            "action": "online_users_update",
            "room_name": room_name,
            "users": list(room["users"]),
            "count": len(room["users"])
        }
        self.send_to_user(username, online_users_msg)
        
        return {
            "status": "success", 
            "message": f"Joined General Chat",
            "room_messages": chat_messages,
            "room_users": list(room["users"]),
            "room_name": room_name
        }
    
    def handle_leave_chat_room(self, request):
        username = request.get("username")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        room_name = "general"
        
        if room_name in self.chat_rooms and username in self.chat_rooms[room_name]["users"]:
            self.chat_rooms[room_name]["users"].discard(username)
            
            self.log_event("CHAT_LEAVE", f"User {username} left general chat", username)
            
            leave_msg = {
                "action": "user_left_room",
                "room_name": room_name,
                "username": username,
                "message": f"{username} left the chat",
                "type": "system",
                "time": datetime.now().isoformat()
            }
            self.broadcast_to_room(room_name, leave_msg)
            
            online_users_msg = {
                "action": "online_users_update",
                "room_name": room_name,
                "users": list(self.chat_rooms[room_name]["users"]),
                "count": len(self.chat_rooms[room_name]["users"])
            }
            self.broadcast_to_room(room_name, online_users_msg)
            
            return {"status": "success", "message": f"Left general chat"}
        
        return {"status": "error", "message": "Not in chat room"}
    
    def handle_send_chat_message(self, request):
        username = request.get("username")
        text = request.get("text")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        if not text or len(text.strip()) == 0 or len(text) > 1000:
            return {"status": "error", "message": "Message must be 1-1000 characters long"}
        
        user = db.get_user(username)
        if not user:
            return {"status": "error", "message": "User not found"}
        
        room_name = "general"
        
        if username not in self.chat_rooms[room_name]["users"]:
            return {"status": "error", "message": "Not in chat room"}
        
        message = {
            "action": "chat_message",
            "room_name": room_name,
            "from": username,
            "text": text,
            "time": datetime.now().isoformat(),
            "type": "user"
        }
        
        # Save to database
        if db.save_chat_message(room_name, username, text):
            # Also keep in memory for current session
            room = self.chat_rooms[room_name]
            room["messages"].append(message)
            if len(room["messages"]) > 200:
                room["messages"] = room["messages"][-200:]
            
            self.broadcast_to_room(room_name, message)
            
            self.log_event("CHAT_MESSAGE", f"User {username} sent: {text[:50]}...", username)
            return {"status": "success", "message": "Message sent"}
        else:
            return {"status": "error", "message": "Failed to save message"}
    
    def handle_get_chat_rooms(self, request):
        room_name = "general"
        room_data = self.chat_rooms[room_name]
        
        rooms_info = [{
            "name": room_name,
            "display_name": room_data["name"],
            "user_count": len(room_data["users"]),
            "online_users": list(room_data["users"])
        }]
        
        return {"status": "success", "chat_rooms": rooms_info}
    
    def handle_get_online_users(self, request):
        return {"status": "success", "users": list(self.online_users.keys())}
    
    def handle_typing(self, request):
        username = request.get("username")
        room_name = request.get("room_name")
        typing = request.get("typing", False)
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        if typing:
            self.typing_users[username] = time.time()
            typing_msg = {
                "action": "user_typing",
                "room_name": room_name,
                "username": username,
                "typing": True
            }
            self.broadcast_to_room(room_name, typing_msg, exclude_user=username)
            return {"status": "success", "message": "Typing started"}
        elif username in self.typing_users:
            del self.typing_users[username]
            typing_msg = {
                "action": "user_typing",
                "room_name": room_name,
                "username": username,
                "typing": False
            }
            self.broadcast_to_room(room_name, typing_msg, exclude_user=username)
            return {"status": "success", "message": "Typing stopped"}
        
        return {"status": "error", "message": "User not found"}
    
    def handle_create_private_chat(self, request):
        user1 = request.get("username")
        user2 = request.get("target_user")
        
        # Input validation
        is_valid, message = self.validator.validate_username(user1)
        if not is_valid:
            return {"status": "error", "message": message}
        
        is_valid, message = self.validator.validate_username(user2)
        if not is_valid:
            return {"status": "error", "message": message}
        
        user1_data = db.get_user(user1)
        user2_data = db.get_user(user2)
        if not user1_data or not user2_data:
            return {"status": "error", "message": "User not found"}
        
        chat_key = tuple(sorted([user1, user2]))
        
        return {
            "status": "success", 
            "message": "Private chat ready",
            "chat_messages": self.private_chats[chat_key][-50:]
        }
    
    def handle_send_private_message(self, request):
        from_user = request.get("from")
        to_user = request.get("to")
        text = request.get("text")
        
        # Input validation
        is_valid, message = self.validator.validate_username(from_user)
        if not is_valid:
            return {"status": "error", "message": message}
        
        is_valid, message = self.validator.validate_username(to_user)
        if not is_valid:
            return {"status": "error", "message": message}
        
        if not text or len(text.strip()) == 0 or len(text) > 1000:
            return {"status": "error", "message": "Message must be 1-1000 characters long"}
        
        from_user_data = db.get_user(from_user)
        to_user_data = db.get_user(to_user)
        if not from_user_data or not to_user_data:
            return {"status": "error", "message": "User not found"}
        
        message = {
            "action": "private_message",
            "from": from_user,
            "to": to_user,
            "text": text,
            "time": datetime.now().isoformat()
        }
        
        # Save to database
        if db.save_private_message(from_user, to_user, text):
            chat_key = tuple(sorted([from_user, to_user]))
            self.private_chats[chat_key].append(message)
            
            self.log_event("PRIVATE_MESSAGE", f"Private message from {from_user} to {to_user}", from_user)
            
            if self.send_to_user(to_user, message):
                return {"status": "success", "message": "Message sent"}
            else:
                return {"status": "success", "message": "Message sent (user offline)"}
        else:
            return {"status": "error", "message": "Failed to save message"}
    
    def handle_get_server_logs(self, request):
        username = request.get("username")
        
        # Input validation
        is_valid, message = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": message}
        
        user = db.get_user(username)
        if user and user.get('is_admin'):
            logs = db.get_server_logs()
            return {
                "status": "success", 
                "logs": logs,
                "total_logs": len(logs)
            }
        else:
            return {"status": "error", "message": "Admin access required"}

    def handle_get_transactions(self, request):
        """Advanced transaction retrieval endpoint.
           Supported request fields:
             - username (requester)
             - target_user (whose history to view; must equal username unless requester is admin)
             - peer (other party filter)
             - limit (max records, default 100)
             - offset (pagination offset)
             - since / until (ISO datetime strings)
             - mission_id (int)
             - min_amount (int)
             - mode: 'history'|'summary'|'export' (default 'history')
             - deliver_as_private_message: bool (if True server will send PM(s) to the requester)
        """
        username = request.get("username")
        target_user = request.get("target_user", username)
        peer = request.get("peer")
        limit = request.get("limit", 100)
        offset = request.get("offset", 0)
        since = request.get("since")
        until = request.get("until")
        mission_id = request.get("mission_id")
        min_amount = request.get("min_amount")
        mode = request.get("mode", "history")
        deliver_pm = bool(request.get("deliver_as_private_message", True))

        # Validate basic inputs
        is_valid, msg = self.validator.validate_username(username)
        if not is_valid:
            return {"status": "error", "message": msg}

        if peer:
            is_valid, msg = self.validator.validate_username(peer)
            if not is_valid:
                return {"status": "error", "message": msg}

        try:
            limit = int(limit)
            offset = int(offset)
            if limit <= 0 or limit > 1000:
                return {"status": "error", "message": "Limit must be between 1 and 1000"}
            if offset < 0:
                offset = 0
        except (ValueError, TypeError):
            return {"status": "error", "message": "Invalid limit/offset"}

        requester = db.get_user(username)
        if not requester:
            return {"status": "error", "message": "User not found"}

        # Authorization: only admins can request other users' history
        if target_user != username and not requester.get('is_admin'):
            return {"status": "error", "message": "Unauthorized request"}

        # Rate limit per-user for heavy transaction queries
        tx_limit_window = 60  # seconds
        tx_max_requests = 5
        now = time.time()
        tx_requests = getattr(self, 'tx_rate_limits', defaultdict(list))
        # prune
        tx_requests[username] = [t for t in tx_requests.get(username, []) if now - t < tx_limit_window]
        if len(tx_requests[username]) >= tx_max_requests and not requester.get('is_admin'):
            self.tx_rate_limits = tx_requests
            return {"status": "error", "message": "Too many transaction requests; try again later"}
        tx_requests[username].append(now)
        self.tx_rate_limits = tx_requests

        # Build SQL with optional filters
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        try:
            where_clauses = ['(from_user = ? OR to_user = ?)']
            params = [target_user, target_user]

            if peer:
                where_clauses.append('((from_user = ? AND to_user = ?) OR (from_user = ? AND to_user = ?))')
                params.extend([target_user, peer, peer, target_user])

            if mission_id:
                try:
                    mission_id = int(mission_id)
                    where_clauses.append('mission_id = ?')
                    params.append(mission_id)
                except (ValueError, TypeError):
                    pass

            if min_amount:
                try:
                    min_amount = int(min_amount)
                    where_clauses.append('amount >= ?')
                    params.append(min_amount)
                except (ValueError, TypeError):
                    pass

            if since:
                try:
                    # basic validation; DB compares ISO strings lexicographically for ISO format
                    where_clauses.append('timestamp >= ?')
                    params.append(since)
                except Exception:
                    pass

            if until:
                try:
                    where_clauses.append('timestamp <= ?')
                    params.append(until)
                except Exception:
                    pass

            query = 'SELECT * FROM transactions'
            if where_clauses:
                query += ' WHERE ' + ' AND '.join(where_clauses)

            query += ' ORDER BY timestamp DESC LIMIT ? OFFSET ?'
            params.extend([limit, offset])

            cursor.execute(query, tuple(params))
            rows = [dict(r) for r in cursor.fetchall()]

            # Log the request
            self.log_event('TRANSACTION_QUERY', f"User {username} requested transactions (target={target_user}, peer={peer}, mode={mode})", username)

            # Build textual output lines
            def format_line(t):
                ts = t.get('timestamp', '')
                time_part = ts if not ts else ts
                return f"[{time_part}] {t.get('from_user')} -> {t.get('to_user')}: {t.get('amount')} pts | {t.get('mission_title','')} (id:{t.get('mission_id')})"

            MAX_PM_CHARS = 1500

            if mode == 'summary':
                # compute simple summary
                sent = sum(t['amount'] for t in rows if t['from_user'] == target_user)
                received = sum(t['amount'] for t in rows if t['to_user'] == target_user)
                total = len(rows)
                summary_lines = [f"Transaction Summary for {target_user}", f"Records returned: {total}", f"Total sent (in this page): {sent}", f"Total received (in this page): {received}"]
                text = '\n'.join(summary_lines)
                if deliver_pm:
                    db.save_private_message('system', username, text)
                    self.send_to_user(username, {"action": "private_message", "from": "system", "to": username, "text": text, "time": datetime.now().isoformat()})
                    return {"status": "success", "message": "Summary delivered as private message"}
                return {"status": "success", "summary": summary_lines}

            if mode == 'export':
                # CSV export
                output = io.StringIO()
                writer = csv.writer(output)
                writer.writerow(['id','timestamp','from_user','to_user','amount','mission_title','mission_id'])
                for t in rows:
                    writer.writerow([t.get('id'), t.get('timestamp'), t.get('from_user'), t.get('to_user'), t.get('amount'), t.get('mission_title'), t.get('mission_id')])
                csv_text = output.getvalue()
                output.close()

                # deliver as PM in chunks
                if deliver_pm:
                    # split by MAX_PM_CHARS
                    start = 0
                    chunk_index = 1
                    while start < len(csv_text):
                        chunk = csv_text[start:start+MAX_PM_CHARS]
                        header = f"CSV EXPORT (part {chunk_index}) for {target_user}\n"
                        text = header + chunk
                        db.save_private_message('system', username, text)
                        self.send_to_user(username, {"action": "private_message", "from": "system", "to": username, "text": text, "time": datetime.now().isoformat()})
                        start += MAX_PM_CHARS
                        chunk_index += 1

                    return {"status": "success", "message": "CSV export delivered as private messages"}

                return {"status": "success", "csv": csv_text, "count": len(rows)}

            # Default: 'history' mode - build human-readable lines and chunk into PMs
            if not rows:
                if deliver_pm:
                    text = "No transactions found."
                    db.save_private_message('system', username, text)
                    self.send_to_user(username, {"action": "private_message", "from": "system", "to": username, "text": text, "time": datetime.now().isoformat()})
                    return {"status": "success", "message": "No transactions found; delivered as private message"}
                return {"status": "success", "transactions": [], "count": 0}

            lines = [format_line(t) for t in rows]

            if deliver_pm:
                # chunk lines into PM-sized messages
                current = "TRANSACTION HISTORY:\n"
                part = 1
                for line in lines:
                    # ensure newline
                    add = line + '\n'
                    if len(current) + len(add) > MAX_PM_CHARS:
                        db.save_private_message('system', username, current)
                        self.send_to_user(username, {"action": "private_message", "from": "system", "to": username, "text": current, "time": datetime.now().isoformat()})
                        current = f"TRANSACTION HISTORY (cont)\n{add}"
                        part += 1
                    else:
                        current += add

                # send remainder
                if current:
                    db.save_private_message('system', username, current)
                    self.send_to_user(username, {"action": "private_message", "from": "system", "to": username, "text": current, "time": datetime.now().isoformat()})

                return {"status": "success", "message": f"Transaction history delivered as {part} private messages", "count": len(rows)}

            # fallback return raw JSON
            return {"status": "success", "transactions": rows, "count": len(rows)}

        except Exception as e:
            self.log_event('TRANSACTION_ERROR', f"Error in transaction query: {e}")
            return {"status": "error", "message": "Internal server error"}
        finally:
            try:
                conn.close()
            except:
                pass

def main():
    server = GhazwaServer()
    
    try:
        server.start_server()
    except KeyboardInterrupt:
        print("\n\033[91mSHUTTING DOWN SERVER...\033[0m")
        server.stop_server()

if __name__ == "__main__":
    main()