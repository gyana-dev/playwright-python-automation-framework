import os
from datetime import datetime

def take_screenshot(page):

    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    page.screenshot(
        path=f"screenshots/{timestamp}.png"
    )