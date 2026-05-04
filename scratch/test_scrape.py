
import requests

def test_fetch(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        print(f"URL: {url} | Status: {response.status_code} | Length: {len(response.text)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return False

print("Testing access to economic calendars...")
test_fetch("https://www.investing.com/economic-calendar")
test_fetch("https://www.infomoney.com.br/ferramentas/calendario-economico/")
