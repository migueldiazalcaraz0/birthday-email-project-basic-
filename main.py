##################### Extra Hard Starting Project ######################
import smtplib
import datetime as dt
import random
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

### Email config ###
my_email = "daizmiguel76@gmail.com"
password = os.environ.get("password")
## --------------------------------------------------------------------------------------------------------------------- #

## Reading db ##
db = pd.read_csv("birthdays.csv")

## Use datetime to select month and today
month = dt.datetime.now().month
today = dt.datetime.now().day


### Main function ###
def check_send_bd():
    for index,row in db.iterrows():
        if row["month"] == month and row["day"] == today:
            email = random.choice(os.listdir("letter_templates"))
            final = os.path.join("letter_templates", email)
            with open(final,"r") as sad:
                sending_emails = sad.read()
                sending_emails = str(sending_emails.replace("[NAME]", row["name"]))
                sending_emails = str(sending_emails.replace("Angela", "Miguel Diaz"))

            print(row["name"])
## Send email stuff ####
            with smtplib.SMTP(host="smtp.gmail.com",port=587) as connection:
                connection.starttls()
                connection.login(user=my_email,password=password)
                connection.sendmail(my_email,to_addrs=row["email"],msg=sending_emails)
        else:
            print(f"Not his  birthday {row["name"]}")




check_send_bd()