<<<<<<< HEAD
# GmMars1.github.io

Static GitHub Pages repository for OSINT bookmarklet resources.

## Overview

This repository hosts a bookmarklet collection page and related GitHub Pages configuration.
The primary content is a Netscape-format bookmark export:

- `/home/runner/work/GmMars1.github.io/GmMars1.github.io/My OSINT Bookmarklets.html`

## Repository Structure

- `/home/runner/work/GmMars1.github.io/GmMars1.github.io/My OSINT Bookmarklets.html`  
  Main bookmarklet collection content.
- `/home/runner/work/GmMars1.github.io/GmMars1.github.io/CNAME`  
  Custom domain configuration for GitHub Pages.
- `/home/runner/work/GmMars1.github.io/GmMars1.github.io/AGENTS.md`  
  Contributor/agent workflow guidance for this repository.

## Usage

### View as a webpage
Open the published GitHub Pages site for this repository domain.

### Import bookmarklets into a browser
1. Open your browser bookmarks manager.
2. Use the import option for bookmarks.
3. Select `My OSINT Bookmarklets.html`.

## Notes

- This repository does not currently use a package/build system (no `package.json`, `pyproject.toml`, `Gemfile`, or `Makefile`).
- Updates are typically direct file edits to static content.
=======
# GmMars Solutions | Proof of Work

**Official website:** [gmmars1.me](https://gmmars1.me/)

This repository is the source for the public GitHub Pages portfolio. Tony Anglin is a developer and CIS student at Lake Michigan College. Python is his primary language. He’s open to development projects and open-source collaboration. The restricted ChatGPT archive is managed separately and is not deployed from this repository.

- [Portfolio](https://gmmars1.me/) — selected work and its evidence status
- [Demo Lab](https://gmmars1.me/demos.html) — browser-only Agent Armor, MarsRAG, and missed-call recovery simulations
- [Public Resources](https://gmmars1.me/resources.html) — selected public learning material
- [Privacy Policy](https://gmmars1.me/privacy.html)

## Preview locally

Run `python3 -m http.server 8000` from the repository root and open `http://localhost:8000/`.

## Publishing and security

Keep private archives, client data, credentials, and internal reports out of this public repository. The homepage and demo lab allow only their exact inline scripts and styles via Content Security Policy hashes. If those blocks change, regenerate the corresponding SHA-256 hashes before publishing. The demos use synthetic examples and make no live service calls.
>>>>>>> origin/main
