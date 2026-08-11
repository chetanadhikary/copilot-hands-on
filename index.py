# function to parse a URL and return its protocol, host, path, and query parameters as an object
def parse_url(url):
    from urllib.parse import urlparse, parse_qs

    # Parse the URL using urlparse
    parsed_url = urlparse(url)

    # Extract protocol, host, path, and query parameters
    protocol = parsed_url.scheme
    host = parsed_url.netloc
    path = parsed_url.path
    query_params = parse_qs(parsed_url.query)

    # Return the components as a dictionary
    return {
        'protocol': protocol,
        'host': host,
        'path': path,
        'query_params': query_params
    }

def greet(name):
    return f"Hello, {name}!"

def farewell(name):
    return f"Goodbye, {name}!"

def welcome(name):
    return f"Welcome, {name}!"