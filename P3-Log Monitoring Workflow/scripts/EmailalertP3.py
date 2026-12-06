import smtplib   #Provides functions to send emails using the Simple Mail Transfer Protocol (SMTP)
from email.mime.text import MIMEText  #Used to construct the email message with text and multipart (e.g., attachments).
from email.mime.multipart import MIMEMultipart 
import re # Imports regular expressions library
from collections import Counter #For Counting Hashable objects
#Configuration
log_entry ="../logs/New_leaf.txt" #path to the log file
THRESHOLD = 10 #The number of failed attempts at which to trigger an email alert.
EMAIL = "manager@example.com" #The recipient’s email address for the alert
SUBJECT = "Alert: Failed login Attempts Exceeded"
BODY = "The number of failed login attempts has exceeded the threshold" #The subject and body of the alert email.
def parse_log(original_file_path):  #Reads the log file and returns its contents as a list of lines
    with open(original_file_path , 'r') as file:
        log_entry1 = file.readlines()
    return log_entry1
def extract_and_count_failed(log_entry1): #Extracts lines with failed login attempts based on HTTP status codes 401 and 403 and counts them.
    failed_attempts =[]
    status_pattern = re.compile(r'(401|403)') #Compiles a regular expression to match lines containing either 401 or 403
    for entry in log_entry1:
        status_match = status_pattern.search(entry) # Searches each log entry for the status code.
        if status_match:
            failed_attempts.append(entry)
    return len(failed_attempts) #Returns the count of failed attempts
def send_email_alert(subject,body,to_email):
    from_email ="your-email@example.com"  #Credentials for sending the email
    from_password = "your-email-password"

    msg = MIMEMultipart()  # Creates a multipart email message.
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body,'plain')) #Attaches the email body
    try:
        server =smtplib.SMTP('smtp.gmail.com',587) #Connects to Gmail's SMTP server
        server.starttls() #Starts TLS encryption for the connection
        server.login(from_email, from_password) #Logs in to the SMTP server
        text = msg.as_string()
        server.sendmail(from_email,to_email,text) # Sends the email
        server.quit()
        print("Alert email sent successfully.")
    except Exception as e:                      #Catches and prints errors if sending fails
        print(f"Failed to send email: {e}")

log_entry1 = parse_log(log_entry)

failed_attempts_count = extract_and_count_failed(log_entry1) #Counts failed login attempts
print(f"Number of failed login attempts:{failed_attempts_count}") #Prints the count

if failed_attempts_count > THRESHOLD:
    print("Threshold exceeded.Sending alert email.") #If the count exceeds the threshold, an alert email is sent or no email is sent
    send_email_alert(SUBJECT, BODY, EMAIL)
else:
    print("Threshold not exceeded.No email sent.")