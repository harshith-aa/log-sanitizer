import re
import sys

# ANSI Escape Terminal Colors for Highlighting
RED_BG = "\033[41m\033[37m"
GREEN = "\033[32m"
RESET = "\033[0m"

# Universal Privacy Regular Expression Patterns
EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
PHONE_PATTERN = r'\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'
IP_PATTERN = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'

def highlight_and_scrub(raw_text, colorize=True):
    """Scans text, highlights or replaces sensitive items."""
    processed = raw_text
    
    email_mask = f"{RED_BG}[SENSITIVE DATA: EMAIL]{RESET}" if colorize else "[SENSITIVE DATA: EMAIL]"
    phone_mask = f"{RED_BG}[SENSITIVE DATA: PHONE]{RESET}" if colorize else "[SENSITIVE DATA: PHONE]"
    ip_mask = f"{RED_BG}[SENSITIVE DATA: IP]{RESET}" if colorize else "[SENSITIVE DATA: IP]"
    
    processed = re.sub(EMAIL_PATTERN, email_mask, processed)
    processed = re.sub(PHONE_PATTERN, phone_mask, processed)
    processed = re.sub(IP_PATTERN, ip_mask, processed)
    
    return processed

def main():
    print(f"\n--- 🛡️ {GREEN}Universal Personal Privacy Scrub Engine{RESET} ---")
    print("Paste any document text below. Press Enter, then press Ctrl+D to analyze:\n")
    
    try:
        user_lines = []
        while True:
            line = input()
            user_lines.append(line)
    except EOFError:
        raw_document = "\n".join(user_lines)
    
    if not raw_document.strip():
        raw_document = "Contact: john.doe@gmail.com or 555-867-5309 at IP 192.168.1.1"
        print("\n[!] Running default privacy demo profile...")

    print(f"\n{GREEN}=== SCANNED ANALYSIS RESULTS ==={RESET}")
    print("-" * 75)
    
    # 1. Generate colorized version for terminal display
    clean_terminal = highlight_and_scrub(raw_document, colorize=True)
    print(clean_terminal)
    print("-" * 75)
    
    # 2. Generate flat version and export it to a local text file
    clean_file_text = highlight_and_scrub(raw_document, colorize=False)
    with open("clean_output.txt", "w") as f:
        f.write(clean_file_text)
        
    print(f"💾 {GREEN}Success!{RESET} Anonymized backup file saved safely to: clean_output.txt\n")

if __name__ == "__main__":
    main()
