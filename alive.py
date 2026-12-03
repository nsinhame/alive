import time
from playwright.sync_api import sync_playwright

urls = [
    "https://pdtest.streamlit.app/",
    "https://tgbotapi.streamlit.app/",
]

# Add stlitcdn1, stlitcdn2, stlitcdn3, stlitcdn4
urls += [f"https://stlitcdn{i}.streamlit.app/" for i in range(1, 5)]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    pages = []

    for url in urls:
        page = browser.new_page()
        pages.append(page)

        print(f"Opening: {url}")
        page.goto(url, wait_until="domcontentloaded")

        # Stay on the page
        time.sleep(10)

        # Reload
        print(f"Reloading: {url}")
        page.reload(wait_until="domcontentloaded")

        # Stay after reload
        time.sleep(5)

    # Keep browser alive
    time.sleep(100)

    browser.close()
