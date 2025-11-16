AUTOMATED FILE ORGANIZER - USER GUIDE

Thank you for using this automated file organizing tool.
This program sorts and structures files inside any folder you choose.
It is simple to use and requires no technical knowledge.

------------------------------------------------------------
WHAT THE SCRIPT DOES
------------------------------------------------------------

1. Organizes files by type:
   Images, Videos, PDFs, Documents, Code, Audio, Archives, Others.

2. Organizes each category by date:
   Files are placed in folders named by year-month (Example: 2024-01).

3. Detects duplicate files:
   Duplicate files are moved to a folder named "Duplicates".
   The script uses a secure hashing system to detect exact duplicates.

4. Prevents file overwriting:
   If two files have the same name, they are automatically renamed:
   file.jpg → file (1).jpg → file (2).jpg

5. Generates a full report:
   A .txt report is created showing how many files were moved,
   where they were moved, and all detected duplicates.
   The same information is also shown on screen.

------------------------------------------------------------
CHECK THE BEFORE / AFTER EXAMPLES IN THE FOLDER
------------------------------------------------------------

Before:
All files were mixed in the same folder.

After:
Files are sorted by type, grouped by date, and duplicates are separated.
Your folder becomes clean and easy to navigate.

------------------------------------------------------------
HOW TO USE THE PROGRAM
------------------------------------------------------------

You can run the tool in two ways:

1) Running the Python script with a folder path:
   python organizer.py "C:/Users/YourName/Downloads"

2) Running without arguments:
   python organizer.py
   The script will ask you to enter the folder path.

------------------------------------------------------------
OPTIONAL FEATURES
------------------------------------------------------------

Dry Run (Preview):
Shows what the script will do without making changes.
   python organizer.py /path --dry-run

Save a detailed log:
Creates a complete log file inside the target folder.
   python organizer.py /path --log

------------------------------------------------------------
NOTES
------------------------------------------------------------

- The script does not delete any of your files.
- All duplicates are moved to the "Duplicates" folder.
- Works on Windows, Mac, and Linux.
- You can run it on any folder you want, as many times as needed.

------------------------------------------------------------
REQUIREMENTS (PYTHON VERSION)
------------------------------------------------------------

- Python 3.8 or newer.
- The file "organizer.py".

To check Python version:
   python --version

No extra packages are required. Everything uses built-in libraries.

------------------------------------------------------------
SUPPORT
------------------------------------------------------------

If you need:
- A custom version of this script
- A version with a graphical interface (GUI)
- A version that works in real-time
- A Windows .exe version
Just contact me and I will upgrade it for you.

------------------------------------------------------------
THANK YOU
------------------------------------------------------------

Your folder is now fully organized and clean.
Feel free to reach out if you need improvements or new features.
