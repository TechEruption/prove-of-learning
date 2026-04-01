import requests

# Step 1: Login
login_data = {'email': 'test@example.com', 'password': 'Test123!'}
login_res = requests.post('http://localhost:8080/auth/login', json=login_data)
token = login_res.json()['access_token']
print('✅ Login token obtained')

# Step 2: Call /me with token
headers = {'Authorization': f'Bearer {token}'}
me_res = requests.get('http://localhost:8080/auth/me', headers=headers)
print('Status:', me_res.status_code)
if me_res.status_code == 200:
    print('✅ GET /me SUCCESS!')
    user_data = me_res.json()
    print(f'✅ User ID: {user_data["id"]}')
    print(f'✅ Email: {user_data["email"]}')
else:
    print('Error:', me_res.json())
