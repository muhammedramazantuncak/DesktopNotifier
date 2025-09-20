import time
from plyer import notification


title1 = input("Enter the title: ")
message1 = input("Enter the message: ")
app_icon1 = input("Enter your icon path: ")

if __name__ == '__main__':
    notification.notify(
        title = title1,
        message = message1,
        app_icon = app_icon1,
    )
time.sleep(7)