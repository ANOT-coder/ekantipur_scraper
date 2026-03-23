from playwright.sync_api import sync_playwright
import json

def scrape_entertainment(page):
    """Task 1: Navigate to Entertainment and extract top 5 articles"""
    page.goto("https://ekantipur.com/entertainment")
    page.wait_for_load_state("networkidle")

    cards = page.query_selector_all(".category-inner-wrapper")
    news_data = []

    for card in cards[:5]:
        title_el = card.query_selector("h2 a")
        title = title_el.text_content().strip() if title_el else None

        img_el = card.query_selector(".category-image img")
        image_url = None
        if img_el:
            # Handling lazy loading by checking both src and data-src
            image_url = img_el.get_attribute("src") or img_el.get_attribute("data-src")

        author_el = card.query_selector(".author-name a")
        author = author_el.text_content().strip() if author_el else None

        news_data.append({
            "title": title,
            "image_url": image_url,
            "category": "मनोरञ्जन",
            "author": author
        })
    return news_data

def scrape_cartoon(page):
    """Task 2: Navigate to Cartoon section and extract the featured cartoon"""
    page.goto("https://ekantipur.com/cartoon")
    page.wait_for_load_state("networkidle")

    container = page.query_selector(".cartoon-wrapper")
    if container:
        # Extracting description which contains "Title - Author"
        desc_el = container.query_selector(".cartoon-description p")
        full_text = desc_el.text_content().strip() if desc_el else ""
        
        # Splitting the string to separate Title and Author
        if " - " in full_text:
            title, author = full_text.split(" - ", 1)
        else:
            title, author = full_text, "अविन"

        img_el = container.query_selector(".cartoon-image img")
        image_url = None
        if img_el:
            image_url = img_el.get_attribute("src") or img_el.get_attribute("data-src")

        return {
            "title": title.strip(),
            "image_url": image_url,
            "author": author.strip()
        }
    return {}

def main():
    data = {
        "entertainment_news": [],
        "cartoon_of_the_day": {}
    }

    with sync_playwright() as p:
        # headless=False is helpful for the recording to show the flow
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Execute Task 1
        print("Scraping Entertainment News...")
        data["entertainment_news"] = scrape_entertainment(page)

        # Execute Task 2
        print("Scraping Cartoon of the Day...")
        data["cartoon_of_the_day"] = scrape_cartoon(page)

        browser.close()

    # Save to output.json with proper UTF-8 encoding for Nepali text
    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("Successfully generated output.json")

if __name__ == "__main__":
    main()