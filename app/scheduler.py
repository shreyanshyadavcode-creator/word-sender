from emailsender import send_email
from word_generator import word_generate
from apscheduler.schedulers.blocking import BlockingScheduler

scheduler = BlockingScheduler()

@scheduler.scheduled_job("cron", hour=9, minute=0)
def scheduled_job():
    word = word_generate()         # Step 1: get word
    result = send_email(word)      # Step 2: send it
    print(result)

print("⏰ Scheduler is running... Press Ctrl+C to stop.")
scheduler.start()