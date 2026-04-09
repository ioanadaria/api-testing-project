import requests

class APIClient:
    """Base API client for making HTTP requests"""
    
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
    
    def get(self, endpoint, **kwargs):
        """Send GET request"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.get(url, **kwargs)
        return response
    
    def post(self, endpoint, **kwargs):
        """Send POST request"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.post(url, **kwargs)
        return response
    
    def put(self, endpoint, **kwargs):
        """Send PUT request"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.put(url, **kwargs)
        return response
    
    def delete(self, endpoint, **kwargs):
        """Send DELETE request"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.delete(url, **kwargs)
        return response