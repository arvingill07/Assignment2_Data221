import requests
from bs4 import BeautifulSoup

# wikipedia page url
data_science_page_url = "https://en.wikipedia.org/wiki/Data_science"

# headers so the request is not blocked
request_headers = {
    "User-Agent": "Mozilla/5.0"
}

# send request to the webpage
page_response = requests.get(data_science_page_url, headers=request_headers)

# get the html content from the response
page_html_content = page_response.text

# parse the html using BeautifulSoup
parsed_webpage = BeautifulSoup(page_html_content, "html.parser")

# extract the page title
page_title_tag = parsed_webpage.find("title")

if page_title_tag:
    print("Page title:", page_title_tag.get_text(strip=True))
else:
    print("Page title: not found")

# locate the main content section of the page
main_content_div = parsed_webpage.find("div", id="mw-content-text")

first_valid_paragraph = ""

if main_content_div:
    paragraph_tags = main_content_div.find_all("p")

    # find the first paragraph with at least 50 characters
    for paragraph in paragraph_tags:
        paragraph_text = paragraph.get_text(" ", strip=True)

        if len(paragraph_text) >= 50:
            first_valid_paragraph = paragraph_text
            break

# print the paragraph if one was found
if first_valid_paragraph != "":
    print("\nFirst paragraph (>= 50 characters):")
    print(first_valid_paragraph)
else:
    print("\nNo paragraph found with at least 50 characters.")
