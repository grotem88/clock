from datetime import datetime
from bidi.algorithm import get_display

# ANSI escape codes for terminal colors
COLORS = {
    'אדום': '\033[91m',
    'ירוק': '\033[92m',
    'כחול': '\033[94m',
    'red': '\033[91m',
    'green': '\033[92m',
    'blue': '\033[94m'
}
RESET = '\033[0m'

def main():
    # Ask the user for a color. We use get_display to fix RTL text.
    prompt = get_display("בחר צבע לאישור (אדום, ירוק, או כחול):")
    print(prompt)
    choice = input("> ").strip().lower()
    
    # Check if the chosen color is available
    if choice in COLORS:
        color_code = COLORS[choice]
    else:
        error_msg = get_display("צבע לא חוקי. אשתמש בצבע רגיל כברירת מחדל.")
        print(error_msg)
        color_code = ''
        
    # Get the current time
    now = datetime.now()
    formatted_time = now.strftime("%H:%M:%S")
    
    # Print the time in the chosen color
    # get_display correctly orders the entire right-to-left string
    output_msg = get_display(f"השעה היא עכשיו: {formatted_time}")
    print(f"{color_code}{output_msg}{RESET}")

if __name__ == "__main__":
    main()
