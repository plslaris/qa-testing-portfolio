REGISTERED_EMAIL = 'teste@email.com'
REGISTERED_PASSWORD = '12345678'


def validate_login(email, password):
    if email == '':
        return 'Email cannot be empty'
    if password == '':
        return 'Password cannot be empty'
    if '@' not in email:
        return 'Invalid email'
    if email == REGISTERED_EMAIL and password == REGISTERED_PASSWORD:
        return 'Login approved'
    return 'Incorrect email or password'
