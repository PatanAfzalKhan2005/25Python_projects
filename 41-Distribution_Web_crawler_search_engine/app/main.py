from app.crawler import WebCrawler
from app.database import init_db, search_pages


def main():
    init_db()

    print("1. Crawl Website")
    print("2. Search")
    choice = input("Select option: ")

    if choice == "1":
        url = input("Enter start URL: ")
        pages = int(input("Max pages to crawl: "))
        crawler = WebCrawler(url, pages)
        crawler.crawl()
        print("Crawling Completed!")

    elif choice == "2":
        query = input("Enter search keyword: ")
        results = search_pages(query)

        if results:
            print("\nFound in:")
            for result in results:
                print(result)
        else:
            print("No results found.")

    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
