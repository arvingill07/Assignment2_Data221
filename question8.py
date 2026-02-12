import requests
from bs4 import BeautifulSoup

# wikipedia page url
data_science_page_url = "https://en.wikipedia.org/wiki/Data_science"

# headers so wikipedia does not block the request
request_headers = {
    "User-Agent": "Mozilla/5.0"
}

# download the webpage
page_response = requests.get(data_science_page_url, headers=request_headers)
page_html_content = page_response.text

# parse the html
parsed_webpage = BeautifulSoup(page_html_content, "html.parser")

# main content area (required by the question)
main_content_div = parsed_webpage.find("div", id="mw-content-text")

# headings we must NOT include
blocked_heading_words = ["References", "External links", "See also", "Notes"]

clean_section_headings = []

if main_content_div:
    h2_heading_tags = main_content_div.find_all("h2")

    for h2_tag in h2_heading_tags:
        # get heading text and remove extra whitespace
        heading_text = h2_tag.get_text(" ", strip=True)

        # remove any [edit] text if it appears
        heading_text = heading_text.replace("[edit]", "").strip()

        # skip empty headings
        if heading_text == "":
            continue

        # skip headings that contain blocked words
        should_skip_heading = False
        for blocked_word in blocked_heading_words:
            if blocked_word in heading_text:
                should_skip_heading = True
                break

        if not should_skip_heading:
            clean_section_headings.append(heading_text)

# save headings to a file (one per line, in order)
with open("headings.txt", "w") as file_writer:
    for heading in clean_section_headings:
        file_writer.write(heading + "\n")

print(len(clean_section_headings), "headings were saved to headings.txt")
