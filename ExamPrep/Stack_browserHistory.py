class Page:
    def __init__(self, url, title):
        self.url = url
        self.title = title
        self.next = None


class BrowserHistory:
    def __init__(self):
        self.top = None

    # Visit a new page
    def visit(self, url, title):
        new_page = Page(url, title)
        new_page.next = self.top
        self.top = new_page
        print("Visited:", title)

    # Go back to previous page
    def back(self):
        if self.top is None:
            print("No browser history.")
            return

        print("Going back from:", self.top.title)
        self.top = self.top.next

    # Show current page
    def current_page(self):
        if self.top is None:
            print("No page open.")
        else:
            print("Current page:", self.top.title)
            print("URL:", self.top.url)


# Main program
browser = BrowserHistory()

browser.visit("www.google.com", "Google")
browser.visit("www.youtube.com", "YouTube")
browser.visit("www.github.com", "GitHub")

browser.current_page()
browser.back()
browser.current_page()