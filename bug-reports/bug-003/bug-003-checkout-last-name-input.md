# BUG-003: Typing in the Last Name field clears the First Name field and blocks checkout

## Summary
On the checkout information page, typing in the Last Name field clears
the First Name field and the typed characters go to the First Name
field instead. The Last Name field stays empty, so the checkout cannot
be completed.

## Environment
- Application: Sauce Demo (saucedemo.com), a demo application for
  testing practice
- User: problem_user
- Browser: Google Chrome 159.0.8154.59
- OS: Windows 11
- Date found: 2026-12-12

## Preconditions
Logged in as problem_user

## Steps to reproduce
1. On the products page, add "Sauce Labs Backpack" to the cart.
2. Open the cart.
3. Click "Checkout".
4. In the First Name field, type "John". The text is displayed
   correctly.
5. Click the Last Name field and type "Doe".
6. Check the First Name and Last Name fields.
7. Click "Continue".

## Expected result
First Name shows "John" and Last Name shows "Doe". Clicking
"Continue" moves to the next checkout step.

## Actual result
- When typing in the Last Name field, the First Name field is cleared.
- The typed characters appear in the First Name field, but only the
  last character typed is kept.
- The Last Name field remains empty.
- Clicking "Continue" shows the error "Error: Last Name is required"
  and the checkout cannot be completed.

## Reproducibility
Always (3 out of 3 attempts).

## Severity
High. The checkout cannot be completed.

## Evidence
![First Name field cleared and Last Name empty after typing](./evidence/bug-003-screenshot.png)
![Error shown when clicking Continue](./evidence/bug-003-error.png)
