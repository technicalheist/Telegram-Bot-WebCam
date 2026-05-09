from lib.message import send_file, send_text, send_image
from lib.webcam_capture import capture_photo
from lib.helper import delete_file
from lib.screenshot import left_screen_shot, right_screen_shot, main_screen_shot
import asyncio
import os


def main():
    group_id = os.environ.get("TELEGRAM_GROUP_ID", "-100XXXXXXXXXX")
    photo = left_screen_shot()
    asyncio.run(send_image(photo, "New Login", group_id))
    delete_file(photo)
    
    photo = main_screen_shot()
    asyncio.run(send_image(photo, "New Login", group_id))
    delete_file(photo)
    
    photo = right_screen_shot()
    asyncio.run(send_image(photo, "New Login", group_id))
    delete_file(photo)
    
    
if __name__ == "__main__":
    main()