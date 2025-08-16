"""
Knowledge Sharing Module
=======================

Farmer-to-farmer knowledge sharing:
- Community forum
- Voice-to-text messages
- Sign language video support
- Knowledge base
- Moderation system
"""

import json
import sqlite3
from typing import Dict, List, Any
from datetime import datetime, timedelta
import hashlib

class KnowledgeSharing:
    def __init__(self):
        self.db_path = 'knowledge_sharing.db'
        self.init_database()
        
        # Message categories
        self.categories = {
            'pest_management': 'Pest Management',
            'soil_health': 'Soil Health',
            'irrigation': 'Irrigation',
            'fertilizer': 'Fertilizer',
            'crop_rotation': 'Crop Rotation',
            'weather': 'Weather',
            'market': 'Market Information',
            'technology': 'Technology',
            'general': 'General Discussion'
        }
    
    def init_database(self):
        """Initialize SQLite database for knowledge sharing"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Create tables
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS farmers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    farmer_id TEXT UNIQUE,
                    name TEXT,
                    location TEXT,
                    language TEXT DEFAULT 'en',
                    join_date TEXT,
                    reputation_score INTEGER DEFAULT 0
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    farmer_id TEXT,
                    category TEXT,
                    title TEXT,
                    content TEXT,
                    message_type TEXT DEFAULT 'text',
                    media_url TEXT,
                    timestamp TEXT,
                    likes INTEGER DEFAULT 0,
                    replies INTEGER DEFAULT 0,
                    is_verified BOOLEAN DEFAULT FALSE,
                    FOREIGN KEY (farmer_id) REFERENCES farmers (farmer_id)
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS replies (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    message_id INTEGER,
                    farmer_id TEXT,
                    content TEXT,
                    timestamp TEXT,
                    likes INTEGER DEFAULT 0,
                    FOREIGN KEY (message_id) REFERENCES messages (id),
                    FOREIGN KEY (farmer_id) REFERENCES farmers (farmer_id)
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS knowledge_base (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    content TEXT,
                    category TEXT,
                    language TEXT,
                    created_by TEXT,
                    created_at TEXT,
                    updated_at TEXT,
                    views INTEGER DEFAULT 0
                )
            ''')
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"Database initialization error: {e}")
    
    def share_knowledge(self, farmer_id: str, message: str, language: str = 'en') -> Dict[str, Any]:
        """Share farmer knowledge"""
        try:
            # Parse message for category and content
            parsed_message = self._parse_message(message)
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Ensure farmer exists
            self._ensure_farmer_exists(farmer_id, language)
            
            # Store message
            cursor.execute('''
                INSERT INTO messages (farmer_id, category, title, content, message_type, timestamp)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                farmer_id,
                parsed_message['category'],
                parsed_message['title'],
                parsed_message['content'],
                'text',
                datetime.now().isoformat()
            ))
            
            message_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return {
                'success': True,
                'message_id': message_id,
                'category': parsed_message['category'],
                'title': parsed_message['title'],
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"Knowledge sharing error: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_messages(self, category: str = None, language: str = 'en', limit: int = 20) -> List[Dict[str, Any]]:
        """Get messages from the community"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            if category:
                cursor.execute('''
                    SELECT m.*, f.name, f.location, f.reputation_score
                    FROM messages m
                    JOIN farmers f ON m.farmer_id = f.farmer_id
                    WHERE m.category = ? AND f.language = ?
                    ORDER BY m.timestamp DESC
                    LIMIT ?
                ''', (category, language, limit))
            else:
                cursor.execute('''
                    SELECT m.*, f.name, f.location, f.reputation_score
                    FROM messages m
                    JOIN farmers f ON m.farmer_id = f.farmer_id
                    WHERE f.language = ?
                    ORDER BY m.timestamp DESC
                    LIMIT ?
                ''', (language, limit))
            
            messages = []
            for row in cursor.fetchall():
                message = {
                    'id': row[0],
                    'farmer_id': row[1],
                    'category': row[2],
                    'title': row[3],
                    'content': row[4],
                    'message_type': row[5],
                    'media_url': row[6],
                    'timestamp': row[7],
                    'likes': row[8],
                    'replies': row[9],
                    'is_verified': row[10],
                    'farmer_name': row[11],
                    'farmer_location': row[12],
                    'reputation_score': row[13]
                }
                messages.append(message)
            
            conn.close()
            return messages
            
        except Exception as e:
            print(f"Get messages error: {e}")
            return []
    
    def add_reply(self, message_id: int, farmer_id: str, content: str) -> Dict[str, Any]:
        """Add reply to a message"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Add reply
            cursor.execute('''
                INSERT INTO replies (message_id, farmer_id, content, timestamp)
                VALUES (?, ?, ?, ?)
            ''', (message_id, farmer_id, content, datetime.now().isoformat()))
            
            # Update reply count
            cursor.execute('''
                UPDATE messages SET replies = replies + 1 WHERE id = ?
            ''', (message_id,))
            
            conn.commit()
            conn.close()
            
            return {
                'success': True,
                'reply_id': cursor.lastrowid,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"Add reply error: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def like_message(self, message_id: int, farmer_id: str) -> Dict[str, Any]:
        """Like a message"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Increment likes
            cursor.execute('''
                UPDATE messages SET likes = likes + 1 WHERE id = ?
            ''', (message_id,))
            
            conn.commit()
            conn.close()
            
            return {
                'success': True,
                'message': 'Message liked successfully'
            }
            
        except Exception as e:
            print(f"Like message error: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def search_knowledge(self, query: str, language: str = 'en') -> List[Dict[str, Any]]:
        """Search knowledge base and messages"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Search messages
            cursor.execute('''
                SELECT m.*, f.name, f.location
                FROM messages m
                JOIN farmers f ON m.farmer_id = f.farmer_id
                WHERE (m.title LIKE ? OR m.content LIKE ?) AND f.language = ?
                ORDER BY m.timestamp DESC
                LIMIT 10
            ''', (f'%{query}%', f'%{query}%', language))
            
            messages = []
            for row in cursor.fetchall():
                message = {
                    'type': 'message',
                    'id': row[0],
                    'title': row[3],
                    'content': row[4],
                    'category': row[2],
                    'farmer_name': row[11],
                    'timestamp': row[7],
                    'likes': row[8]
                }
                messages.append(message)
            
            # Search knowledge base
            cursor.execute('''
                SELECT * FROM knowledge_base
                WHERE (title LIKE ? OR content LIKE ?) AND language = ?
                ORDER BY views DESC
                LIMIT 5
            ''', (f'%{query}%', f'%{query}%', language))
            
            knowledge_articles = []
            for row in cursor.fetchall():
                article = {
                    'type': 'knowledge_base',
                    'id': row[0],
                    'title': row[1],
                    'content': row[2],
                    'category': row[3],
                    'views': row[7]
                }
                knowledge_articles.append(article)
            
            conn.close()
            
            return messages + knowledge_articles
            
        except Exception as e:
            print(f"Search error: {e}")
            return []
    
    def get_popular_topics(self, language: str = 'en') -> List[Dict[str, Any]]:
        """Get popular topics based on engagement"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT category, COUNT(*) as message_count, AVG(likes) as avg_likes
                FROM messages m
                JOIN farmers f ON m.farmer_id = f.farmer_id
                WHERE f.language = ?
                GROUP BY category
                ORDER BY message_count DESC, avg_likes DESC
                LIMIT 5
            ''', (language,))
            
            topics = []
            for row in cursor.fetchall():
                topic = {
                    'category': row[0],
                    'category_name': self.categories.get(row[0], row[0]),
                    'message_count': row[1],
                    'avg_likes': round(row[2], 1)
                }
                topics.append(topic)
            
            conn.close()
            return topics
            
        except Exception as e:
            print(f"Popular topics error: {e}")
            return []
    
    def add_knowledge_article(self, title: str, content: str, category: str, 
                             language: str, created_by: str) -> Dict[str, Any]:
        """Add article to knowledge base"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO knowledge_base (title, content, category, language, created_by, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                title,
                content,
                category,
                language,
                created_by,
                datetime.now().isoformat(),
                datetime.now().isoformat()
            ))
            
            article_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return {
                'success': True,
                'article_id': article_id,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"Add knowledge article error: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _parse_message(self, message: str) -> Dict[str, str]:
        """Parse message to extract category and title"""
        # Simple keyword-based categorization
        message_lower = message.lower()
        
        category = 'general'
        if any(word in message_lower for word in ['pest', 'insect', 'disease']):
            category = 'pest_management'
        elif any(word in message_lower for word in ['soil', 'nitrogen', 'phosphorus', 'potassium']):
            category = 'soil_health'
        elif any(word in message_lower for word in ['water', 'irrigation', 'drip']):
            category = 'irrigation'
        elif any(word in message_lower for word in ['fertilizer', 'urea', 'dap']):
            category = 'fertilizer'
        elif any(word in message_lower for word in ['rotation', 'crop']):
            category = 'crop_rotation'
        elif any(word in message_lower for word in ['weather', 'rain', 'temperature']):
            category = 'weather'
        elif any(word in message_lower for word in ['price', 'market', 'sell']):
            category = 'market'
        elif any(word in message_lower for word in ['technology', 'app', 'digital']):
            category = 'technology'
        
        # Extract title (first sentence or first 50 characters)
        title = message.split('.')[0][:50]
        if len(title) < len(message):
            title += '...'
        
        return {
            'category': category,
            'title': title,
            'content': message
        }
    
    def _ensure_farmer_exists(self, farmer_id: str, language: str):
        """Ensure farmer exists in database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT id FROM farmers WHERE farmer_id = ?', (farmer_id,))
        if not cursor.fetchone():
            cursor.execute('''
                INSERT INTO farmers (farmer_id, name, location, language, join_date)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                farmer_id,
                f'Farmer_{farmer_id[-4:]}',
                'Unknown Location',
                language,
                datetime.now().isoformat()
            ))
        
        conn.commit()
        conn.close()
    
    def get_farmer_stats(self, farmer_id: str) -> Dict[str, Any]:
        """Get farmer statistics"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get message count
            cursor.execute('SELECT COUNT(*) FROM messages WHERE farmer_id = ?', (farmer_id,))
            message_count = cursor.fetchone()[0]
            
            # Get total likes
            cursor.execute('SELECT SUM(likes) FROM messages WHERE farmer_id = ?', (farmer_id,))
            total_likes = cursor.fetchone()[0] or 0
            
            # Get reply count
            cursor.execute('SELECT COUNT(*) FROM replies WHERE farmer_id = ?', (farmer_id,))
            reply_count = cursor.fetchone()[0]
            
            # Get reputation score
            cursor.execute('SELECT reputation_score FROM farmers WHERE farmer_id = ?', (farmer_id,))
            reputation = cursor.fetchone()[0] or 0
            
            conn.close()
            
            return {
                'message_count': message_count,
                'total_likes': total_likes,
                'reply_count': reply_count,
                'reputation_score': reputation,
                'engagement_rate': round((total_likes / max(message_count, 1)) * 100, 1)
            }
            
        except Exception as e:
            print(f"Farmer stats error: {e}")
            return {
                'message_count': 0,
                'total_likes': 0,
                'reply_count': 0,
                'reputation_score': 0,
                'engagement_rate': 0
            } 