
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


def check_source_url(url):
    """Check whether a source website is accessible."""

    try:
        request = Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urlopen(request, timeout=10) as response:
            return {
                "url": url,
                "accessible": True,
                "status_code": response.status
            }

    except (HTTPError, URLError, TimeoutError, ValueError) as error:
        return {
            "url": url,
            "accessible": False,
            "error": str(error)
        }

from html.parser import HTMLParser


class WebpageTextExtractor(HTMLParser):
    """Extract readable text from webpage HTML."""

    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.skip_content = False

    def handle_starttag(self, tag, attrs):
        if tag in ["script", "style"]:
            self.skip_content = True

    def handle_endtag(self, tag):
        if tag in ["script", "style"]:
            self.skip_content = False

    def handle_data(self, data):
        if not self.skip_content:
            text = data.strip()
            if text:
                self.text_parts.append(text)


def fetch_source_content(url):
    """Retrieve readable text from a source webpage."""

    try:
        request = Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urlopen(request, timeout=15) as response:
            content_type = response.headers.get(
                "Content-Type", ""
            )

            if "text/html" not in content_type.lower():
                return {
                    "url": url,
                    "content_retrieved": False,
                    "reason": "The URL did not return an HTML webpage."
                }

            html = response.read(500000).decode(
                "utf-8", errors="replace"
            )

        publication_date = extract_publication_date(html)

        parser = WebpageTextExtractor()
        parser.feed(html)

        page_text = " ".join(parser.text_parts)
        

        return {
            "url": url,
            "content_retrieved": bool(page_text),
            "publication_date": publication_date,
            "page_content": page_text[:3000]
        }

    except Exception as error:
        return {
            "url": url,
            "content_retrieved": False,
            "error": str(error)
        }

def check_relevance(page_content, keywords):
    """Check whether webpage text contains relevant keywords."""

    if not page_content:
        return {
            "relevant": False,
            "matched_keywords": []
        }

    content = page_content.lower()

    matched_keywords = [
        keyword
        for keyword in keywords
        if keyword.lower() in content
    ]

    return {
        "relevant": len(matched_keywords) > 0,
        "matched_keywords": matched_keywords
    }



def verify_source(url, festival_keywords,
                  region_keywords, topic_keywords):
    """Perform complete basic source verification."""

    # Step 1: Check URL accessibility
    url_result = check_source_url(url)

    if not url_result["accessible"]:
        return {
            "url": url,
            "verification_status": "Inaccessible"
        }

    # Step 2: Retrieve webpage content
    content_result = fetch_source_content(url)

    if not content_result["content_retrieved"]:
        return {
            "url": url,
            "verification_status": "Content unavailable"
        }

    # Step 3: Check research relevance
    relevance_result = check_research_relevance(
        content_result["page_content"],
        festival_keywords,
        region_keywords,
        topic_keywords
    )

    return {
        "url": url,
        "accessible": True,
        "content_retrieved": True,
        "publication_date": content_result["publication_date"],
        "festival_matches": relevance_result["festival_matches"],
        "region_matches": relevance_result["region_matches"],
        "topic_matches": relevance_result["topic_matches"],
        "keyword_match": relevance_result["relevant"],
        "verification_status": (
            "Relevant candidate - needs article-level review"
            if relevance_result["relevant"]
            else "Not relevant"
        )
    }

def check_research_relevance(page_content, festival_keywords,
                             region_keywords, topic_keywords):
    """Check festival, region and business/agriculture relevance."""

    content = page_content.lower()

    festival_matches = [
        word for word in festival_keywords
        if word.lower() in content
    ]

    region_matches = [
        word for word in region_keywords
        if word.lower() in content
    ]

    topic_matches = [
        word for word in topic_keywords
        if word.lower() in content
    ]

    relevant = (
        bool(festival_matches)
        and bool(region_matches)
        and bool(topic_matches)
    )

    return {
        "relevant": relevant,
        "festival_matches": festival_matches,
        "region_matches": region_matches,
        "topic_matches": topic_matches
    }
def extract_publication_date(html):
    """Extract the publication date from webpage metadata."""
    from html.parser import HTMLParser

    class DateParser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.date = None

        def handle_starttag(self, tag, attrs):
            if tag == "meta":
                attributes = dict(attrs)

                date_fields = [
                    "article:published_time",
                    "datePublished",
                    "pubdate"
                ]

                for field in date_fields:
                    if attributes.get("property") == field:
                        self.date = attributes.get("content")

                    if attributes.get("itemprop") == field:
                        self.date = attributes.get("content")

                    if attributes.get("name") == field:
                        self.date = attributes.get("content")

    parser = DateParser()
    parser.feed(html)

    return parser.date