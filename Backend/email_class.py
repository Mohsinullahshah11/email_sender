import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart



class Email:
    def __init__(self,subject,body):
        self.subject = subject
        self.body = body

    def sendEmail(self,email):
        MAIL_MAILER = 'smtp'
        MAIL_HOST = 'smtp.gmail.com'
        MAIL_PORT = 587
        MAIL_USERNAME = 'mubashirrafiqswati@gmail.com'
        MAIL_PASSWORD = 'fhlp syif tldr knaq' 
        MAIL_ENCRYPTION = 'tls'

        # Email details
        from_email = MAIL_USERNAME
        to_email = email
        subject = self.subject
        body = self.body

        # Create the email message
        msg = MIMEMultipart()
        msg['From'] = from_email
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        # Send the email
        try:
            server = smtplib.SMTP(MAIL_HOST, MAIL_PORT)
            server.starttls()  # Secure the connection
            server.login(MAIL_USERNAME, MAIL_PASSWORD)
            server.send_message(msg)
            print("Email sent successfully.")
        except Exception as e:
            print("Failed to send email:", e)
        finally:
            server.quit()
    
    def bulkSender(self,emails):
        for email in emails:
            self.sendEmail(email)