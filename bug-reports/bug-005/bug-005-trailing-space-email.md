# BUG-005: Login fails when the email has a trailing space

## Summary
Entering the correct credentials with a space after the email makes
the login fail with "Incorrect email or password". The program does
not remove leading or trailing spaces from the input.

## Environment
- Application: Login validator (python/desafio-01 in this repository)
- Python: 3.14
- OS: Windows 11
- IDE: PyCharm 2025.2.6.2 (Community Edition)
- Date found: 2026-12-17

## Steps to reproduce
1. Run `login_validator.py`.
2. At "Email:", type `teste@email.com`, then press the space bar once,
   then press Enter.
3. At "Password:", type `12345678` and press Enter.
4. Read the message shown.

## Expected result
"Login approved". The valid credentials should be accepted, as spaces
around an email are usually ignored (for example, when the text is
pasted).

## Actual result
"Incorrect email or password". The user typed the correct credentials
and gets no hint about the extra space.

## Reproducibility
Always (3 out of 3 attempts).

## Severity
Medium. A user with valid credentials cannot log in and the message
does not explain why.

## Notes
- Probable cause: the input is not trimmed before it is compared.
  Not confirmed by changing the code.
- Related observation: a password made only of spaces is not treated
  as empty (it shows "Incorrect email or password"). Not reported
  separately, because the message is not wrong for an incorrect password.
- Also observed: `TESTE@EMAIL.COM` with the correct password is
  rejected (the comparison is case-sensitive). Not reported, because
  the expected behaviour is not defined in this exercise.

## Evidence
![Correct credentials with a trailing space are rejected](./evidence/bug-005-screenshot.png)
