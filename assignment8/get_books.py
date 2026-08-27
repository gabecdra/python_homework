import time
import json
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


driver  =  webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart")


#===================
# TASK 3
#===================
# Find the body
body = driver.find_element(By.CSS_SELECTOR, 'body')
search_results = body.find_elements(By.CSS_SELECTOR, 'li.row.cp-search-result-item')

# Create empty list to store results
results = []

# Loop through each result
for i, result_item in enumerate(search_results):
    print(f"\nBook {i+1}:")
    
    # Get the Title (class: "title-content")
    title_element = result_item.find_element(By.CSS_SELECTOR, 'span.title-content')
    title = title_element.text
    print(f"Title: {title}")
    
    # Get the Author(s) (class: "cp-author-link")
    author_elements = result_item.find_elements(By.CSS_SELECTOR, 'span.cp-author-link')
    
    if len(author_elements) > 0:
        authors = []
        for author_elem in author_elements:
            authors.append(author_elem.text)
        author = "; ".join(authors)
    else:
        author = "Unknown Author"
    print(f"Author: {author}")
    
    # Get Format and Year
    # First find the format container div (class: "cp-format-info")
    format_container = result_item.find_element(By.CSS_SELECTOR, 'div.cp-format-info')
    
    # Then find the span inside it (class: "display-info-primary")
    format_element = format_container.find_element(By.CSS_SELECTOR, 'span.display-info-primary')
    format_year = format_element.text
    print(f"Format-Year: {format_year}")
    
    # Store in dictionary
    book = {
        "Title": title,
        "Author": author,
        "Format-Year": format_year
    }
    
    # Add to results list
    results.append(book)
    
    # Small delay to be respectful
    time.sleep(0.5)


# Convert results to DataFrame
df = pd.DataFrame(results)

print("\nFinal DataFrame:")
print(df)


#===================
# TASK 4
#===================

# Save the DataFrame to a CSV file
df.to_csv("get_books.csv", index=False)

# Save the DataFrame to a JSON file
with open('get_books.json', 'w') as json_file:
    json.dump(results, json_file, indent=4)