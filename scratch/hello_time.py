import datetime

def main():
    print("שלום עולם")
    now = datetime.datetime.now()
    print(f"התאריך והשעה הנוכחיים: {now.strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()
