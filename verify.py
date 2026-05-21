from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
import os

options = Options()
options.add_argument("--headless")
options.add_argument("--window-size=1920,1080")
options.add_argument("--force-device-scale-factor=1")
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

driver = webdriver.Chrome(options=options)

try:
    file_path = os.path.abspath("student(3).html")
    driver.get(f"file:///{file_path}")
    time.sleep(1) # wait for font/initial render
    
    total_height = driver.execute_script("return document.body.scrollHeight;")
    viewport_height = driver.execute_script("return window.innerHeight;")
    max_scroll = total_height - viewport_height
    
    print(f"Total height: {total_height}px, Viewport height: {viewport_height}px, Max scroll: {max_scroll}px")
    
    scroll_points = {
        "00_start": 0.0,
        "15_rise": 0.15,
        "40_unscramble": 0.40,
        "75_group": 0.75,
        "100_end": 1.0
    }
    
    for label, pct in scroll_points.items():
        scroll_y = int(max_scroll * pct)
        driver.execute_script(f"window.scrollTo(0, {scroll_y});")
        time.sleep(0.5) # Wait for animation
        driver.save_screenshot(f"screenshot_{label}.png")
        print(f"Saved screenshot_{label}.png at {scroll_y}px ({int(pct*100)}%)")
        
finally:
    driver.quit()
