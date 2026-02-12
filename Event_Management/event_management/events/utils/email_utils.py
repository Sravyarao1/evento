# utils/email_utils.py
import smtplib

def send_email(to_email, subject, message):
    try:
        # Email sending logic using smtplib
        server = smtplib.SMTP('smtp.example.com', 587)
        server.starttls()
        server.login('username', 'password')
        server.sendmail('from@example.com', to_email, f'Subject: {subject}\n\n{message}')
        server.quit()
    except Exception as e:
        # Handle any exceptions that may occur
        print(f"Error sending email: {e}")