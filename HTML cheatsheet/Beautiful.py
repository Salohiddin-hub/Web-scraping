try:
    import requests
    from bs4 import BeautifulSoup
    print("Both libraries are installed successfully!")
except ImportError as e:
    print(f"Missing library: {e}")