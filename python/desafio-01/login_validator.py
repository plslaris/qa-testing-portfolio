registered_email = 'teste@email.com'
registered_password = '12345678'

email = input('Email: ')
password = input('Password: ')

if email == '':
    print('Email cannot be empty')

elif password == '':
    print('Password cannot be empty')

elif '@' not in email:
    print('Invalid email')

elif email == registered_email and password == registered_password:
    print('Login approved')

else:
    print('Incorrect email or password')
