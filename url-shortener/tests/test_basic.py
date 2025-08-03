import pytest
from app.main import app
import json

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'
    assert data['service'] == 'URL Shortener API'

def test_shorten_and_redirect(client):
    url = {"url": "https://example.com"}
    response = client.post('/api/shorten', data=json.dumps(url), content_type='application/json')
    assert response.status_code == 201
    data = response.get_json()
    assert 'short_code' in data
    short_code = data['short_code']

    redirect_response = client.get(f'/{short_code}', follow_redirects=False)
    assert redirect_response.status_code == 302
    assert redirect_response.headers['Location'] == url["url"]

def test_invalid_url(client):
    url = {"url": "ftp://invalid.com"}
    response = client.post('/api/shorten', data=json.dumps(url), content_type='application/json')
    assert response.status_code == 400
    data = response.get_json()
    assert data['error'] == 'Invalid URL'

def test_stats(client):
    url = {"url": "https://example.com/stats"}
    response = client.post('/api/shorten', data=json.dumps(url), content_type='application/json')
    short_code = response.get_json()['short_code']

    # Hit redirect a few times
    for _ in range(3):
        client.get(f'/{short_code}')

    stats_response = client.get(f'/api/stats/{short_code}')
    data = stats_response.get_json()
    assert stats_response.status_code == 200
    assert data['url'] == url['url']
    assert data['clicks'] == 3
    assert 'created_at' in data

def test_not_found_redirect(client):
    response = client.get('/nonexistent')
    assert response.status_code == 404
