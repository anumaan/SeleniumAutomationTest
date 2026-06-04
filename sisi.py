from selenium import webdriver
browser = webdriver.Chrome()
print("Opening browser...")
browser.get("https://www.codechef.com/login")
print("Browser opened successfully!")
username_field = browser.find_element_by_id("edit-name")
username_field.send_keys("anumaan1903")
password_field = browser.find_element_by_id("edit-pass")
from getpass import getpass
password = getpass("Enter your password: ")
password_field.send_keys(password)
browser.find_element_by_id("edit-submit").click()
print("Logged in successfully!")
browser.get("https://www.codechef.com/contests")
print("Navigating to contests page...")
contest_links = browser.find_elements_by_css_selector("a.contest-link")
print("Available contests:")
with open("contests.txt", "w") as file:
    for link in contest_links:
        contest_name = link.text
        contest_url = link.get_attribute("href")
        print(f"{contest_name}: {contest_url}")
        file.write(f"{contest_name}: {contest_url}\n")
print("Contest information saved to contests.txt")
with open("x.cpp", "w") as file:
    file.write("// Your C++ solution template goes here\n") 
    
print("Template C++ code saved to x.cpp")
#upload a solution file
solution_file_path = input("Enter the path of your solution file (e.g., x.cpp): ")
browser.get("https://www.codechef.com/submit")
print("Navigating to submission page...")
file_input = browser.find_element_by_id("edit-file")
file_input.send_keys(solution_file_path)
print("Solution file uploaded successfully!")
browser.find_element_by_id("edit-submit").click()
print("Solution submitted successfully!")
browser.quit()
print("Browser closed.")