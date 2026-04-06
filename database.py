import sqlite3
import os
from datetime import datetime
from pathlib import Path

# Database file location
DB_PATH = Path(__file__).parent / 'portfolio.db'

def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Create messages table
    c.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create visitors table
    c.execute('''
        CREATE TABLE IF NOT EXISTS visitors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            visit_date DATE NOT NULL,
            visitor_count INTEGER DEFAULT 1
        )
    ''')
    
    # Create daily stats table
    c.execute('''
        CREATE TABLE IF NOT EXISTS daily_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date DATE UNIQUE NOT NULL,
            visitor_count INTEGER DEFAULT 0,
            message_count INTEGER DEFAULT 0
        )
    ''')
    
    conn.commit()
    conn.close()

def save_message(name, email, message):
    """Save a contact message to the database"""
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('''
            INSERT INTO messages (name, email, message)
            VALUES (?, ?, ?)
        ''', (name, email, message))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error saving message: {e}")
        return False

def get_all_messages():
    """Retrieve all messages from the database"""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
        c.execute('SELECT * FROM messages ORDER BY timestamp DESC')
        messages = [dict(row) for row in c.fetchall()]
        conn.close()
        return messages
    except Exception as e:
        print(f"Error retrieving messages: {e}")
        return []

def delete_message(message_id):
    """Delete a message from the database"""
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('DELETE FROM messages WHERE id = ?', (message_id,))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error deleting message: {e}")
        return False

def record_visitor():
    """Record a visitor visit"""
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        today = datetime.now().date()
        
        # Check if today's record exists
        c.execute('SELECT * FROM daily_stats WHERE date = ?', (today,))
        result = c.fetchone()
        
        if result:
            c.execute('UPDATE daily_stats SET visitor_count = visitor_count + 1 WHERE date = ?', (today,))
        else:
            c.execute('INSERT INTO daily_stats (date, visitor_count) VALUES (?, 1)', (today,))
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error recording visitor: {e}")
        return False

def get_visitor_stats():
    """Get visitor statistics"""
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        today = datetime.now().date()
        
        # Total visitors
        c.execute('SELECT SUM(visitor_count) FROM daily_stats')
        total = c.fetchone()[0] or 0
        
        # Today's visitors
        c.execute('SELECT visitor_count FROM daily_stats WHERE date = ?', (today,))
        today_count = c.fetchone()
        today_count = today_count[0] if today_count else 0
        
        conn.close()
        return {
            'total_visitors': total,
            'visitors_today': today_count
        }
    except Exception as e:
        print(f"Error getting visitor stats: {e}")
        return {'total_visitors': 0, 'visitors_today': 0}

def get_admin_stats():
    """Get admin dashboard statistics"""
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        today = datetime.now().date()
        
        # Total visitors
        c.execute('SELECT SUM(visitor_count) FROM daily_stats')
        total_visitors = c.fetchone()[0] or 0
        
        # Today's visitors
        c.execute('SELECT visitor_count FROM daily_stats WHERE date = ?', (today,))
        visitors_today = c.fetchone()
        visitors_today = visitors_today[0] if visitors_today else 0
        
        # Total messages
        c.execute('SELECT COUNT(*) FROM messages')
        total_messages = c.fetchone()[0] or 0
        
        conn.close()
        return {
            'total_visitors': total_visitors,
            'visitors_today': visitors_today,
            'total_messages': total_messages
        }
    except Exception as e:
        print(f"Error getting admin stats: {e}")
        return {
            'total_visitors': 0,
            'visitors_today': 0,
            'total_messages': 0
        }
