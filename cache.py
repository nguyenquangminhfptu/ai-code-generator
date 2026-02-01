"""
Response caching module for AI agent.
Caches LLM responses to avoid repeated expensive API calls.
"""

import os
import json
import hashlib
from pathlib import Path

class ResponseCache:
    def __init__(self, cache_dir=".agent_cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(exist_ok=True)
    
    def _get_cache_key(self, request_data: str) -> str:
        """Generate cache key from request data."""
        return hashlib.md5(request_data.encode()).hexdigest()
    
    def get(self, request_data: str) -> str:
        """Get cached response if exists."""
        cache_key = self._get_cache_key(request_data)
        cache_file = self.cache_dir / f"{cache_key}.json"
        
        if cache_file.exists():
            try:
                with open(cache_file, 'r') as f:
                    data = json.load(f)
                    return data.get('response')
            except Exception:
                return None
        
        return None
    
    def set(self, request_data: str, response: str):
        """Save response to cache."""
        cache_key = self._get_cache_key(request_data)
        cache_file = self.cache_dir / f"{cache_key}.json"
        
        try:
            with open(cache_file, 'w') as f:
                json.dump({
                    'request': request_data[:200],  # Store snippet for debugging
                    'response': response
                }, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not cache response: {e}")
    
    def clear(self):
        """Clear all cached responses."""
        for cache_file in self.cache_dir.glob("*.json"):
            cache_file.unlink()
        print("✅ Cache cleared")
