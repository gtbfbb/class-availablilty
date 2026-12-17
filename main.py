from playwright.sync_api import sync_playwright
import re
import json
import smtplib
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


folder_path = Path("class data")

class_profiles = {
    "subject": ["EEE"],
    "catalog_number": [202],
    "term": 2271,
    "class_number": [15780]
}

user_profiles = {
    "user": ["gene"],
    "email": ["geneabeany@gmail.com"],
    "classes":  [[15780]]
}



def get_open_seats(count: int):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(f"https://catalog.apps.asu.edu/catalog/classes/classlist?campusOrOnlineSelection=A&honors=F&keywords={class_profiles["class_number"][count]}&promod=F&searchType=all&term={class_profiles["term"]}")
        page.wait_for_load_state("networkidle")
        seats = int(re.search(r'\d+', page.inner_text(f"#class-results > div > div.focus.class-accordion.odd > div.class-results-cell.seats > div")).group())
        browser.close()
    return seats


def check():
    cp = class_profiles
    up = user_profiles
    noclasses = len(cp["subject"])

    for i in range(noclasses):
        current_seats = get_open_seats(i)
        if current_seats > 0:
            message = f"Class {cp['subject'][i]} {cp['catalog_number'][i]} has {current_seats} open seats!"
            send_email(message, up["user"][0])
        else:
            print(f"Class {cp['subject'][i]} {cp['catalog_number'][i]} has no open seats.")
            

        

def send_email(message: str, user: str):
    up = user_profiles
    user_pos = up["user"].index(user)

    sender_email = "geneabeany@gmail.com"
    receiver_email = up["email"][user_pos]
    password = "lyiq qqjw exgxm ukkt" 

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = ""

    body = message
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, msg.as_string())



check()