"""
This module implements the Browser tool for the workflow agent.
"""
import requests
from bs4 import BeautifulSoup
from typing import List, Dict

class Browser:
    """A tool for interacting with the web."""

    def search(self, query: str) -> List[Dict[str, str]]:
        """
        Performs a web search using DuckDuckGo and returns a list of results.
        Each result is a dictionary with 'title', 'link', and 'snippet'.
        """
        search_url = "https://html.duckduckgo.com/html/"
        headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/113.0.0.0 Safari/537.36'
        }
        params = {'q': query}

        try:
            response = requests.post(search_url, headers=headers, data=params)
            response.raise_for_status()  # Raise an exception for bad status codes

            soup = BeautifulSoup(response.text, 'html.parser')

            results = []
            for result in soup.find_all('div', class_='result'):
                title_tag = result.find('a', class_='result__a')
                link_tag = result.find('a', class_='result__a')
                snippet_tag = result.find('a', class_='result__snippet')

                if title_tag and link_tag and snippet_tag:
                    results.append({
                        'title': title_tag.get_text(strip=True),
                        'link': link_tag['href'],
                        'snippet': snippet_tag.get_text(strip=True)
                    })

            return results

        except requests.exceptions.RequestException as e:
            return [{'error': f"An error occurred during search: {e}"}]

    def get_text_from_url(self, url: str) -> str:
        """
        Fetches the content of a URL and returns its text content.
        """
        headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/113.0.0.0 Safari/537.36'
        }
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')

            # Remove script and style elements
            for script_or_style in soup(['script', 'style']):
                script_or_style.decompose()

            # Get text and clean up whitespace
            text = soup.get_text()
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)

            return text

        except requests.exceptions.RequestException as e:
            return f"Error fetching URL '{url}': {e}"
