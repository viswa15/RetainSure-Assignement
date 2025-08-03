import pytest
from app.main import app
from app.models import url_database, lock

@pytest.fixture
def client():
    """Create and configure a new app instance for each test."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        # Clear the database before each test
        with lock:
            url_database.clear()
        yield client

# --- Basic Tests ---

def test_health_check(client):
    """Test the main health check endpoint."""
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'

def test_api_health_check(client):
    """Test the API-specific health check endpoint."""
    response = client.get('/api/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'ok'

# --- Core Functionality Tests ---

def test_shorten_url_success(client):
    """Test successful URL shortening."""
    response = client.post('/api/shorten', json={'url': 'https://www.google.com'})
    assert response.status_code == 201
    data = response.get_json()
    assert 'short_code' in data
    assert len(data['short_code']) == 6
    assert data['short_code'] in url_database

def test_shorten_url_invalid_url(client):
    """Test URL shortening with an invalid URL."""
    response = client.post('/api/shorten', json={'url': 'not-a-valid-url'})
    assert response.status_code == 400
    data = response.get_json()
    assert data['error'] == 'Invalid URL provided'

def test_shorten_url_no_url(client):
    """Test URL shortening with missing URL key."""
    response = client.post('/api/shorten', json={'wrong_key': 'https://google.com'})
    assert response.status_code == 400

def test_redirect_success_and_click_tracking(client):
    """Test successful redirection and that clicks are tracked."""
    res_create = client.post('/api/shorten', json={'url': 'https://www.example.com'})
    short_code = res_create.get_json()['short_code']
    
    assert url_database[short_code]['clicks'] == 0

    response = client.get(f'/{short_code}')
    assert response.status_code == 301
    assert response.location == 'https://www.example.com'

    assert url_database[short_code]['clicks'] == 1

def test_redirect_not_found(client):
    """Test redirection with a non-existent short code."""
    response = client.get('/xyz123')
    assert response.status_code == 404

def test_get_stats_success(client):
    """Test getting analytics for a short code."""
    res_create = client.post('/api/shorten', json={'url': 'https://www.wikipedia.org'})
    short_code = res_create.get_json()['short_code']

    # Make one redirect to increment click count
    client.get(f'/{short_code}')

    response = client.get(f'/api/stats/{short_code}')
    assert response.status_code == 200
    data = response.get_json()
    assert data['url'] == 'https://www.wikipedia.org'
    assert data['clicks'] == 1
    assert 'created_at' in data

def test_get_stats_not_found(client):
    """Test getting stats for a non-existent short code."""
    response = client.get('/api/stats/xyz123')
    assert response.status_code == 404
