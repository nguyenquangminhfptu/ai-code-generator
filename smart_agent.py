#!/usr/bin/env python3
"""
AI Code Generation Agent - Minimal Portable Version
"""

import os
import sys
import argparse
from pathlib import Path
from dotenv import load_dotenv

from repo_scan import scan_repo
from llm_client import chat
from output_parser import parse_llm_output, validate_parsed_output, ParseError
from file_generator import write_files, FileGenerationError
from cache import ResponseCache
from accurate_scanner import format_project_summary

load_dotenv()

class SmartAgent:
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        self.conversation_history = []
        self.cache = ResponseCache()
        
        print("=" * 50)
        print("🤖 AI Project Assistant")
        print("=" * 50)
        print("\n💬 Commands: analyze project | create [entity] | /help | /exit\n")
    
    def run(self):
        while True:
            try:
                user_input = input("You: ").strip()
                if not user_input:
                    continue
                
                if user_input.startswith("/"):
                    if not self.handle_command(user_input):
                        break
                    continue
                
                print("\n🤖 Assistant:")
                response = self.process_request(user_input)
                print(response)
                print()
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
    
    def handle_command(self, cmd: str) -> bool:
        if cmd == "/exit":
            print("👋 Goodbye!")
            return False
        elif cmd == "/clear":
            self.conversation_history = []
            print("✅ Cleared")
        elif cmd == "/clearcache":
            self.cache.clear()
        elif cmd == "/help":
            print("\nCommands:")
            print("  analyze project - Show structure")
            print("  create User entity - Generate code")
            print("  /clearcache - Clear cache")
            print("  /exit - Exit")
        else:
            print(f"❌ Unknown: {cmd}")
        return True
    
    def process_request(self, text: str) -> str:
        text_lower = text.lower()
        
        # Route by intent
        if 'analyze' in text_lower or 'scan' in text_lower:
            return format_project_summary()
        elif any(w in text_lower for w in ['create', 'generate', 'tạo']):
            return self.generate_code(text)
        else:
            return self.chat(text)
    
    def generate_code(self, request: str) -> str:
        print("🔧 Generating...")
        
        prompt_file = Path(__file__).parent / "prompts" / "code_generation_prompt.txt"
        system = prompt_file.read_text() if prompt_file.exists() else "Generate Spring MVC code."
        
        context = scan_repo("..")[:10000]
        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": f"Context:\n{context}\n\nRequest: {request}"}
        ]
        
        try:
            response = chat(self.api_key, self.model, messages)
            files = parse_llm_output(response)
            
            if not validate_parsed_output(files):
                return "❌ Invalid output"
            
            results = write_files(files)
            return f"✅ Created {len(results['created'])} files"
            
        except Exception as e:
            return f"❌ Error: {e}"
    
    def chat(self, question: str) -> str:
        # Check cache
        cache_key = f"q:{question}"
        if cached := self.cache.get(cache_key):
            return cached
        
        # Build context
        summary = format_project_summary()
        messages = [
            {"role": "system", "content": f"Spring MVC assistant.\n\n{summary}"},
            {"role": "user", "content": question}
        ]
        
        response = chat(self.api_key, self.model, messages)
        self.cache.set(cache_key, response)
        return response


def main():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("❌ Set GOOGLE_API_KEY in .env file")
        print("   Get key: https://aistudio.google.com/apikey")
        sys.exit(1)
    
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    SmartAgent(api_key, model).run()


if __name__ == "__main__":
    main()
