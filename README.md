# Casa Hacienda de San Pedro Macati

This repository contains the **published** historical writings of Casa Hacienda Makati, migrated from its WordPress XML export of October 10, 2026.

The original WordPress site remains online at https://casahaciendamakati.wordpress.com/ and is the archival comparison source. The new deployment is https://migi-macati.github.io/casa-hacienda-makati/.

## Migration status

- Full text of 13 published posts and 2 published pages copied into their original paths.
- Original publication dates and source-article links preserved.
- The build uses `scripts/bundle-media.mjs` and `media-manifest.json` to bundle 82 archival media assets into its deployment output and rewrite WordPress upload references. These assets are generated at build time, not necessarily committed as individual files in the repository. Their provenance, rights, accessibility descriptions, and deployed integrity remain under review.
- Unpublished draft content, private account details, and comments are not included.
- Preview HTML carries `noindex,nofollow`. The project-path robots file does not govern the github.io host. The live Pages response lacks the global `X-Robots-Tag` required by issue #136, including for direct PDF links. Keep the launch gate open.

GitHub Pages publishes the main branch through .github/workflows/github-pages.yml. Run npm ci, npm run build, then node scripts/prepare-pages.mjs https://migi-macati.github.io/casa-hacienda-makati/ from a clean checkout. Serve the resulting public directory at /casa-hacienda-makati/ for local acceptance. Match the successful Pages deployment to the merged SHA before checking the live site.

## Recover the Pages build

Use two clean checkouts of the same commit, the committed lockfile, and the same Node and npm versions. For the first build, run `npm ci --no-audit --no-fund`. Set `CHM_MEDIA_CACHE_MODE=populate` and `CHM_MEDIA_CACHE_DIR` to a new absolute directory outside either checkout before running `npm run build`. The build verifies each original against the pinned media inventory before caching it. Keep that cache private.

For recovery on the same platform, use the warmed npm cache to run `npm ci --offline --no-audit --no-fund` in the second checkout. Run `npm run build` with `CHM_MEDIA_CACHE_MODE=offline` and the same absolute media cache directory. Run `node scripts/prepare-pages.mjs https://migi-macati.github.io/casa-hacienda-makati/` once in each built checkout. Compare both prepared directories with `python scripts/compare-build-trees.py --first /path/to/first/public --second /path/to/second/public`. The comparison covers every path and byte, including the project-path sitemap. A matching local recovery leaves production verification pending.

After a main deployment, the final Pages workflow job downloads the artifact from the same run. It compares the homepage and all 97 matrix entries with live responses, then checks the search files, robots file, sitemap, frontend assets and the body returned for an unknown URL. To repeat the comparison without deploying, extract that run’s `github-pages` artifact and run `python scripts/verify-pages-matrix.py /path/to/extracted/site MAIN_SHA --verify-release` from the matching checkout. The command refreshes local matrix evidence. HTTP header policy and launch authorization remain separate checks under issue #136.

To check a shared article URL, run `python scripts/verify-shared-routes.py` after refreshing the deployment matrix. For all 15 documents it requests the slashless Pages path with `?ref=archive`, checks the first redirect and compares the destination bytes with the verified document. It also records whether each original WordPress permalink serves HTML directly. A successful Pages redirect and a WordPress-to-Pages handoff are separate observations.
