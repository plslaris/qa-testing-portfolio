# Login Validator

## Objective
Create a simple Python program to simulate login validation.

## Validations performed
The program checks:
- Whether the email was provided
- Whether the password was provided
- Whether the email contains `@`
- Whether the email and password are correct
- Whether the provided credentials are incorrect

## How to run
```
python login_validator.py
```

The program asks for an email and a password. The registered credentials
are fictional test data defined at the top of the file.

## Python concepts practiced
- Variables
- `input()`
- `if`, `elif` and `else`
- Comparison operators
- Logical operators
- Strings

## QA connection
This exercise simulates validations that can be found on a login screen.

### Test scenarios
| Scenario | Expected result |
|----------|-----------------|
| Valid email and password | Login approved |
| Empty email | Email cannot be empty |
| Empty password | Password cannot be empty |
| Email without `@` | Invalid email |
| Wrong email or password | Incorrect email or password |
