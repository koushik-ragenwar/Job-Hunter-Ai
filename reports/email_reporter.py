import smtplib
from email.mime.text import MIMEText


def send_email_report():

    sender_email = "your_email@gmail.com"
    receiver_email = "your_email@gmail.com"
    password = "your_app_password"

    subject = "Daily Job Report – 12 New SDET Jobs Found"

    body = """
Jobs Found Today: 12
Already Applied: 4

Top Companies:
Amazon
Razorpay
Flipkart
Microsoft
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)

        server.sendmail(sender_email, receiver_email, msg.as_string())

        server.quit()

        print("Email report sent successfully!")

    except Exception as e:
        print("Error sending email:", e)


if __name__ == "__main__":
    send_email_report()