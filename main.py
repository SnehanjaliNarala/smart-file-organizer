from organizer import organize_files

def main():
    print("📂 Smart File Organizer")
    path = input("Enter folder path: ").strip()

    organize_files(path)

if __name__ == "__main__":
    main()