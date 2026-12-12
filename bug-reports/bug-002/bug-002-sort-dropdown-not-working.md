# BUG-002: Product sort dropdown does not reorder the products

## Summary
Selecting "Name (Z to A)" in the sort dropdown on the products page
does not change the order of the products.

## Environment
- Application: Sauce Demo (saucedemo.com), a demo application for
  testing practice
- User: problem_user
- Browser: Google Chrome 159.0.8154.59
- OS: Windows 11
- Date found: 2026-12-12

## Preconditions
Logged in as problem_user; products page open with the default sort
"Name (A to Z)".

## Steps to reproduce
1. Go to saucedemo.com and log in as [problem_user].
2. On the products page, open the sort dropdown in the top-right
   corner of the product list.
3. Change the option from "Name (A to Z)" to "Name (Z to A)".
4. Check the order of the products.

## Expected result
Products are displayed in descending alphabetical order (Z to A).

## Actual result
The order of the products does not change.

## Reproducibility
Always (3 out of 3 attempts).

## Severity
Medium

## Evidence
![Sort set to Name (Z to A) while products keep the A to Z order](./evidence/bug-002-screenshot.png)
