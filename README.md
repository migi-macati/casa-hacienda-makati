# Casa Hacienda de San Pedro Macati

This repository contains the **published** historical writings of Casa Hacienda Makati, migrated from its WordPress XML export of October 10, 2026.

The original WordPress site remains online at https://casahaciendamakati.wordpress.com/ and is the archival comparison source. The designated primary deployment is GitHub Pages: https://migi-macati.github.io/casa-hacienda-makati/. The legacy Vercel deployment is https://casa-hacienda-makati.vercel.app/.

## Migration status

- Full text of 13 published posts and 2 published pages copied into their original paths.
- Original publication dates and source-article links preserved.
- The build uses `scripts/bundle-media.mjs` and `media-manifest.json` to bundle 82 archival media assets into its deployment output and rewrite WordPress upload references. These assets are generated at build time, not necessarily committed as individual files in the repository. Their provenance, rights, accessibility descriptions, and deployed integrity remain under review.
- Unpublished draft content, private account details, and comments are not included.
- `noindex` and `robots.txt` prevent premature search-engine indexing during migration review.

The site is static HTML/CSS and can be deployed on Vercel with the `public` output directory. No secrets or paid WordPress plan are required.
