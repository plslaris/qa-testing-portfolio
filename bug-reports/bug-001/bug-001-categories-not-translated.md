# BUG-001: Sidebar categories are not translated when the language is changed

## Summary
When the language is switched from English to French, the category
names in the sidebar remain in English.

## Environment
- Application: Practice Software Testing (practicesoftwaretesting.com),
  a demo application for testing practice
- Browser: Google Chrome 158.0.8127.108
- OS: Windows 11
- Date found: 11/12/2026

## Preconditions
Home page open, language set to EN.

## Steps to reproduce
1. Go to the home page.
2. Change the language to FR using the selector in the top-right corner.
3. Look at the list of categories in the left sidebar.

## Expected result
Category names are displayed in French.

## Actual result
Category names remain in English (e.g. "Hammer", "Grinder", "Saw").

## Reproducibility
[Always / reproduced 3 out of 3 attempts]

## Severity
Low

## Evidence
![Categories in English after switching to FR](./evidence/bug-001-screenshot.png)
