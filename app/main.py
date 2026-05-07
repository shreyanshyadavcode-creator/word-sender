# main.py
from word_generator import word_generate
from emailsender import send_email

word = word_generate()
result = send_email(email_body=word)
print(result)