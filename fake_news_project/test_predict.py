# Local in-process test client; no network requests required

def run_local_tests():
    # Use Flask test_client in-process
    print('Running in-process Flask test client...')
    from app import app
    with app.test_client() as client:
        payload = {'text': 'Govt launches scheme to improve education across rural areas.'}
        r = client.post('/api/predict', json=payload)
        print('Text test status:', r.status_code, r.get_data(as_text=True))


if __name__ == '__main__':
    run_local_tests()
