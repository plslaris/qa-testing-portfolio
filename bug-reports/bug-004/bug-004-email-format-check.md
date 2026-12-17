# BUG-004: Email format check accepts malformed emails such as "a@"

## Summary
The login validator only checks that the email contains "@". Malformed
emails such as "a@" and "@" pass the format check and reach the
credentials check, so the program shows "Incorrect email or password"
instead of "Invalid email".

## Environment
- Application: Login validator (python/desafio-01 in this repository)
- Python: 3.14
- OS: Windows 11
- IDE: PyCharm 2025.2.6.2 (Community Edition)
- Date found: 2026-12-17

## Steps to reproduce
1. Run `login_validator.py`.
2. At "Email:", type `a@` and press Enter.
3. At "Password:", type `x` and press Enter.
4. Read the message shown.
5. Repeat steps 1 to 4 with `@` as the email.

## Expected result
"Invalid email", because "a@" and "@" are not valid email addresses
(there is no text before or after the "@").

## Actual result
"Incorrect email or password" for both inputs. For comparison, `abc`
(no "@") shows "Invalid email".

## Reproducibility
Always (3 out of 3 attempts).

## Severity
Low. The login is not approved, but the message is wrong and hides
the real problem from the user.

## Notes
The program documents only an "@" check, so this is a limitation of
the validation rule and not a regression. The expected result above is
what a user would normally expect from an email field.

## Evidence
![Email "a@" returns the credentials error](./evidence/bug-004-screenshot.png)
