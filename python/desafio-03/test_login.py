import pytest
from login import validate_login


@pytest.mark.parametrize('email, password, expected', [
    ('teste@email.com', '12345678', 'Login approved'),
    ('', '12345678', 'Email cannot be empty'),
    ('teste@email.com', '', 'Password cannot be empty'),
    ('abc', 'x', 'Invalid email'),
    ('teste@email.com', 'wrong', 'Incorrect email or password'),
])
def test_login_scenarios(email, password, expected):
    assert validate_login(email, password) == expected


@pytest.mark.xfail(reason='BUG-004: "a@" passes the email format check')
def test_malformed_email_is_invalid():
    assert validate_login('a@', 'x') == 'Invalid email'


@pytest.mark.xfail(reason='BUG-005: trailing space in the email is not removed')
def test_email_with_trailing_space_is_accepted():
    assert validate_login('teste@email.com ', '12345678') == 'Login approved'
