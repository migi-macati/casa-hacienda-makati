# Casa Hacienda de San Pedro Macati

This repository contains the **published** historical writings of Casa Hacienda Makati, migrated from its WordPress XML export of October 10, 2026.

The permanent public website is https://casahaciendamakati.github.io/. This repository remains the sole source of truth; the organization repository publishes its main branch automatically. The original WordPress site and https://migi-macati.github.io/casa-hacienda-makati/ remain public legacy gateways to the official site.

## Migration status

- Full text of 13 published posts and 2 published pages copied into their original paths.
- Original publication dates and source-article links preserved.
- The build uses `scripts/bundle-media.mjs` and `media-manifest.json` to bundle 82 archival media assets into its deployment output and rewrite WordPress upload references. These assets are generated at build time, not necessarily committed as individual files in the repository. Their provenance, rights, accessibility descriptions, and deployed integrity remain under review.
- Unpublished draft content, private account details, and comments are not included.
- `noindex` and `robots.txt` prevent premature search-engine indexing during migration review.

The site is static HTML/CSS. GitHub Actions publishes the official website from this repository through the organization Pages repository. The former project Pages address forwards every published HTML route to its counterpart, retaining existing media URLs. No Vercel hosting, secrets or paid WordPress plan are required for publication.
