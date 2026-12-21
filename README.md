# GmMars Solutions | Proof of Work

**Official website:** [gmmars1.me](https://gmmars1.me/)

This repository is the source for the public GitHub Pages portfolio. Tony Anglin is a developer and CIS student at Lake Michigan College. Python is his primary language. He’s open to development projects and open-source collaboration. The restricted ChatGPT archive is managed separately and is not deployed from this repository.

The repository also includes the OSINT bookmarklet collection in `My OSINT Bookmarklets.html`.

- [Portfolio](https://gmmars1.me/) — selected work and its evidence status
- [Demo Lab](https://gmmars1.me/demos.html) — browser-only Agent Armor, MarsRAG, and missed-call recovery simulations
- [Public Resources](https://gmmars1.me/resources.html) — selected public learning material
- [Privacy Policy](https://gmmars1.me/privacy.html)

## Preview locally

Run `python3 -m http.server 8000` from the repository root and open `http://localhost:8000/`.

## Publishing and security

Keep private archives, client data, credentials, and internal reports out of this public repository. The homepage and demo lab allow only their exact inline scripts and styles via Content Security Policy hashes. If those blocks change, regenerate the corresponding SHA-256 hashes before publishing. The demos use synthetic examples and make no live service calls.
