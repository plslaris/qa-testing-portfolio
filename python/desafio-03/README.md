# Login Validator: Automated Tests with pytest

## Objective
Move the login validation logic into a function and test it
automatically with pytest.

## Files
- `login.py`: the function `validate_login(email, password)`, which
  returns the message for a login attempt.
- `test_login.py`: the automated tests.

## How to run
```
pip install pytest
pytest -v
```
Expected result: `5 passed, 2 xfailed`.

## Tests
| Test | Email | Password | Expected result |
|------|-------|----------|-----------------|
| Valid login | `teste@email.com` | `12345678` | Login approved |
| Empty email | empty | `12345678` | Email cannot be empty |
| Empty password | `teste@email.com` | empty | Password cannot be empty |
| Email without `@` | `abc` | `x` | Invalid email |
| Wrong password | `teste@email.com` | `wrong` | Incorrect email or password |
| Malformed email (xfail) | `a@` | `x` | Invalid email |
| Trailing space (xfail) | `teste@email.com ` | `12345678` | Login approved |

The last two tests are marked as `xfail` (expected failure). They
describe the correct behaviour and fail because of known bugs:
[BUG-004](../../bug-reports/bug-004/bug-004-email-format-check.md) and
[BUG-005](../../bug-reports/bug-005/bug-005-trailing-space-email.md).
If the bugs are fixed, pytest reports these tests as XPASS.

## Python concepts practiced
- Functions, parameters and `return`
- Automated tests with pytest and `assert`
- `@pytest.mark.parametrize` (one test, several data sets)
- `@pytest.mark.xfail` (known failures linked to bug reports)
