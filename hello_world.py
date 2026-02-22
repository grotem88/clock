from datetime import datetime

def main():
    # Get current date and time
    now = datetime.now()
    
    # Format the date and time
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    
    # Print the messages
    print("שלום עולם")
    print("התאריך והשעה הנוכחיים:", formatted_time)

if __name__ == "__main__":
    main()
