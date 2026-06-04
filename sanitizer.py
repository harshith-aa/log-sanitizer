import re

# ANSI Escape Terminal Colors for Highlighting
RED_BG = "\033[41m\033[37m"  # Red Background, White Text
GREEN = "\033[32m"            # Green Text
RESET = "\033[0m"             # Reset Formatting

# Universal Privacy Regular Expression Patterns
EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
PHONE_PATTERN = r'\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'
IP_PATTERN = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'

def highlight_and_scrub(raw_text):
    """Scans text, highlights sensitive items in red blocks, and scrubs them."""
    processed = raw_text
    
    # Replace Emails with a highly visible highlighted mask
    processed = re.sub(EMAIL_PATTERN, f"{RED_BG}[SENSITIVE DATA: EMAIL]{RESET}", processed)
    
    # Replace Phone Numbers
    processed = re.sub(PHONE_PATTERN, f"{RED_BG}[SENSITIVE DATA: PHONE]{RESET}", processed)
    
    # Replace IP Addresses
    processed = re.sub(IP_PATTERN, f"{RED_BG}[SENSITIVE DATA: IP]{RESET}", processed)
    
    return processed

def main():
    print(f"\n--- 🛡️ {GREEN}Universal Personal Privacy Scrub Engine{RESET} ---")
    print("Paste any document text below. Press Enter, then press Ctrl+D (or Ctrl+Z on Windows) to analyze:\n")
    
    # Accept multi-line copy-pasted text from any user input dynamically
    try:
        user_lines = []
        while True:
            line = input()
            user_lines.append(line)
    except EOFError:
        raw_document = "\n".join(user_lines)
    
    if not raw_document.strip():
        # Fallback sample doc if the user just presses Enter immediately
        raw_document = """
        Hello, my name is John. You can contact me at my personal email john.doe@gmail.com 
        or call my mobile phone at 555-867-5309. My home router login portal configuration 
        defaults to 192.168.1.1 for remote troubleshooting access. Please keep this private!
        """
        print("\n[!] No text pasted. Running default privacy demo profile...")

    print(f"\n{GREEN}=== SCANNED ANALYSIS RESULTS ==={RESET}")
    print("-" * 75)
    
    clean_document = highlight_and_scrub(raw_document)
    
    print(clean_document)
    print("-" * 75)
    print(f"Analysis Complete. All flagged fields matching sensitive records have been color-masked.\n")

if __name__ == "__main__":
    main()
