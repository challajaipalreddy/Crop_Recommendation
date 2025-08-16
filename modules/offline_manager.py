"""
Offline Manager Module
=====================

Handles offline functionality:
- Local data storage
- Offline form submission
- Data synchronization
- Conflict resolution
- Progress tracking
"""

import json
import sqlite3
import os
from typing import Dict, List, Any
from datetime import datetime, timedelta
import hashlib

class OfflineManager:
    def __init__(self):
        self.db_path = 'offline_data.db'
        self.init_database()
        
        # Sync status
        self.sync_status = {
            'last_sync': None,
            'pending_items': 0,
            'sync_in_progress': False
        }
    
    def init_database(self):
        """Initialize SQLite database for offline storage"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Create tables
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS offline_submissions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    submission_id TEXT UNIQUE,
                    data TEXT,
                    timestamp TEXT,
                    sync_status TEXT DEFAULT 'pending',
                    retry_count INTEGER DEFAULT 0
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS offline_cache (
                    key TEXT PRIMARY KEY,
                    value TEXT,
                    timestamp TEXT,
                    expiry TEXT
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS sync_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    action TEXT,
                    details TEXT,
                    timestamp TEXT,
                    status TEXT
                )
            ''')
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"Database initialization error: {e}")
    
    def store_offline_submission(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Store form submission for offline processing"""
        try:
            submission_id = self._generate_submission_id(data)
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Check if submission already exists
            cursor.execute('SELECT id FROM offline_submissions WHERE submission_id = ?', (submission_id,))
            existing = cursor.fetchone()
            
            if existing:
                return {
                    'success': False,
                    'message': 'Submission already exists',
                    'submission_id': submission_id
                }
            
            # Store submission
            cursor.execute('''
                INSERT INTO offline_submissions (submission_id, data, timestamp, sync_status)
                VALUES (?, ?, ?, ?)
            ''', (
                submission_id,
                json.dumps(data),
                datetime.now().isoformat(),
                'pending'
            ))
            
            conn.commit()
            conn.close()
            
            return {
                'success': True,
                'message': 'Submission stored offline',
                'submission_id': submission_id
            }
            
        except Exception as e:
            print(f"Offline storage error: {e}")
            return {
                'success': False,
                'message': f'Storage failed: {str(e)}'
            }
    
    def sync_data(self, offline_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Sync offline data to server"""
        try:
            self.sync_status['sync_in_progress'] = True
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get pending submissions
            cursor.execute('''
                SELECT submission_id, data, retry_count 
                FROM offline_submissions 
                WHERE sync_status = 'pending'
            ''')
            
            pending_submissions = cursor.fetchall()
            
            synced_count = 0
            failed_count = 0
            
            for submission_id, data_json, retry_count in pending_submissions:
                try:
                    data = json.loads(data_json)
                    
                    # Simulate server sync (replace with actual API call)
                    sync_success = self._sync_to_server(data)
                    
                    if sync_success:
                        # Mark as synced
                        cursor.execute('''
                            UPDATE offline_submissions 
                            SET sync_status = 'synced' 
                            WHERE submission_id = ?
                        ''', (submission_id,))
                        
                        synced_count += 1
                        
                        # Log successful sync
                        self._log_sync_action('sync_success', submission_id)
                        
                    else:
                        # Increment retry count
                        new_retry_count = retry_count + 1
                        if new_retry_count >= 3:
                            cursor.execute('''
                                UPDATE offline_submissions 
                                SET sync_status = 'failed', retry_count = ?
                                WHERE submission_id = ?
                            ''', (new_retry_count, submission_id))
                        else:
                            cursor.execute('''
                                UPDATE offline_submissions 
                                SET retry_count = ?
                                WHERE submission_id = ?
                            ''', (new_retry_count, submission_id))
                        
                        failed_count += 1
                        
                except Exception as e:
                    print(f"Sync error for {submission_id}: {e}")
                    failed_count += 1
            
            conn.commit()
            conn.close()
            
            # Update sync status
            self.sync_status['last_sync'] = datetime.now().isoformat()
            self.sync_status['sync_in_progress'] = False
            self.sync_status['pending_items'] = self._get_pending_count()
            
            return {
                'success': True,
                'synced_count': synced_count,
                'failed_count': failed_count,
                'total_processed': synced_count + failed_count
            }
            
        except Exception as e:
            print(f"Sync process error: {e}")
            self.sync_status['sync_in_progress'] = False
            
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_offline_status(self) -> Dict[str, Any]:
        """Get current offline status"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get pending count
            cursor.execute('SELECT COUNT(*) FROM offline_submissions WHERE sync_status = "pending"')
            pending_count = cursor.fetchone()[0]
            
            # Get failed count
            cursor.execute('SELECT COUNT(*) FROM offline_submissions WHERE sync_status = "failed"')
            failed_count = cursor.fetchone()[0]
            
            # Get last sync time
            cursor.execute('SELECT timestamp FROM sync_log WHERE action = "sync_success" ORDER BY timestamp DESC LIMIT 1')
            last_sync_result = cursor.fetchone()
            last_sync = last_sync_result[0] if last_sync_result else None
            
            conn.close()
            
            return {
                'pending_submissions': pending_count,
                'failed_submissions': failed_count,
                'last_sync': last_sync,
                'sync_in_progress': self.sync_status['sync_in_progress'],
                'storage_available': True
            }
            
        except Exception as e:
            print(f"Status check error: {e}")
            return {
                'pending_submissions': 0,
                'failed_submissions': 0,
                'last_sync': None,
                'sync_in_progress': False,
                'storage_available': False
            }
    
    def cache_data(self, key: str, value: Any, expiry_hours: int = 24) -> bool:
        """Cache data for offline access"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            expiry_time = datetime.now() + timedelta(hours=expiry_hours)
            
            cursor.execute('''
                INSERT OR REPLACE INTO offline_cache (key, value, timestamp, expiry)
                VALUES (?, ?, ?, ?)
            ''', (
                key,
                json.dumps(value),
                datetime.now().isoformat(),
                expiry_time.isoformat()
            ))
            
            conn.commit()
            conn.close()
            
            return True
            
        except Exception as e:
            print(f"Cache error: {e}")
            return False
    
    def get_cached_data(self, key: str) -> Any:
        """Get cached data"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT value, expiry FROM offline_cache 
                WHERE key = ?
            ''', (key,))
            
            result = cursor.fetchone()
            conn.close()
            
            if result:
                value_json, expiry_str = result
                expiry_time = datetime.fromisoformat(expiry_str)
                
                if datetime.now() < expiry_time:
                    return json.loads(value_json)
                else:
                    # Remove expired cache
                    self._remove_expired_cache()
            
            return None
            
        except Exception as e:
            print(f"Cache retrieval error: {e}")
            return None
    
    def clear_offline_data(self) -> Dict[str, Any]:
        """Clear all offline data"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Clear all tables
            cursor.execute('DELETE FROM offline_submissions')
            cursor.execute('DELETE FROM offline_cache')
            cursor.execute('DELETE FROM sync_log')
            
            conn.commit()
            conn.close()
            
            return {
                'success': True,
                'message': 'All offline data cleared'
            }
            
        except Exception as e:
            print(f"Clear data error: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _generate_submission_id(self, data: Dict[str, Any]) -> str:
        """Generate unique submission ID"""
        data_str = json.dumps(data, sort_keys=True)
        return hashlib.md5(data_str.encode()).hexdigest()
    
    def _sync_to_server(self, data: Dict[str, Any]) -> bool:
        """Simulate server sync (replace with actual API call)"""
        # Simulate network delay and potential failure
        import random
        import time
        
        time.sleep(0.1)  # Simulate network delay
        
        # 90% success rate for demo
        return random.random() > 0.1
    
    def _log_sync_action(self, action: str, details: str):
        """Log sync actions"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO sync_log (action, details, timestamp, status)
                VALUES (?, ?, ?, ?)
            ''', (
                action,
                details,
                datetime.now().isoformat(),
                'success'
            ))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"Log error: {e}")
    
    def _get_pending_count(self) -> int:
        """Get count of pending submissions"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT COUNT(*) FROM offline_submissions WHERE sync_status = "pending"')
            count = cursor.fetchone()[0]
            
            conn.close()
            return count
            
        except Exception as e:
            print(f"Pending count error: {e}")
            return 0
    
    def _remove_expired_cache(self):
        """Remove expired cache entries"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM offline_cache WHERE expiry < ?', (datetime.now().isoformat(),))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"Cache cleanup error: {e}")
    
    def get_storage_info(self) -> Dict[str, Any]:
        """Get storage information"""
        try:
            db_size = os.path.getsize(self.db_path) if os.path.exists(self.db_path) else 0
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT COUNT(*) FROM offline_submissions')
            submissions_count = cursor.fetchone()[0]
            
            cursor.execute('SELECT COUNT(*) FROM offline_cache')
            cache_count = cursor.fetchone()[0]
            
            conn.close()
            
            return {
                'database_size_bytes': db_size,
                'database_size_mb': round(db_size / (1024 * 1024), 2),
                'submissions_count': submissions_count,
                'cache_entries': cache_count,
                'storage_available': True
            }
            
        except Exception as e:
            print(f"Storage info error: {e}")
            return {
                'database_size_bytes': 0,
                'database_size_mb': 0,
                'submissions_count': 0,
                'cache_entries': 0,
                'storage_available': False
            } 