import pytest
from index import parse_url


class TestParseUrl:
    """Test suite for the parse_url function."""

    def test_standard_http_url_with_path_and_query(self):
        """Test parsing a standard HTTP URL with path and query parameters."""
        url = "http://example.com/path?key=value"
        result = parse_url(url)
        
        assert result['protocol'] == 'http'
        assert result['host'] == 'example.com'
        assert result['path'] == '/path'
        assert result['query_params'] == {'key': ['value']}

    def test_https_url_with_port(self):
        """Test parsing an HTTPS URL with port number."""
        url = "https://example.com:8080/api/endpoint"
        result = parse_url(url)
        
        assert result['protocol'] == 'https'
        assert result['host'] == 'example.com:8080'
        assert result['path'] == '/api/endpoint'
        assert result['query_params'] == {}

    def test_url_with_multiple_query_parameters(self):
        """Test parsing a URL with multiple query parameters."""
        url = "http://example.com/page?user=john&id=123&status=active"
        result = parse_url(url)
        
        assert result['protocol'] == 'http'
        assert result['host'] == 'example.com'
        assert result['path'] == '/page'
        assert result['query_params'] == {
            'user': ['john'],
            'id': ['123'],
            'status': ['active']
        }

    def test_url_with_no_query_parameters(self):
        """Test parsing a URL without query parameters."""
        url = "http://example.com/path"
        result = parse_url(url)
        
        assert result['protocol'] == 'http'
        assert result['host'] == 'example.com'
        assert result['path'] == '/path'
        assert result['query_params'] == {}

    def test_url_with_only_host_and_root_path(self):
        """Test parsing a URL with only host and root path."""
        url = "http://example.com/"
        result = parse_url(url)
        
        assert result['protocol'] == 'http'
        assert result['host'] == 'example.com'
        assert result['path'] == '/'
        assert result['query_params'] == {}

    def test_ftp_protocol(self):
        """Test parsing a URL with FTP protocol."""
        url = "ftp://files.example.com/download/file.txt"
        result = parse_url(url)
        
        assert result['protocol'] == 'ftp'
        assert result['host'] == 'files.example.com'
        assert result['path'] == '/download/file.txt'
        assert result['query_params'] == {}

    def test_url_with_multiple_path_segments(self):
        """Test parsing a URL with multiple path segments."""
        url = "https://api.example.com/v1/users/profile/details?format=json"
        result = parse_url(url)
        
        assert result['protocol'] == 'https'
        assert result['host'] == 'api.example.com'
        assert result['path'] == '/v1/users/profile/details'
        assert result['query_params'] == {'format': ['json']}

    def test_url_with_query_parameter_having_special_characters(self):
        """Test parsing a URL with query parameters containing special characters."""
        url = "http://example.com/search?q=hello%20world&lang=en"
        result = parse_url(url)
        
        assert result['protocol'] == 'http'
        assert result['host'] == 'example.com'
        assert result['path'] == '/search'
        assert result['query_params'] == {
            'q': ['hello world'],
            'lang': ['en']
        }

    def test_url_with_subdomain(self):
        """Test parsing a URL with subdomain."""
        url = "https://subdomain.example.com/api?token=abc123"
        result = parse_url(url)
        
        assert result['protocol'] == 'https'
        assert result['host'] == 'subdomain.example.com'
        assert result['path'] == '/api'
        assert result['query_params'] == {'token': ['abc123']}

    def test_url_with_multiple_values_for_same_parameter(self):
        """Test parsing a URL with multiple values for the same parameter."""
        url = "http://example.com/filter?color=red&color=blue&color=green"
        result = parse_url(url)
        
        assert result['protocol'] == 'http'
        assert result['host'] == 'example.com'
        assert result['path'] == '/filter'
        assert result['query_params'] == {'color': ['red', 'blue', 'green']}

    def test_url_with_port_and_complex_path(self):
        """Test parsing a URL with port and complex path structure."""
        url = "http://localhost:3000/admin/dashboard?user=admin&role=superuser"
        result = parse_url(url)
        
        assert result['protocol'] == 'http'
        assert result['host'] == 'localhost:3000'
        assert result['path'] == '/admin/dashboard'
        assert result['query_params'] == {
            'user': ['admin'],
            'role': ['superuser']
        }
