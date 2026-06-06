import unittest
import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

# pylint: disable=import-error,wrong-import-position
from lru_cache import LRUCache

class TestLRUCache(unittest.TestCase):
    
    def test_basic_insertion(self):
        """Test 1: Basic insertion using put()"""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        
        self.assertEqual(cache.get(1), 10)
        self.assertEqual(cache.get(2), 20)
    
    def test_basic_retrieval(self):
        """Test 2: Basic retrieval using get()"""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        
        self.assertEqual(cache.get(1), 10)
        self.assertEqual(cache.get(2), 20)
        self.assertEqual(cache.get(3), -1)  # Key doesn't exist
    
    def test_eviction_capacity_exceeded(self):
        """Test 3: Eviction works when capacity is exceeded"""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)  # This should evict key 1 (least recently used)
        
        self.assertEqual(cache.get(1), -1)  # Key 1 was evicted
        self.assertEqual(cache.get(2), 20)
        self.assertEqual(cache.get(3), 30)
    
    def test_update_existing_key(self):
        """Test 4: Update existing key using put()"""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(1, 100)  # Update key 1
        
        self.assertEqual(cache.get(1), 100)
        self.assertEqual(cache.get(2), 20)
    
    def test_recently_used_logic(self):
        """Test 5: Recently used logic works correctly"""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.get(1)  # Access key 1, making it most recently used
        cache.put(3, 30)  # This should evict key 2 (least recently used)
        
        self.assertEqual(cache.get(1), 10)  # Key 1 still exists
        self.assertEqual(cache.get(2), -1)  # Key 2 was evicted
        self.assertEqual(cache.get(3), 30)
    
    def test_capacity_one(self):
        """Cache with capacity 1."""
        cache = LRUCache(1)
        cache.put(1, 10)
        cache.put(2, 20)
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(2), 20)
    
    def test_update_marks_recently_used(self):
        """Updating an existing key should mark it as recently used."""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(1, 100)
        cache.put(3, 30)
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(1), 100)

if __name__ == '__main__':
    unittest.main()
