sisi.py - CodeChef Selenium automation

Overview
- Logs into CodeChef using Selenium (Google Chrome).
- Opens the CodeChef contests page and saves discovered contest links to contests.txt.
- Writes a C++ template into x.cpp.
- Prompts you to enter the local path to your solution file, uploads it on CodeChef’s submit page, and submits.

What this script does (flow)
1) Launches Chrome via Selenium.
2) Navigates to: https://www.codechef.com/login
3) Fills username field with: anumaan1903
4) Prompts for your password (via getpass).
5) Clicks the login submit button.
6) Navigates to: https://www.codechef.com/contests
7) Collects links matching selector: a.contest-link
8) Saves results to: contests.txt (format: <contest_name>: <contest_url>)
9) Writes a placeholder C++ template to: x.cpp
10) Prompts for a local solution file path.
11) Navigates to: https://www.codechef.com/submit
12) Uploads the file (input id: edit-file) and clicks submit (id: edit-submit).
13) Closes the browser.

Requirements
- Python 3.x
- Google Chrome installed
- ChromeDriver compatible with your Chrome version
- Selenium
- packages from requirements.txt (install with pip)

Install dependencies
1) (Recommended) Create a virtual environment:
   python3 -m venv venv
   source venv/bin/activate

2) Install requirements:
   pip install -r requirements.txt

ChromeDriver setup
- Ensure ChromeDriver is installed and available on your PATH, OR configure Selenium to use the correct driver.
- The script uses: webdriver.Chrome() (no explicit driver path is provided).

Run
From the project folder (/Users/manvendrarai/codinganumaan):
- python sisi.py

During execution
- You will be prompted to enter your CodeChef password.
- After x.cpp is written, you will be prompted:
  Enter the path of your solution file (e.g., x.cpp):
- Enter the full or relative path to your prepared solution file.

Outputs
- contests.txt: saved contest links discovered on the contests page.
- x.cpp: overwritten with a placeholder C++ template each run.

Important notes / limitations
- This script relies on CodeChef page element IDs/CSS selectors:
  - Login fields: edit-name, edit-pass
  - Login submit: edit-submit
  - Contest links: a.contest-link
  - Submit page file input: edit-file
  - Submit submit button: edit-submit
- If CodeChef updates their UI, element IDs/selectors may change and the script may fail.
- Do not hardcode passwords in code. This script uses getpass for interactive password entry, but the username is hardcoded.
- Ensure you are compliant with CodeChef automation policies/terms.

