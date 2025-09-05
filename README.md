
# NewsImageScraper

**NewsImageScraper** is a simple tool designed to scrape and download images from news articles on the Fararo website. The project follows three main steps: extracting news article links, collecting image links related to those articles, and downloading the images from those links.

## Project Structure

The project contains three main files, each with a specific task:

1. **`extract_news_links.py`**  
   This file is responsible for extracting the news article links from the Fararo website.

2. **`collect_image_links.py`**  
   This file collects the image links associated with the extracted news articles.

3. **`download_images.py`**  
   This file downloads and saves the images from the collected links.

## Prerequisites

To run this project, you'll need to install a few Python libraries. You can easily install them with `pip`:

```bash
pip install requests beautifulsoup4
```

- **requests**: To send HTTP requests and fetch content from web pages.
- **beautifulsoup4**: For parsing HTML and extracting data from it.

## How to Use

1. First, run the `extract_news_links.py` script to extract news article links from the Fararo website.

   ```bash
   python extract_news_links.py
   ```

2. Next, run the `collect_image_links.py` script to collect image links related to the extracted news articles.

   ```bash
   python collect_image_links.py
   ```

3. Finally, run the `download_images.py` script to download and save the images.

   ```bash
   python download_images.py
   ```

## Running the Project

To run the entire project, just follow the steps above. After running these steps, the images will be saved in a folder of your choice.

## Contributing

If you'd like to contribute to this project, feel free to fork it and submit a pull request.

---

> **Note**: This project is intended for educational purposes only. Using it for illegal activities or violating the terms of service of news websites is prohibited.
