import time
from app import app



def run_tests():
    with app.test_client() as client:
        # Text test
        payload = {'text': 'Govt launches scheme to improve education across rural areas.'}
        r = client.post('/api/predict', json=payload)
        print('Text test status:', r.status_code, r.get_data(as_text=True))



if __name__ == '__main__':
    time.sleep(1)
    run_tests()
