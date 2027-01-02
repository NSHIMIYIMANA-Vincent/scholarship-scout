import time
import requests
from bs4 import BeautifulSoup
from src.config import SOURCE_API_URL, SOURCE_NAME, MAX_POSTS

HEADERS = {
    "User-Agent": "ScholarshipScout/1.0 (educational project; respectful data access)"
}

def clean_html(html):
    return BeautifulSoup(html or "", "html.parser").get_text(" ", strip=True)

def collect_opportunities():
    """Collect public WordPress posts. Check the source's robots.txt and terms first."""
    records = []
    page = 1
    while len(records) < MAX_POSTS:
        params = {
            "per_page": min(20, MAX_POSTS - len(records)),
            "page": page,
            "_fields": "date,link,title,content,excerpt"
        }
        response = requests.get(
            SOURCE_API_URL, params=params, headers=HEADERS, timeout=30
        )
        response.raise_for_status()
        posts = response.json()
        if not posts:
            break
        for post in posts:
            title = clean_html(post.get("title", {}).get("rendered", ""))
            content = clean_html(post.get("content", {}).get("rendered", ""))
            excerpt = clean_html(post.get("excerpt", {}).get("rendered", ""))
            records.append({
                "title": title,
                "provider": "",
                "opportunity_type": "",
                "level": "",
                "eligibility": "",
                "field": "",
                "funding": "",
                "deadline_text": "",
                "posted_date": post.get("date", ""),
                "link": post.get("link", ""),
                "description": (content or excerpt)[:12000],
                "source": SOURCE_NAME
            })
        page += 1
        time.sleep(1.5)  # be polite to the source website
    return records
