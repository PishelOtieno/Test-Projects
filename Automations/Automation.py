import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

EMAIL = os.environ.get("SMTP_EMAIL", "#############")
PASSWORD = os.environ.get("SMTP_PASSWORD", "################")
TO_EMAIL = ["example@gmail.com"]
BCC_EMAIL = [] 

def send_email(email, to_email, bcc_email=None):
    with open(r"C:\Users\pishe\OneDrive\Pictures\Screenshots\shamiri_logo.png", "rb") as img_file:
        logo_data = img_file.read()

    all_recipients = to_email + (bcc_email if bcc_email else [])

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(email, PASSWORD)

        for recipient in all_recipients:
            msg = MIMEMultipart("related")
            msg["Subject"] = "📌 April Invoice Submission Reminder"
            msg["From"] = email
            msg["To"] = recipient 

            html = """
            <!DOCTYPE html>
            <html lang="en">
            <body style="font-family: Arial, sans-serif; background-color: #f4f6f8; padding: 20px;">
                <div style="max-width: 600px; margin: auto; background: #ffffff; padding: 30px; border-radius: 10px;">
                    
                    <p style="font-size: 16px;">Hi Team,</p>

                    <p style="font-size: 15px; color: #333;">
                        I hope you're doing well.
                    </p>

                    <p style="font-size: 15px; color: #333;">
                        Please submit your invoices for the month of 
                        <strong>April</strong> by 
                        <strong style="color:#d9534f;">April 28th</strong>.
                        As always, ensure you are invoicing the correct amount 
                        as per your individual contracts.
                    </p>

                    <p style="font-size: 15px; color: #333;">
                        Kindly continue using the 
                        <strong>eTIMS portal</strong> for your invoicing.
                    </p>

                    <p style="font-size: 15px; color: #333;">
                        A quick reminder that all invoices should be sent 
                        <strong>directly to me (not Harriet)</strong> 
                        to avoid any processing delays.
                    </p>

                    <p style="font-size: 15px; color: #333;">
                        Please reach out if you encounter any issues.
                    </p>

                    <p style="margin-top: 25px; font-size: 15px;">
                        Best,<br>
                        <strong>Pishel Odhiambo</strong>
                        <strong style="color:blue;"> | Finance</strong><br>
                    </p>

                    <hr style="margin: 30px 0; border: none; border-top: 1px solid #eee;">

                    <!-- Logo at bottom -->
                    <div style="text-align: center;">
                        <img src="cid:shamiri_logo" style="height: auto; width: 250px;">
                    </div>

                </div>
            </body>
            </html>
            """

            msg.attach(MIMEText(html, "html"))

            img = MIMEImage(logo_data)
            img.add_header("Content-ID", "<shamiri_logo>")
            img.add_header("Content-Disposition", "inline", filename="shamiri_logo.png")
            msg.attach(img)

            server.sendmail(email, [recipient], msg.as_string())
            print(f"Email sent to {recipient}")

send_email(EMAIL, TO_EMAIL, BCC_EMAIL)
print("All invoice reminders sent successfully!")