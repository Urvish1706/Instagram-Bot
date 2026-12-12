import schedule

def schedule_post(post_time, callback):
    schedule.every().day.at(post_time).do(callback)

def run_pending():
    schedule.run_pending()

def clear_schedule():
    schedule.clear()