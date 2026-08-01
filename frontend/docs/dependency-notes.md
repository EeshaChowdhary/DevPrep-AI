# Known dependency notes

## react-router-dom (as of Aug 2026)
`npm audit` flags a high-severity CSRF advisory (GHSA-qwww-vcr4-c8h2) in react-router-dom.
The advisory is specific to **RSC (React Server Components) Mode**, which this project does
not use ? we run a plain client-side SPA via BrowserRouter. No patched version exists yet
upstream (7.18.2 is the latest as of this writing). Revisit when a fix ships.
