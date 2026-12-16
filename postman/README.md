# API Testing with Postman

Practice exercises testing the product listing endpoint of the
Practice Software Testing demo API (api.practicesoftwaretesting.com),
a public application built for testing practice.

## Collection
`practice-software-testing-api.postman_collection.json`
Import it in Postman with Import and run it with the Collection Runner.

## Endpoint tested
`QUERY https://api.practicesoftwaretesting.com/products`

JSON body: `page` and `by_category_slug`. The request details were
found by inspecting the Network tab (Fetch/XHR) in Chrome DevTools.

## Test cases
| ID | Scenario | Body | Checks | Result (2026-12-16) |
|----|----------|------|--------|---------------------|
| API-01 | First page of a category | page 1, hand-tools | Status 200; 9 products; total 25 | Pass |
| API-02 | Second page | page 2, hand-tools | Status 200; current_page 2; from 10 | Pass |
| API-03 | Unknown category | xyz | Status 200; total 0 | Pass |
| API-04 | Page beyond the last page | page 4, hand-tools | Status 200; empty list | Pass |

## Notes
- Expected results are based on the behaviour I observed on
  2026-12-16. I did not compare them with the official API
  documentation.
- Values such as `total: 25` depend on the demo data and may change.
- API-04 returned a 500 error once (after 41 s) and 200 in the other
  attempts. It was not reproduced again, so it is not reported as a bug.

## Evidence
![Collection run](./evidence/collection-run.png)
