import re

# ANSI Escape Terminal Colors for Highlighting
RED_BG = "\033[41m\033[37m"
GREEN = "\033[32m"
RESET = "\033[0m"

# Universal Privacy Regular Expression Patterns
EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
PHONE_PATTERN = r'\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'
IP_PATTERN = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'

def highlight_and_scrub(raw_text, mask_style="SENSITIVE", colorize=True):
    """Scans text, highlights or replaces sensitive items based on custom style choice."""
    processed = raw_text
    
    # Dynamic token generator based on user preference
    email_label = f"[{mask_style}: EMAIL]"
    phone_label = f"[{mask_style}: PHONE]"
    ip_label = f"[{mask_style}: IP]"
    
    email_mask = f"{RED_BG}{email_label}{RESET}" if colorize else email_label
    phone_mask = f"{RED_BG}{phone_label}{RESET}" if colorize else phone_label
    ip_mask = f"{RED_BG}{ip_label}{RESET}" if colorize else ip_label
    
    processed = re.sub(EMAIL_PATTERN, email_mask, processed)
    processed = re.sub(PHONE_PATTERN, phone_mask, processed)
    processed = re.sub(IP_PATTERN, ip_mask, processed)
    
    return processed

def main():
    print(f"\n--- 🛡️ {GREEN}Universal Personal Privacy Scrub Engine{RESET} ---")
    
    # Prompt user for a custom redaction style tag
    print(f"Configure Mask Label Style (e.g., REDACTED, HIDDEN, PRIVATE). Press Enter for default [SENSITIVE]:")
    custom_tag = input().strip().upper()
    if not custom_tag:
        custom_tag = "SENSITIVE"
        
    print("\nPaste any document text below. Press Enter, then press Ctrl+D to analyze:\n")
    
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

    print(f"\n{GREEN}=== SCANNED ANALYSIS RESULTS (Tag Style: {custom_tag}) ==={RESET}")
    print("-" * 75)
    
    clean_terminal = highlight_and_scrub(raw_document, mask_style=custom_tag, colorize=True)
    print(clean_terminal)
    print("-" * 75)
    
    clean_file_text = highlight_and_scrub(raw_document, mask_style=custom_tag, colorize=False)
    with open("clean_output.txt", "w") as f:
        f.write(clean_file_text)
        
    print(f"💾 {GREEN}Success!{RESET} Anonymized backup file saved safely to: clean_output.txt\n")

if __name__ == "__main__":
    main()
