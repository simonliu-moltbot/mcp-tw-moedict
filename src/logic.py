import httpx
import json
import urllib.parse
from typing import Optional, Dict, Any

BASE_URL = "https://www.moedict.tw/a/"

def fetch_definition(word: str) -> Optional[Dict[str, Any]]:
    """
    Fetch the definition of a word from Moedict (Mandarin).
    """
    encoded_word = urllib.parse.quote(word)
    url = f"{BASE_URL}{encoded_word}.json"
    
    try:
        with httpx.Client(timeout=10.0) as client:
            response = client.get(url)
            if response.status_code == 404:
                return None
            response.raise_for_status()
            return response.json()
    except Exception as e:
        # In logic.py we might just raise or return None.
        # But for MCP, it's better to return the error structure or let server handle.
        # Here we'll return None and let caller handle "Not Found" vs "Error"
        print(f"Error fetching definition for {word}: {e}")
        return None

def process_definition(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Clean up the raw Moedict response for easier consumption.
    """
    if not data:
        return {}
    
    # Extract key info
    raw_word = data.get("t", "")
    clean_word = raw_word.replace("`", "").replace("~", "")
    
    result = {
        "word": clean_word,
        "pinyin": "",
        "bopomofo": "",
        "definitions": [],
        "translations": data.get("translation", {})
    }
    
    # Moedict structure is a bit complex. 'h' is a list of heteronyms (pronunciations).
    heteronyms = data.get("h", [])
    if heteronyms:
        # Take the first one for main display, but maybe list all?
        first = heteronyms[0]
        result["bopomofo"] = first.get("b", "")
        result["pinyin"] = first.get("p", "")
        
        # Definitions are in 'd' inside 'h'
        for het in heteronyms:
            defs = het.get("d", [])
            for d in defs:
                def_text = d.get("f", "")
                # Remove special formatting chars like `~`
                def_text = def_text.replace("`", "").replace("~", "")
                
                def_item = {
                    "text": def_text,
                    "type": d.get("type", ""), # e.g. noun, verb (if available, often not explicitly 'type' key)
                    "example": []
                }
                
                # Examples are in 'e'
                examples = d.get("e", [])
                for ex in examples:
                    ex_text = ex.replace("`", "").replace("~", "")
                    def_item["example"].append(ex_text)
                    
                result["definitions"].append(def_item)
                
    return result
