import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))
import logic
import json

def test():
    word = "電腦"
    print(f"Fetching {word}...")
    data = logic.fetch_definition(word)
    if not data:
        print("Failed to fetch.")
        return
    
    processed = logic.process_definition(data)
    print(json.dumps(processed, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    test()
