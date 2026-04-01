import requests
from jose import jwt
from config import settings

# Step 1: Login
login_data = {'email': 'test@example.com', 'password': 'Test123!'}
login_res = requests.post('http://localhost:8080/auth/login', json=login_data)
token = login_res.json()['access_token']
print('✅ Login token obtained')
print(f'Token: {token[:50]}...\n')

# Step 2: Try to decode manually
print('Trying to decode token manually:')
try:
    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    print(f'✅ Token decoded successfully!')
    print(f'Payload: {payload}')
except Exception as e:
    print(f'❌ Decode error: {e}')
    print(f'Secret key used: {settings.SECRET_KEY[:20]}...')
    print(f'Algorithm: {settings.ALGORITHM}')

# Step 3: Call /me with token
print('\n\nCalling /me endpoint:')
headers = {'Authorization': f'Bearer {token}'}
me_res = requests.get('http://localhost:8080/auth/me', headers=headers)
print('Status:', me_res.status_code)
if me_res.status_code == 200:
    print('✅ GET /me SUCCESS!')
else:
    print('Error:', me_res.json())
