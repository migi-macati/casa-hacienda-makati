## December 19, 2026 · What can we say about the first six nights?

The candidate homepage now dates the description of upstairs sleeping quarters to the [orphanage’s 1921 account, p. 7](https://archive.org/details/governmentorphan00philrich/page/7/mode/1up). The first 60 girls arrived six days before the [engineer recorded completion of the repairs](https://archive.org/details/acw9791.1917.001.umich.edu/page/153/mode/1up). Their sleeping arrangements during that interval are unknown.

The live deployment of main `e27a975` matched the prepared main build on the homepage and all 97 matrix items. To reproduce the new item-level evidence, run `python scripts/verify-pages-matrix.py /path/to/prepared/main/public MAIN_SHA`. All 15 article and page responses contained the HTML robots directive `noindex,nofollow`. On all 97 direct responses, including the three PDFs, the four headers in `ops/pages-preview-policy.json` were absent. The project robots file returned its disallow rule and the live sitemap returned 404. The matrix records observations, while the independent workflows continue to enforce issue #136.

The December 18 [candidate screen-reader run](https://github.com/migi-macati/casa-hacienda-makati/actions/runs/50242583854) recorded Orca announcing the map link and the 2021 photograph link and verified that Enter opened the photograph. The [successful Pages run](https://github.com/migi-macati/casa-hacienda-makati/actions/runs/47288105529) deployed the earlier homepage. A screen-reader pass on the candidate does not establish that the live site offers that journey.

## December 16, 2026 · Which pages use the archive photographs?

The 82 media paths represent 72 distinct sets of original bytes. Six groups contain identical originals at two or more paths. In particular, the June 2022 coloured Casa Principal image and the October 2023 version used on About have identical source hashes. The watermarked version on the homepage has a different hash. Keep each URL in recovery and review the credit and permitted use of each version.

The matrix now records which of the 16 published HTML pages explicitly reference each media path, the HTML attributes involved and any other path with identical original bytes. The homepage and 15 documents reference 58 paths. The other 24 still return files by direct URL. The standalone 1926 photograph is one such file. The comparison graphic containing a 1926 view appears on the homepage, the Cultural Significance index and article No. 2. This inventory covers links, images, icons and embedded documents in the verified HTML. It makes no claim about external inbound links or reuse permission.

To reproduce, run `python scripts/verify-pages-matrix.py /path/to/prepared/main/public MAIN_SHA` using the offline build described in the README. The verifier checks the live homepage against that build before counting it, as well as checking the bytes and content types of all 97 matrix items. For a reuse decision, distinguish the underlying photograph, the supplied scan, the colourization and the project’s comparison graphic. The original article credits the photographs to Ayala Archives at Filipinas Heritage Library and the colourization to Ronnie Seramines. [FHL’s reproduction terms](https://www.filipinaslibrary.org.ph/terms-and-conditions/) specify use by purpose. A credit, watermark or matching hash cannot establish permission for this site.

The candidate homepage now translates the Spanish label *Casa Principal* as “main house” when readers first encounter the photograph. At 375 and 1280 CSS pixels, the cold home-to-article journey used 16 requests and 1,558,447 body bytes. Live main still returns 404 for the sitemap. The homepage, search index and a direct council-resolution PDF returned 200 without the required preview header.

## December 15, 2026 · Reading the two façades on a phone

The candidate homepage comparison link now lands on the original illustrated figure in Cultural Significance No. 2. A new caption directs readers to the garden path in the view labelled about 1910 and the ground-floor pillars in the 1926 corner view. The labels and photo credits are attributed to the original article. Matching the photographs to the surviving walls still requires evidence. Readers can open the existing full-size comparison or follow the link to the dated Olympia aerial. No new image was acquired or republished.

Served the candidate at the GitHub project path. At 320, 375 and 1280 CSS pixels, the shared fragment placed the comparison below the header. Keyboard activation focused the figure and reached its full-size image and the 2021 aerial in order. The captions appeared in the Chromium accessibility tree. The cold homepage-to-article journey used 16 requests and 1,558,389 body bytes at both measured widths (375 and 1280 px). All 194 distinct internal destinations and fragments on the 16 candidate pages resolved.

Rebuilt deployed main offline and compared all 97 responses. The matrix now records the HTTP content type alongside each matching byte hash: 15 HTML documents, 78 WebP images, one GIF and three PDFs. Reproduce with `scripts/verify-pages-matrix.py` against the Pages-prepared output for the deployed SHA. Live main still serves the previous homepage and returns 404 for the sitemap. The homepage, About, search index and a direct council-resolution PDF lacked the required preview header.

## December 14, 2026 · Finding the town in the 1914 law

Section 1 of [Act No. 2390](https://angkaalaman.com/library/act/2390/) spells the town “San Pedro Macati,” places it in Rizal Province and gives its new name as Makati. The candidate homepage now points readers to that passage alongside the [1995 city charter](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/2719). The statute identifies a municipality. Establishing which part of the estate house survives requires different evidence.

Run `python scripts/compare-published-identities.py` on the verified deployment matrix. The 13 posts and two pages each had the same visible title as their original after whitespace normalization, a working link to that original, and a canonical for the copy on each host. All 13 post dates agreed with the local publication day shown by WordPress. The comparison checks each Pages body against its deployment hash before recording the title and date. Publication dates on the two standalone pages are outside this comparison.

Rebuilt the candidate using 82 hash-verified original media inputs. At the project path the cold homepage-to-article journey used 16 requests and 1,557,813 body bytes at both 375 and 1280 px. Browser checks covered the photo, map, three document guides and citation return focus. The candidate sitemap contained 16 distinct routes. Live main still matched successful Pages deployment [47288105529](https://github.com/migi-macati/casa-hacienda-makati/actions/runs/47288105529). An independent offline rebuild of that main revision matched all 97 deployed document and asset hashes. Its sitemap returned 404. Direct GETs of the homepage, search index and three PDFs returned 200 and HSTS, without X-Robots-Tag, X-Content-Type-Options, Referrer-Policy or X-Frame-Options. The branch policy file describes the required headers. These observations concern the actual HTTP responses.

## December 13, 2026 · The first girls at Casa Quinta

Visually checked the [1921 government pamphlet, printed p. 7](https://archive.org/details/governmentorphan00philrich/page/7/mode/1up) against the [Health Service report for 1917, printed pp. 153–154](https://archive.org/details/acw9791.1917.001.umich.edu/page/153/mode/1up). The pamphlet records the transfer of 60 girls from Hospicio de San José on February 12, 1917 and reports 226 residents at the time of writing. The engineer records completion of the house repairs on February 18 and the separate quarters on June 4. The sequence does not tell us where the girls slept during the six intervening days. Neither record supplies a plan tying those rooms to the walls now visible in Olympia.

The candidate homepage and the corrections alongside Cultural Significance Nos. 7 and 8 link to the relevant printed pages. Both reader links returned HTTP 200. To repeat the source check, open the archive item's original PDF and inspect PDF page 11 of the pamphlet and pages 155–156 of the report, counting the cover as page 1. The downloaded pamphlet has SHA-256 `647470b27dd8d1f8b93b95686096179e2eec624cdc92bfafe6a6bcc882c91873` and the report `fdb3d82542a5d6731d0385b713ab441445cb09e5fcd6bd8eb4465e121a4673cd`.

Built the candidate offline from 82 hash-verified original media files and served it at the GitHub project path. At 375 px, Tab moved between the two named source links in reading order. The cold home-to-article journey used 16 requests and 1,556,870 body bytes at both 375 and 1280 px. Five browser workflows now install their pinned Chromium build using the Ubuntu runner's existing shared libraries. This removes an unrelated package-index refresh that previously interrupted the Gutenberg job before it exercised the site. Browser launch and all existing acceptance assertions remain required.

## December 12, 2026 · Following source notes

Compared the 15 original public WordPress document bodies with live Pages HTML whose bytes match the December 11 migration matrix. All 28 original headings retained their wording and order after whitespace and typography normalization. Original article-body H1s become H2s under the page title. The comparison excludes WordPress sharing and carousel controls and separately identified editorial additions. All 44 numbered notes retained their order, text and working in-page reference and return destinations.

WordPress exposes 29 hyperlinks inside the notes, excluding return links. Pages retains 25 identical destinations and the reviewed publisher URL correction for note 11 in Cultural Significance No. 10. In Cultural Significance No. 12, notes 1, 8 and 9 retain their original URL text but the links to UC Press, UPLB and the archived quarterly report cannot be activated on Pages. The [published WordPress article](https://casahaciendamakati.wordpress.com/2024/10/28/cultural-significance-no-12/) retains the links. Documented the discrepancy without changing the protected article. The comparison does not verify what the linked publishers currently serve.

Run `python scripts/compare-published-notes.py` to refresh the per-document columns. Its nonzero result identifies the three outstanding destination differences. The local project-path browser audit now activates each numbered citation and its return link by keyboard at 375 px and checks that focus returns to the original reference. Manual screen-reader acceptance remains open.

## December 11, 2026 · Shared links and image order

On a direct visit, the sticky header covered the opening of the Olympia aerial photograph and the property records control. The candidate leaves space above both targets. Chromium now checks the top edge and pointer hit at 320, 375 and 1280 CSS pixels. The keyboard route to the photograph and the records disclosure also passed. The cold homepage-to-article journey used 16 requests and 1,556,708 response-body bytes at 375 and 1280 px. The timeline now explains the Jesuit novitiate and the right to collect tribute under an encomienda at first mention. See the [Jesuit formation guide](https://jcapsj.org/become-a-jesuit/a-typical-pattern-of-formation/) and the [Philippine Supreme Court’s historical discussion](https://lawphil.net/judjuris/juri2017/apr2017/gr_218666_2017.html).

Deployed main e27a975 matched successful Pages run 47288105529. An offline rebuild using 82 verified media inputs matched all 97 live asset and document hashes. Across the 15 published document bodies, 61 image occurrences from 54 distinct files matched the original WordPress image order, decoded at mobile width and had nonempty alt text. The source’s related-post carousels supplied 156 additional thumbnails, counted separately as navigation. Counts of zero for the other media describe article-body image use only. They say nothing about usage in links, homepage cards, PDF downloads or other contexts. Rights and manual assistive-technology review remain separate.

To reproduce the matrix columns, run scripts/verify-pages-matrix.py on a clean, Pages-prepared build of deployed main. Serve that build at /casa-hacienda-makati/ and run scripts/compare-published-images.py with that local base URL and, optionally, --chromium. The comparison checks the rendered document hash before accepting its images. The live sitemap still returned 404. Issue #136 continues to require the preview header before changing indexing.

## December 7, 2026 · The address in the SEC decision

Read all nine pages of the three original PDFs by visual inspection and matched their SHA-256 hashes to the pinned media inventory and the three live files. The [SEC listing](https://appointment.sec.gov.ph/decision-2012/sec-adm-case-no-12-12-275-the-revocation-of-the-certificate-of-approval-of-increase-of-capital-stock-of-victorias-milling-company-inc/) confirms case 12-12-275. Page 4 identifies 9126 Sultana Street, corner of Honradez Street, as Victorias Milling’s former business address. The Commission records notice of a move by January 14, 2008. Page 5 lifts the premature revocation order and returns the capital-stock matter to the registration department. The historical corner name is reported as printed. Its relationship to the project’s present-day J.B. Roxas locator requires separate street-history evidence. The decision does not settle property title or the identity of the surviving fabric.

The two 2009 council resolutions authorized the mayor to negotiate and sign, first a lease with an option to buy, then a deed of sale. The May resolution supplies the address and both title numbers. The July resolution gives the number of lots and combined area. Neither scan is an executed deed. All three records have original editorial HTML summaries on the candidate homepage, linked to the scans. No scan was transcribed or added to the repository.

Tested the prepared candidate at /casa-hacienda-makati/. At 375 px a keyboard user can follow the address link, expand the guide and reach each source in order. Chromium exposes all three document numbers and the former street address in its accessibility tree. The homepage now links directly to the existing About photograph at /about/#olympia-walls. Its annotation dates the aerial to July 12, 2021. The mobile keyboard test opens the correct figure and verifies its image, visible date and alternative text. The date describes the observation, not the condition today. The cold home-to-article journey used 16 requests and 1,556,611 body bytes at both 375 and 1280 px. An offline rebuild using the verified original-media cache reproduced all 109 Pages output files byte for byte. Manual screen-reader testing remains open.

Live main e27a975 still matched successful Pages run 47288105529. The sitemap returned 404 and all three live PDF responses lacked the mandatory preview header. Issue #136 retains the November 14 conditional owner authorization. No launch or indexing change.

## December 6, 2026 · WordPress migration and Pages preview

Rebuilt deployed main `e27a975` offline using 82 verified original media inputs. All 97 live response hashes matched the prepared build. At 375 px the 299 nonempty public WordPress paragraphs appeared in order in the rendered main articles and pages after whitespace and typography normalization. Each repeated paragraph must match a later occurrence. The matrix records counts and paragraph numbers for each document. This check does not compare image captions, footnote order or historical claims.

On PR #137 the Olympia map and the comparison of the 1910 and 1926 photographs now have distinct touch targets. The mobile caption sits below the full image. The added project-path browser check follows the photo link by keyboard. Local home-to-article measurements at 375 and 1280 px were 16 requests and 1,554,660 body bytes each.

The December 5 candidate `56534bb` included the heads of #134 and #135. Six of nine Actions passed. Production HTTP, Gutenberg and the visual comparison each failed the required global noindex response-header assertion. On December 6 the live homepage retained its earlier headline, the sitemap returned 404, and a fresh response from /about/ lacked X-Robots-Tag. The conditional authorization in #136 still requires that header during preview. Do not mark these checks passed or enable indexing. Historical identification, third-party rights, PDF alternatives and assistive-technology acceptance require separate evidence.

## GitHub Pages production checkpoint · December 5, 2026

Primary site: https://migi-macati.github.io/casa-hacienda-makati/. Main `e27a975ae54ed0bc5bb4732919f55301beb09022` matched successful Pages run [47288105529](https://github.com/migi-macati/casa-hacienda-makati/actions/runs/47288105529). The project sitemap on that revision returned 404. Live HTML retained meta noindex. The homepage response had no X-Robots-Tag. The project-local robots file does not control the github.io host root. Keep indexing on hold under [the owner's conditional authorization](https://github.com/migi-macati/casa-hacienda-makati/issues/136#issuecomment-6876730032).

All 15 public documents and 82 media responses matched SHA-256 hashes from an independent build of main prepared at the Pages base path. Each media response also matched the deployed integrity manifest. The older checkpoint's pre-Pages HTML hashes differ from these deployed HTML bytes. To reproduce, check out the deployed SHA separately, install from the lockfile, build with the verified original-media cache, and run the Pages preparation command in README. Run `python scripts/verify-pages-matrix.py /path/to/prepared/public MAIN_SHA` in the candidate checkout. Hash agreement establishes delivery, not historical identification, rights, original rendered parity or manual accessibility.

For current main, 244 of 299 nonempty original WordPress paragraph strings were found verbatim after whitespace normalization in mobile Chromium article text. All 299 matched after additionally normalizing Unicode typography, including quotation marks and dashes. This comparison checks paragraph presence, not order, image captions, links or complete visual equality. Reproduce with scripts/compare-published-paragraphs.py against the locally served, byte-verified main build. Original HTML byte hashes include dynamic WordPress markup.

The following entries are historical. Vercel deployment and preview rules in them are retired. Review candidate checks and rendered project-path output, then match a successful Pages deployment to merged main and verify live independently. WordPress remains read-only.

# 2026-10-29 ~12:xx PHT PDF reader-link/fallback QA — CI candidate

**CANDIDATE, NOT YET MERGED OR DEPLOYED.** Baseline main `d3dbbb8301d1389f844a713c24fe52d0ba35b41a`, authenticated production `dpl_66bzez2Rt7DMS3xmE1uCqFyxWzoB` READY exact main. Previous PDF artifact 12870777740 inspected: 3 public PDFs/9 pages, 7 pages with no extractable text; all three lack structure tree and language declaration. New read-only generated-HTML PDF link and embed-fallback accessibility gate with seven fail-closed synthetic mutations; integrate into existing PDF workflow and artifact. This is QA only, not PDF repair, article rewriting, OCR, rights authorization or screen-reader certification. Original WordPress READ-ONLY; four drafts private, 82 media, noindex unchanged. CHM-B040 rejected historical CS12 operation NEVER retry/bypass; this check must not alter that article. Require exact-head CI, reviewed diff, merge and exact-main deployment before SAVED ON MAIN. Highest baseline DEPLOYED, NOT FULLY LIVE_VERIFIED.

---

# 2026-10-29 ~11:33 PHT public PDF accessibility regression gate — CI candidate

**CANDIDATE, NOT YET MERGED OR DEPLOYED.** Baseline main `cfb6e28a48332f94df048d0d052ba2338cb60a65`, authenticated production `dpl_GvQEGpMT2PYfsKWEgHAeujHyBHJx` READY exact main. New read-only `scripts/audit-pdf-accessibility.py`, independent `.github/workflows/pdf-accessibility.yml`, and `ops/pdf-accessibility-inventory-20261029.md` inventory the existing three published PDFs/nine pages and require explicit manual accessibility review. Checks page/text-layer/structure/language indicators, exact public PDF manifest identity and source-byte SHA256; fail on missing/invalid/changed public PDF inventory, preserve JSON artifact. This is **not PDF remediation or WCAG/PDF-UA certification**; no OCR, PDF/source changes, private draft disclosure, original WordPress writes, 82-media source changes, noindex or public launch. CHM-B040 rejected CS12 operation NEVER retry/bypass. Require exact-branch CI, reviewed diff, merge and exact-main production before SAVED ON MAIN. Highest baseline DEPLOYED, NOT FULLY LIVE_VERIFIED.

---

# 2026-10-29 ~10:40 PHT original parcel-C record retrieval — research candidate

**CANDIDATE; NOT MERGED OR DEPLOYED.** Baseline main `a30ce6559e9d272aa4718ce9604a41e78e599859`, authenticated production `dpl_AHUunt9cjYSpbehsmJZz7Z3Dg8Yw` READY exact main. New `ops/1906-parcel-records-access-plan-20261029.md` verifies official LRA certified-title request requirements/fees and DENR-LMB survey-request form requirements; 1906 original plan and modern survey numbers are uninspected/unknown, so no historical building/parcel match. Official *Philippine Reports* vol. 9 is listed without downloadable file on observed E-Library page; third-party court transcriptions are still the examined text. No form, paid CTC, account, email, personal-data submission, image reuse, original WordPress write, public article edit, private-draft write, 82-media change, noindex or launch change. CHM-B040 rejected historical CS12 operation NEVER retry/bypass. Require exact-branch CI, reviewed diff, PR merge and exact-main deployment before marking SAVED ON MAIN. Highest existing state DEPLOYED, not FULLY LIVE_VERIFIED.

---

# 2026-10-29 ~09:40 PHT legal-events homepage feature candidate — pending CI/merge

**CANDIDATE, NOT YET DEPLOYED.** Baseline main `caf6f14935863040cefef3ff0ab6311d84010428`, authenticated Vercel production `dpl_8xGBMYFwVPbh8XTpg5tUJEisVSuE` READY exact main. Proposed rights-safe accessible text-only homepage Events section attributes two legal events (1906-02-19 registration application; 1907-12-21 Supreme Court decision) to *Roxas v. Tuason*, with explicit uninspected source/parcel limits, no modern building identity or completed-transfer claim. Two exact source links and twelve fail-closed mandatory build fixtures; see `ops/heritage-events-feature-20261029.md`. Not full Events acceptance without independent deployed browser QA. Preserve 13 posts+2 pages, 4 private drafts, 82 media, noindex, WordPress read-only, rights/public-launch decisions. CHM-B040 rejected operation NEVER retry or bypass. Full PR CI/preview/review/merge and exact-main deployment required before SAVED ON MAIN.

---

# 2026-10-29 1907 court opinion / parcel identity research candidate — pending CI and merge

**RESEARCH-ONLY CANDIDATE, NOT A PUBLISHED CORRECTION.** Baseline main `0a94c2bb29a2d0746f0980de9371da2ee6e466e9`, authenticated production `dpl_2mJr4whgTfG8Nm1dFcx7SbDd9PWB` READY exact main. Reviewed third-party transcriptions of Supreme Court *Roxas v. Tuason*, G.R. L-3788, decision 1907-12-21 (9 Phil. 408): it recounts a 1906 hacienda registration application and a strong-materials **Casa-Quinta / Casa de Ingenieros** in parcel C with **8,430 sq m including appurtenances**. This is NOT a verified modern Olympia/Poblacion building identity, hospital use, building footprint or 1907 construction date. The modern 2009 6,795 sq m Olympia parcel descriptions have NOT been matched to 1906 parcel C. The original CS No. 5 headline asserts hospital use but its body describes suitability; the annotated 1898 map's creator/date/source remain unknown. New note `ops/1907-casa-quinta-parcel-identity-20261029.md`; no public, rights, drafts, media, noindex or original WordPress changes. CHM-B040 safety-rejected historical CS12 operation remains prohibited, no workaround. Exact-head CI/PR review/merge/production confirmation required before SAVED ON MAIN. Highest baseline DEPLOYED, NOT FULLY LIVE_VERIFIED.

---

# 2026-10-29 hospital map annotation provenance — research candidate pending CI/merge

**RESEARCH-ONLY, NOT A DEPLOYED HERITAGE FEATURE.** Baseline main `069150ef222a037c9391337e87b5ca846f94120f`, production `dpl_UZTVV2yeZ4GKk7yB9b8MZmXUD3ZX` READY exact main. Directly inspected original public CS No. 5 image `cs-5.1.jpg`: red English hospital labels/cross symbols and “MAY 1898” title appear superimposed on a base map. The overlay's creator, production date and archival source are unknown; do not present the annotations as a contemporaneous 1898 Spanish military map or proof of an operational Casa Hacienda hospital. Independently catalogued Gamoneda 1898 and Norris Peters 1898 map editions are **unmatched candidates**, not verified bases. Distinct circa-1899 church-hospital stereoviews do not validate the Casa claim. Direct NHCP Makati marker says 1608 while NCCA derivative displays 1609; preserve directly attributed 1608 pending clarification. New note `ops/1898-hospital-map-annotation-provenance-20261029.md`; no public edits/media/draft/noindex/rights changes, CHM-B040 prohibited. Exact-head CI/preview/merge/deployment required before declaring SAVED ON MAIN. Highest existing state DEPLOYED, not FULLY LIVE_VERIFIED.

---

# 2026-10-29 church-hospital stereoview provenance candidate — pending PR/CI/merge

**RESEARCH-ONLY CANDIDATE, NOT A DEPLOYED FEATURE OR HISTORICAL CORRECTION.** Baseline main `1c06cea01b417c7fb62d376be8b69376ae6f205d`, authenticated production `dpl_B4qoBZdbxcBss7rvEqKsjrGBE5uL` READY exact main. New `ops/church-hospital-stereoview-provenance-20261029.md` cross-checks three institutional catalogue identities: LOC 2012648150 (c1899 albumen stereo card, church hospital), Smithsonian NMAH.AC.0143_ref24224 (Underwood glass interpositive, RSN 26465), and Ortigas Foundation indexed finding aid U250 / SV-00044 (©1899). Same exposure/physical print NOT established; no verified 1898 Casa de Pedro Roxas hospital or Olympia parcel link; Ortigas PDF interior not directly inspected; no reuse rights assumed. No site-content, media, private-draft, WordPress, noindex or launch changes. CHM-B040 rejected operation remains prohibited. Require exact-branch CI, reviewed diff, merge and exact-main deployment before declaring GitHub SAVED ON MAIN. Overall highest state remains DEPLOYED, NOT FULLY LIVE_VERIFIED.

---

# 2026-10-29 source-identity research candidate: 1898 Casa vs c1899 church hospital

**RESEARCH CANDIDATE, NOT A PUBLISHED HISTORICAL CORRECTION.** Main baseline ba0d2924d52382854a856f6aabf36e07d88b879d, authenticated production dpl_DmJKCoavhTysVf8Y8HxixmdQhazn READY exact main. Read-only review of the original public CS No. 5 and Library of Congress catalogue item 2012648150 establishes that the project's 1898 *Casa / House of Pedro Roxas* Spanish field-hospital-map assertion and the LOC's c1899 *San Pedro Macati church* hospital photograph are **different source objects and location claims**. Neither proves the surviving Olympia structure served as a hospital, and the LOC catalogue date is not a verified exposure date. FHL 1910/1926 photo accession metadata remain unverified. New source-critical research note: ops/hospital-photo-identity-20261029.md. No public site edits, image or PDF reuse, private draft exposure, WordPress writes, rights or launch changes. CHM-B040 safety-rejected CS12 operation remains prohibited. Require exact-head CI and merge before treating this research note as saved on main. Highest prior site state DEPLOYED, not FULLY LIVE_VERIFIED.

---

# 2026-10-29 exact-production municipal source browser QA

Production `dpl_2NaGghwqpx5L4yzZ3YNJSKTYmNgz` was authenticated READY at exact main `c5e34064db6e9a23ad87140eab5bb84ea43be343`, with noindex and four private drafts preserved by unchanged source policy. The official Makati City Poblacion source is now included in the published location comparison, with 13 build-level fail-closed fixtures and seven exact-branch workflows SUCCESS from PR #66. This next independent read-only Chromium gate must check all FOUR exact source links, source identity limitations, keyboard focus, 8 desktop/mobile × JS × reduced-motion contexts and ten negative URL fixtures against the already deployed production. The gate's PR branch does not change public content. Historical photo/parcel identity, manual screen reader, media rights and full migration acceptance remain pending. CHM-B040 safety-rejected historical operation must never be retried or bypassed. Highest DEPLOYED, not FULLY LIVE_VERIFIED.

---

# 2026-10-29 official municipal corroboration and verification scope

PR #65 was squash merged as main `f7820b9885486d0c50908f4994983dcbf38b6dc3` and production deployment `dpl_7RXBVxKtDDVRuk9EqK92B5ZaKJah` was READY at that exact SHA. The existing two-location guide passed 8/8 independent production Chromium contexts, but primary archival photograph/parcel identity and manual screen-reader review remain pending. New evidence: Makati City Government's official Barangay Poblacion page explicitly lists Poblacion Park as the former Casa Hacienda site and precursor-Ayala offices (https://www.makati.gov.ph/barangay/poblacion/34). This corroborates the Poblacion account only, not Olympia identity or photograph continuity. Any source addition requires exact-branch build, browser acceptance against updated production, review and exact-main deployment confirmation. No original WordPress writes, new media, private draft changes, noindex/public launch, or third-party rights authorization. CHM-B040 rejected historical CS12 operation remains prohibited. Highest acceptance remains DEPLOYED, not fully LIVE_VERIFIED.

---

# Independent deployed two-location browser QA candidate — 2026-10-29 ~02:xx PHT

**CANDIDATE; NOT YET MERGED OR DEPLOYED.** Baseline main `f06c51ee434818c60c4d1e274562094309941503`, authenticated Vercel production `dpl_5D3ub4wZu8WmXVq4Vrkp9Lvt3sRs` READY exact SHA. This branch adds an independent, read-only Chromium gate for the **already deployed** evidence-limited Olympia/Poblacion homepage comparison. It requires 8 desktop/mobile × JavaScript on/off × reduced-motion contexts, 2 attributed accounts, 3 exact source links, uncertainty and reproduction-rights qualifications, keyboard focus, noindex, 13 article cards, no overflow or embedded media. Eight URL mutation fixtures fail closed; screenshots and JSON artifact are collected. See `ops/heritage-places-live-browser-acceptance-20261029.md`. No new site content or archival image; no original WordPress writes. Full places feature still PENDING original photo accession/parcel and manual screen-reader verification. Must inspect exact-head CI, final diff, preview, merge and exact-main production before release. CHM-B040 safety rejection never retry/bypass; four private drafts, 82 media, noindex and owner rights/public-launch decisions unchanged.

---

# Two-location evidence guide candidate — 2026-10-29 ~01:xx PHT

**CANDIDATE, NOT MERGED OR DEPLOYED AT THIS CHECKPOINT.** Baseline main `9dd62fec63adb68169565c01fb91cb8223749805`, production `dpl_5AkJUB7ZmqWmh48KVCEbGAVANGhg` READY exact main. Text-only, accessible two-location homepage comparison attributes Olympia 9126 Sultana claim to the published original CS No.3 and Poblacion waterfront former offices to Leon M. Mayo's 2011/2018 heritage-planning account. The original CS No.3 already explicitly distinguishes the Poblacion Casa Hacienda; no photo/map identity is resolved. Two source links, one About link, no media or new rights. New 11 fail-closed build tests, `ops/heritage-two-sites-evidence-20261029.md`. Exact-head CI/preview/merge/production QA REQUIRED before counting deployed; even then places feature remains PARTIAL until archival and independent browser review. Four private drafts, 82 media, noindex, WordPress READ-ONLY preserved. CHM-B040 never retry/bypass; rights/public launch owner decisions unchanged.

---

# Independent deployed source-register browser acceptance candidate — 2026-10-29 ~00:xx PHT

**CANDIDATE, NOT MERGED/DEPLOYED AT THIS CHECKPOINT.** Baseline main `71864b11e8331429162478936eba87c468e55529`, authenticated production `dpl_E9YJqygcEntJZaM93hsUE6BMqYjc` READY exact main. New read-only Chromium acceptance for the **already deployed** three-record source register across 1280/375px × JS on/off × reduced-motion on/off (8 contexts), with three exact institutional URLs, one published article link, source-identity/evidence-limit text, keyboard focus, accessible region, noindex, 13 article cards, no media and overflow checks. Six negative URL allowlist fixtures and evidence artifact. This checks live production, not just branch HTML; see `ops/heritage-source-live-browser-acceptance-20261029.md`. Do not count FULLY LIVE_VERIFIED without exact-head CI, artifact inspection, preview, merge and exact-main production confirmation. Original WordPress READ-ONLY, four private drafts, 82 media and noindex preserved. CHM-B040 operation-specific historical safety rejection never retry/bypass. Media rights/privacy and public-launch decisions unchanged. Full sources database, other heritage features, manual screen-reader and original WordPress visual fidelity remain pending.

---

# Independent live timeline browser acceptance candidate — 2026-10-28 ~21:xx PHT

**CANDIDATE, NOT MERGED/DEPLOYED AT CHECKPOINT.** Baseline main `520c3f91c14514e46c391af3178ed1787d8e835c`, authenticated production `dpl_7s4CMDCRdoXPHrmwd5ApZnxD3Sm5` READY exact main. New independent production Chromium timeline gate on 8 desktop/mobile × JS enabled/disabled × reduced-motion preference combinations; exact 4 sourced entries, 4 official NHCP links, noindex, accessible named region, keyboard Tab focus order, no overflow and no unauthorized media. Source URL allowlist self-tests, screenshots and JSON artifact; see `ops/heritage-timeline-live-browser-acceptance-20261028.md`. Must inspect exact-branch CI, preview and final diff before merging. A passing PR gate against baseline production is not evidence of a new feature release; full timeline, six other heritage features and manual screen-reader remain PENDING. Original WordPress READ-ONLY, four private drafts, 82 media and noindex preserved. CHM-B040 operation-specific rejection never retry/bypass. No owner rights or public-launch authorization.

---

# Evidence-led San Pedro Macati homepage timeline candidate — 2026-10-28 ~20:xx PHT

**CANDIDATE, NOT MERGED OR DEPLOYED AT CHECKPOINT.** Baseline main `9b7b4f52cf081a754a32779dae17af6371b29a51`, authenticated production `dpl_76pFjofcsFV8k7M4wMZdK9si86az` READY exact main. Proposed source-attributed homepage section `data-heritage-feature="timeline"` with 1607, 1608, 1620 and 1768, using official NHCP 1937 and 1991 marker inscriptions, clearly distinguishing church/novitiate/estate context from the unproven date of the surviving Olympia structure. No images or PDF derivatives, no new routes, noindex and 13 article cards preserved. New fail-closed build regression test. See `ops/heritage-timeline-evidence-20261028.md`. This is only a first segment: do NOT mark the full timeline or any other six heritage features accepted until independent exact-main deployed browser/source QA. PR CI, preview and merge still required. CHM-B040 restriction, four private drafts, 82 media, WordPress read-only and rights/public-launch owner decisions unchanged.

---

# Independent deployed heritage feature inventory candidate — 2026-10-28 ~19:45 PHT

**CANDIDATE, NOT MERGED/DEPLOYED AT CHECKPOINT.** Baseline main `454279561d2b356e3a1050b6418bdabb9c3cfba5`, production `dpl_7dz7b2dKRUudhTkmJPBNxkE8qJZj` READY exact main. New independent read-only 16-route heritage-feature coverage workflow inventories timeline, people, places, events, sources, maps and then-and-now without confusing article mentions with implemented features. All seven remain **PENDING independent deployed feature QA** until separately verified. CI tests source route closure, noindex, H1 and same-origin HTTP 200, uploads aggregate public-only artifact. See `ops/heritage-feature-coverage-20261028.md`. Must pass full PR CI, inspect actual results, preview and merge before release. Original WordPress READ-ONLY, four private drafts, 82 media and noindex preserved. No media/rights/public launch change; CHM-B040 safety restriction unchanged, never retry/bypass. Highest baseline DEPLOYED exact main, NOT FULLY LIVE_VERIFIED.

---

# Original Newspack carousel behavior and no-JavaScript navigation candidate — 2026-10-28 ~18:45 PHT

**CANDIDATE; NOT MERGED OR DEPLOYED.** Baseline main `e2b1112ba880c02093a2aac2a7b9708609a80e34`, production `dpl_2Xn7QxnFGnCdJtnxWE9cUA6xkXkW` READY exact SHA. Integrated read-only browser behavior audit on the original public WordPress homepage at 1280/375px and reduced/no-preference motion, observing autoplay state/movement over six seconds, pause/next button activation, keyboard Enter, focus and no-JavaScript behavior. No autoplay behavior is presumed; a six-second sample cannot prove autoplay absence. Independently fail closed unless the migrated no-JavaScript homepage exposes all 12 original carousel destinations and retains noindex. Inputs are the existing 12/12 verified published-route and 82-media manifest identity audit. No image reuse, carousel recreation, original WordPress writes, private draft writes, media or public-launch changes. Must pass exact-head CI, inspect artifact, review final diff and preview before merge. CHM-B040 operation-specific historical safety restriction unchanged; never retry/bypass. Original WordPress READ-ONLY, four private drafts, 82 media and noindex preserved. Highest baseline DEPLOYED, NOT FULLY LIVE_VERIFIED. Owner media rights/privacy and separate launch decisions remain open.

---

# Public original carousel media and published destination identity — 2026-10-28 ~17:44 PHT

**CANDIDATE PR #56, NOT MERGED/DEPLOYED AT CHECKPOINT.** Baseline main 5ebe15cb92945813f249933b18a7dd2e7a3ca815, production dpl_B3dt8Fj4ZA6XFUpFwMCrzhed9mmM READY exact SHA. Read-only WordPress carousel source inventory matched 12/12 original image nodes uniquely to already-present 82-asset public media manifest and 12/12 link destinations to published Cultural Significance No. 1–12 routes. Evidence: visual workflow 40666333048 SUCCESS, artifact 12806620743. No new media, rights grants, drafts, WordPress writes, noindex/public launch changes. Existing homepage article cards and article research sidebar provide text-only navigation; global WordPress carousel visual/interaction parity remains open pending owner rights. Six initial exact-head workflows SUCCESS; docs-only final branch CI and preview must pass before merge. Highest baseline DEPLOYED, NOT FULLY LIVE_VERIFIED. CHM-B040 operation-specific historical safety rejection unchanged; never retry/bypass. Four drafts private, 82 media, noindex preserved. Owner rights/attribution/privacy and public launch decisions open.

---

# Original WordPress global carousel parity gap candidate — 2026-10-28 ~16:32 PHT

**PR #55 CANDIDATE, NOT MERGED/DEPLOYED AS OF THIS CHECKPOINT.** Baseline main feba93da522420dbe594df04c08a2b422d0b4fa4; production dpl_71iAV9DCfne8vrZKziBfvD7k7qCe READY exact baseline. Read-only WordPress versus deployed visual-lab candidate cdce4aa739505615aa9954762fa99d039f8a0c37 passed six exact-head GitHub Actions workflows (including visual run 40655221526). Artifact 12800818821 confirms 32/32 original and 32/32 migrated visits HTTP 200; original WordPress has a globally repeated 12-image Newspack carousel on 14/16 routes, absent as a corresponding carousel on migrated routes. Both 3-image and 7-image article galleries remain present. The 32 versus 4 candidate counts over two viewports are heuristic, not interactive parity. See ops/visual-lab-audit-20261028.md for evidence and rights-gated acceptance. Do not restore uncertain-rights media or WordPress autoplay without review. Highest baseline DEPLOYED, NOT FULLY LIVE_VERIFIED. Four drafts private, 82 media, noindex, WordPress READ-ONLY preserved. CHM-B040 operation-specific historical safety rejection unchanged; never retry/bypass. Owner rights/attribution/privacy and separate public-launch decisions remain open. PR #55 requires fresh exact-final-head CI, merge and exact-main production verification before counting as deployed.

---

# Independent deployed no-JS mobile navigation candidate — 2026-10-28 ~15:31 PHT

**CANDIDATE, NOT YET MERGED/DEPLOYED.** Baseline main `52b9cd5ae222b7530b4ab62356be9e4a872aae04`, authenticated production `dpl_FCSGVGQQsAwDhsgJu7MnRvPP1fwb` READY exact SHA. This integrated independent production Chromium gate extends existing production media/browser QA to verify 17 routes at 1280/375px with JavaScript disabled, exact public nav link closure, CSS visibility, mobile toggle, noindex and HTTP 404. Merge only after full PR CI/preview success; do not claim FULLY LIVE_VERIFIED. Original WordPress READ-ONLY, 4 drafts private, 82 media and noindex preserved. CHM-B040 safety restriction unchanged; media rights/privacy/public launch owner decisions remain open.

---

# Native mobile navigation candidate — 2026-10-28 ~14:35 PHT

**CANDIDATE; NOT YET MERGED OR DEPLOYED.** Baseline main `c198e595bb58c28b09b5c2bd70ed5aba00f22f90` and production `dpl_2NbdBMck9ZW5Yfy6WxNgT9s9o8WM` READY exact SHA. Proposed native no-JS mobile navigation across 15 published routes + homepage + 404, with full-build browser gate and noindex preservation. Do not merge without CI and preview success. Highest baseline DEPLOYED, NOT FULLY LIVE_VERIFIED. WordPress read-only, four drafts private, all 82 media, noindex preserved. CHM-B040 safety rejection unchanged. Rights/privacy and separate launch decisions remain with owner.

---

# Original WordPress visual-layout and lab-performance baseline — 2026-10-28 ~13:41 PHT

**CANDIDATE PR #52; not yet merged or deployed.** Exact baseline main `2ab97cb2d2b94716c7bee4fd45a3030e78fa82ed` with Vercel production `dpl_C4hUPufZvzhnNge4LPAvDDLHdoLS` READY and CI SUCCESS. Highest baseline **DEPLOYED, NOT FULLY LIVE_VERIFIED**. New read-only original WordPress versus deployed Chromium visual/layout/lab workflow [40639217278](https://github.com/migi-macati/casa-hacienda-makati/actions/runs/40639217278) **SUCCESS** on branch `0c213e81`: **32/32 original** and **32/32 deployed** public route/viewport visits HTTP 200, 30/32 visible H1 strings match (homepage redesigned), no deployed overflow/broken visible images. Paired public screenshots and JSON [artifact 12794698035](https://github.com/migi-macati/casa-hacienda-makati/actions/runs/40639217278/artifacts/12794698035). Original WordPress has featured image before No.1 title and mobile collapsed navigation; migration places title first and shows wrapped mobile nav. Actual first-long-paragraph widths are ~208px wider in migrated desktop article template, ~8px wider mobile. Lab LCP page-sample p75 204ms desktop/mobile and CLS p75 0 on this single-run unthrottled GitHub Chromium; **NOT real-user Core Web Vitals/INP**. Five existing PR workflows also SUCCESS. Visual/theme/carousel parity remains **unverified** and differences are documented, not automatically treated as content loss. No original WordPress, published content, 82 media, 4 private drafts, rights or noindex changes. CHM-B040 operation-specific safety restriction remains, never retry/bypass. Owner rights/attribution/privacy and separate noindex/public-launch decisions remain open. Merge only after final CI/preview review. Continue hourly until FULL acceptance.

---

# Verified-source offline rebuild candidate — 2026-10-28 ~12:38 PHT

**CANDIDATE; NOT YET MERGED OR DEPLOYED.** Baseline main `ef0f3ec51f7f36c25a5a4a98562ff7bb6348531b`, Vercel production `dpl_3xqPqjtuXnBYwKyDbgLKXeWXtXH3` READY exact SHA, CI SUCCESS. This atomic candidate adds an ephemeral verified original-media cache, an offline second media build from pristine public sources, a byte-for-byte generated-tree comparator, and synthetic fail-closed cache regressions. GitHub Actions must PASS the complete double build before merge. This is an offline **media-input** rebuild with the same installed npm dependencies, not a fully air-gapped package installation or an assertion of historical accuracy or rights. No original WordPress writes, no original media committed, no private draft metadata, and no noindex changes. CHM-B040 safety restriction unchanged. Highest baseline DEPLOYED, NOT FULLY LIVE_VERIFIED.

---

# Verified No. 10 external citation correction — 2026-10-28 ~11:33 PHT

**CANDIDATE, NOT MERGED/DEPLOYED AT TIME OF WRITING.** Baseline main `c1e9a79679f34225b351769e93e20365c0c2c041`, production `dpl_FDLEusGmA7Y6T1CeRfekUhFE5Qxf` READY exact baseline; highest DEPLOYED, NOT FULLY LIVE_VERIFIED. This coherent PR proposes one fail-closed post-restoration href correction to a publisher-verified relocated Pacific Wrecks page, with 12 local synthetic assertions and final build check. Do not claim released until GitHub CI, preview, merge, and exact-main production are independently confirmed. Original footnote archival JSON and WordPress read-only, 4 private drafts, 82 media and noindex preserved. CHM-B040 safety restriction unchanged. Rights/privacy/noindex-public-launch owner decisions unchanged. Continue hourly until FULL acceptance.

---

# Published WCAG Chromium acceptance — 2026-10-28 ~10:40 PHT

**CANDIDATE PR #49 DRAFT; NOT YET MERGED.** Baseline GitHub main `ab1d1deab1beeb87b9d0f26916cdaf587ed4fbc5`, Vercel production `dpl_4fyrgxd9S6yArR4U43SYHtJiPQqs` authenticated READY exact SHA, GitHub CI SUCCESS; highest **DEPLOYED, NOT FULLY LIVE_VERIFIED**. New independent pinned axe-core 4.10.3 WCAG 2.0/2.1/2.2 A/AA Chromium audit scanned homepage + 15 published pages at desktop/mobile (32 scans). Initial run 40622139196 found exactly one serious violation (two 19px PDF download buttons on mobile No.12); global CSS-only 44px target fix and updated pinned stylesheet lock are now proposed on the same draft branch. Full CI rerun pending; WCAG gate now tests the exact generated branch build over loopback rather than stale production. No historical CS12 content edit or safety bypass. Original WordPress READ-ONLY, 4 private drafts, 82 media and noindex preserved. CHM-B040 operation-specific safety restriction remains. Pending visual WordPress/theme/carousel parity, PDF text/tagging, native comments, rights/attribution/privacy decisions, offline reproducibility and full performance/heritage acceptance. Keep hourly automation enabled until FULL acceptance.

---

# Production gallery and security acceptance extension — 2026-10-28 08:41 PHT

**IN PROGRESS; DEPLOYED exact baseline main, NOT FULLY LIVE_VERIFIED.** Latest baseline GitHub main `a785e916dd40b9ca232ed0f9a95a43ab58c8fa60` and authenticated Vercel production `dpl_7gyZJzezVC1W1PCWddcTf44e8xaA` READY exact SHA; GitHub CI SUCCESS. PR #46 delivered two accessible progressive-enhancement galleries (3 + 7 images), passed generated-site Chromium desktop/mobile and independent production HTTP assets, but independent production *interactions* were not yet verified. The current QA change extends the already-required independent production browser/media suite with real live gallery modal/image/keyboard/focus/fallback checks for both viewport sizes, security headers on published routes and homepages, and a noindex 404 regression. **Candidate requires green GitHub Actions and Vercel preview before merge; this note alone is not evidence of test success.**

- **Preserved:** original WordPress READ-ONLY, four private drafts, all 82 source and served media, noindex and robots exclusion; no rights or public-launch authorization. No private draft metadata/associations published. Historical CS12 operation-specific safety restriction CHM-B040 remains; do not retry or bypass.
- **Already verified:** 13 posts + 2 pages published content parity (351 ordered text blocks, 61 inline images), 82/82 deployed media SHA256, 15/15 desktop and mobile production browser, published search privacy, 13 original discussion links, 44 notes. **Still pending:** original WordPress visual/theme/carousel fidelity, native comments, full WCAG/PDF alternatives (3 untagged PDFs, 7/9 pages textless), redirect/external link review, comprehensive performance/security, offline reproducibility and verified heritage features. Owner media rights/attribution/privacy and noindex/public launch decisions remain open.
- **Current work:** CI-gated production gallery interaction + security/404 regression suite. Never interpret READY exact SHA as FULLY LIVE_VERIFIED. Keep hourly automation enabled until full acceptance.

---

# Independent deployed browser and 82 served-media checks — 2026-10-28 04:42 PHT

**IN PROGRESS; DEPLOYED exact main, NOT FULLY LIVE_VERIFIED.** PR #43 merged as `41fb5bfaf3df7d6a20be6f29518527e3ea727c9f`; authenticated production `dpl_DefB5WBwboBZCcsAHGCBiTrwnYbL` READY exact main, Vercel CI SUCCESS, primary alias assigned. No original WordPress, private draft, media source, rights or noindex changes.

- **Independent production verification, new CI gate:** GitHub Actions run `40580139419` SUCCESS against live production URL: all **82/82 served media files** independently fetched and SHA256-matched deployed `media-integrity.json`; **15/15 published routes on desktop and 15/15 on mobile** passed Playwright Chromium actual production-browser checks, including rendered article text versus published search index, noindex, canonical, H1, nonempty image alternatives, viewport overflow, original discussion links, homepage search and zero browser JavaScript exceptions. Robots exclusion remained active. Three synthetic QA assertions PASS. Existing full-build/search-privacy CI also SUCCESS (run `40580139443`). The first browser run was prematurely evaluated before stylesheet load; corrected test waits for CSS and final full run PASSED. This is verified deployed behavior, not original WordPress fidelity.
- **CHM-B006 narrowed further:** independent deployed HTTP/browser/mobile and all 82 served-media bytes now verified for the tested production build. Remaining acceptance includes original WordPress **rendered** 13+2 fidelity, native comments parity, comprehensive WCAG/accessibility (including 3 untagged PDFs), security/performance, redirects/external links, source citations and heritage-feature accuracy. **CHM-B040** remains an operation-specific safety restriction on CS12 correction; do not retry or bypass.
- **Owner decisions still open:** per-asset rights/attribution/privacy and separate noindex/public launch. Preserve original WordPress READ-ONLY, four private drafts, all 82 media and noindex. No private draft metadata or associations in public repository. Keep existing hourly automation enabled until full verified acceptance.

---

# Search privacy source-lock and Chromium gate — 2026-10-28 03:39 PHT

**IN PROGRESS; DEPLOYED exact main, NOT FULLY LIVE_VERIFIED.** PR #42 merged as GitHub main `bdc19526eb58906738eec97d95f77a082e57afde`. Authenticated Vercel production `dpl_HruECRsCq6t9jctiTBbdF9gGtbJM` READY exact main, alias `casa-hacienda-makati.vercel.app`, Vercel CI SUCCESS. This release integrates the coherent 15-route published-source Git blob/CSS lock, fail-closed noindex/article/canonical checks, postbuild index/provenance audit, and mandatory GitHub Actions Chromium computed-CSS gate. No private draft metadata, associations, source media bytes or noindex changes.

- **Full GitHub Actions test evidence:** PR SHA `aa85d0dd8ba2dfb9262d9234f63e9da7ad0846d8`, run `40562982782` SUCCESS; full `npm run build` and Playwright Chromium installed/executed. Search privacy synthetic regressions **14 assertions PASS**, 13 article+2 page source lock PASS, 10 media-provenance regressions PASS, **82/82** original media source bytes verified, 13 WordPress discussion links, 44 source notes, 92 generated images, 475 checked local links, structural audit PASS. Chromium computed CSS **15/15 published documents desktop and mobile PASS**; synthetic CSS-hidden content excluded. Independent local full build still 0.
- **Independent production HTTP after merge:** `/search-index.json` HTTP 200 with 15 unique routes (13 articles+2 pages), `/search-provenance.json` HTTP 200 with 15 routes and SHA256 attestations; one sampled published article HTTP 200 with noindex/H1; `/robots.txt` HTTP 200 `Disallow: /`. This is deployed HTTP spot checking, NOT full deployed-browser/visual parity.
- **CHM-B006 remains narrowed:** Browser CSS gate now passes against generated CI build, but independent production browser/mobile/a11y/console/visual WordPress parity, all 82 served-media bytes, redirects/performance and full acceptance remain outstanding. **CHM-B040 unchanged:** operation-specific historical CS12 GitHub safety rejection; never retry identical rejected operation or bypass.
- **Pending and owner decisions:** rights/attribution/privacy per asset, three inaccessible PDFs, native commenting parity, rendered 13+2 fidelity, full reproducibility without mutable network, security/SEO/links/heritage features. No rights, draft, media, WordPress or indexing changes. Owner authorization still required for rights/privacy classification and separate noindex/public launch. Keep hourly maintenance enabled until FULL verified acceptance.

---

# Independent deployed HTTP acceptance — 2026-10-28 01:37 PHT

**IN PROGRESS; DEPLOYED exact main, NOT FULLY LIVE_VERIFIED.** Authenticated Vercel production `dpl_HhYbqZVvaosNX6pr7dKMamg1ZXak` READY at GitHub main `4fdcaa976153ae6baeee80f0b56a49e12ea5d9f4`, Vercel CI SUCCESS. New independent read-only production HTTP acceptance via authorized Vercel URL fetcher: **15/15 published routes HTTP 200**, noindex and exact canonical, nonempty H1/title, 76 images with nonempty alt, 13 WordPress discussion bridges, 44 restored source notes. Homepage and robots noindex/disallow confirmed. Deployed search index **15 unique published routes** (13 posts+2 pages); media-integrity manifest **82 unique valid-formatted entries**. Four sampled WebP and three PDF URLs HTTP 200, correct content types/signatures, content lengths match integrity manifest; served byte SHA256 **NOT** verified.

- **CHM-B006 NARROWED:** Deployed HTTP access now works legitimately; browser-computed CSS/rendered fidelity, console/mobile/a11y, redirects and actual served media byte parity remain unverified. HTTP-only evidence is not FULL LIVE_VERIFIED and does not verify heritage feature acceptance.
- **CHM-B040 UNCHANGED:** operation-specific GitHub safety restriction on historical CS12 correction; never retry identical rejected operation or bypass.
- **Search/privacy remains priority:** generator still has synthetic unauthorized-route/CSS-hidden/extra-class/missing-noindex fail-open cases. Old route-only branch must not merge alone. Need coherent route/source/build closure, mandatory computed-CSS browser gate, postbuild auditor and reproducible build.
- **Owner decisions:** per-asset media rights/attribution/privacy and separate noindex/public launch. Preserve original WordPress read-only, four private drafts, all 82 media and noindex. See `ops/deployed-http-acceptance-20261028.md` for exact routes, samples and limitations. Keep hourly maintenance enabled until full acceptance.

---

# Current verified checkpoint — 2026-10-28 00:39 PHT

**IN PROGRESS. DEPLOYED exact main, NOT FULLY LIVE_VERIFIED.** PR #40 merged after Vercel preview CI SUCCESS and a reviewed five-file atomic patch. GitHub main `de1413b8dbe2e24fdca667fe83e675f5918da4f1`, Vercel CI SUCCESS; authenticated production `dpl_HySQzEqjUeG8hRSmFETUvDCPUvq2` READY exact main, aliases include `casa-hacienda-makati.vercel.app`. This is a successful build/deployment, **not independent deployed HTTP/browser acceptance**.

- **Original media source provenance strengthened:** Original owner-supplied WXR/TAR hashes previously verified. Public `ops/original-media-provenance.json` pins original source path, byte length, SHA256 for each of the 82 manifest assets without private draft metadata or associations. `scripts/source-media-provenance.mjs` checks manifest closure and rejects byte drift before Sharp conversion. `scripts/bundle-media.mjs` no longer trusts a mutable Vercel mirror. Vercel preview and production logs each confirm **10 synthetic provenance regressions PASS**, **82 original WordPress source responses matching pinned archive bytes**, 115 URL rewrites, 82 output media, and structural QA PASS. Original media bytes remain uncommitted; 82 asset names preserved. This verifies upstream build inputs, **not exact deployed WebP equivalence to the independently recovered originals, media reuse rights, or a reproducible offline build**. Builds still depend on live WordPress source and Sharp 0.35.5.
- **Source/content/accessibility:** 13 posts+2 pages source routes previously matched; 27 previously empty image alternatives corrected in PR #38, and PR #39 supplies 13 WordPress discussion links. Current build confirms 15 search docs, 44 restored notes, 92 images, 475 local links, 16 unique metadata/noindex, and 13 discussion links. Generated logs are not rendered/browser fidelity proof. Four private drafts and noindex preserved; original WordPress READ-ONLY.
- **Search privacy remains highest implementation priority:** Main search has synthetic unauthorized-route, CSS-hidden text, extra-class fallback, and missing-noindex fail-open cases. The old route-only branch diverges and must NOT merge alone. Need coherent route/source closure, browser-computed CSS visibility, postbuild privacy audit and independent reproducible full build before publishing any search changes. No confirmed private draft leak.
- **Genuine blockers:** CHM-B006 independent deployed HTTP/browser/artifact verification; CHM-B040 operation-specific GitHub safety restriction on historical CS12 correction, never retry identical rejected operation or bypass. **Pending:** search integration, 13+2 rendered fidelity, deployed 82 converted-media byte parity, rights/attribution/privacy review, PDF accessibility, comments parity, navigation/mobile/a11y, SEO/redirects/security/performance/links/console and WordPress parity. **Owner decisions:** per-asset rights/attribution/privacy and separate noindex/public launch. Do not disclose private draft metadata or draft-media associations in public GitHub. Keep hourly maintenance enabled until FULL verified acceptance.

---

# Current verified checkpoint — 2026-10-27 23:40 PHT

**IN PROGRESS. DEPLOYED exact main, NOT FULLY LIVE_VERIFIED.** GitHub main `5a1306bf90503a580dd2b2534018caf00e1e3d3e`; Vercel CI SUCCESS; production `dpl_22SPyKKjsDK5RyjUtvQUXJjsoiJi` READY exact SHA, aliases include `casa-hacienda-makati.vercel.app`. PR #38 delivered reviewed descriptive image alternatives and build alt policy; PR #39 delivered the original WordPress discussion bridge for 13 published articles. Both merged with successful preview CI. New exact-main build logs confirm 8 comment-bridge regression cases PASS, 13 original discussion links generated, 82 media bundled, 44 restored source notes, 15 search documents, 92 images, 475 local links, zero undocumented empty image alternatives, and structural audit PASS. This is generated-build evidence, **not** independent deployed HTTP/browser or full comment-form parity.

- **Original source/archive:** Independently verified WXR and TAR SHA256, 13 published posts+2 pages, 4 private drafts, 82/82 original TAR attachment paths and signatures; all original media preserved. Source 15/15 routes and noindex previously checked. Rights, attribution/privacy classification, deployed converted-media bytes, original rendered parity, and accessible PDF text remain unverified. Do not disclose private-draft metadata or media associations.
- **Search privacy:** Existing route-only branch remains unpublished and unsafe alone (initial Oct27 23:35 comparison 1 ahead/4 behind). Main search still has synthetic fail-open and CSS-hidden indexing cases. Need a coherent prebuild source/route SHA, computed-CSS browser gate, postbuild auditor, and independent reproducible full build before publication.
- **Genuine blockers:** CHM-B006 independent deployed artifact/HTTP/browser verification; CHM-B040 earlier operation-specific GitHub safety rejection on CS12 correction (do not retry/bypass). **Pending:** full 13+2 rendered fidelity, 82 deployed media equivalence, rights/alt long descriptions/PDF accessibility, local commenting parity beyond the WordPress bridge, nav/search/mobile/a11y, SEO/redirects/security/reproducible build/performance/links/console and WordPress parity. **Owner decisions:** per-asset media rights/attribution/privacy and separate noindex/public launch.
- **Restrictions:** Original WordPress READ-ONLY; four private drafts, all 82 media and noindex preserved; no Facebook/BetterMakati, draft writes, paid services or safety bypass. Heritage timeline/people/places/events/sources/maps/then-and-now only count when independently DEPLOYED VERIFIED. Keep hourly maintenance enabled until FULL acceptance.

---

# Current verified checkpoint — 2026-10-27 21:45 PHT

**IN PROGRESS.** Latest inspected main `38d0f224248cc52daccb3f18f56f12bb6c41e333`, Vercel GitHub CI SUCCESS, production `dpl_DzFyvtkYu6f41wdkMUDjfFx3H1Vq` READY exact main. Highest **DEPLOYED, not FULLY LIVE_VERIFIED**. Zero open PRs before this audit branch. Unpublished search route-only branch diverged 1 ahead/2 behind; unsafe to publish without a coherent browser-computed CSS/privacy gate.

- **Original exports recovered and byte-verified:** WXR SHA256 `7ca0c47f6435764ceaebb7a2a869546b72d8282c65503dae85bfc9e45a7cd00a`, TAR SHA256 `2b818bcd0fe0035342c5fce4c11477ed4550e726864df0171a040a135cc974a6`. All **82** WXR attachment paths match the **82** TAR regular files; signatures valid; 79 source images decoded. **72 unique payload hashes**, 6 duplicate groups, 10 redundant source copies (22,048,605 bytes). Preserve all 82 paths and bytes; no deletions authorized. The source TAR unavailable statement in the historical checkpoints below is superseded.
- **WordPress/source fidelity:** Oct27 audit `ops/live-wordpress-inventory-audit-20261027.md` is SAVED ON MAIN: 13 published posts+2 pages and 82 source URLs matched; 4 private drafts preserved; zero exported/live comments but 13 original posts had commenting open. Original 269 substantial text blocks: 236 source-prefix matches; 33 largely footnote-related require postbuild/rendered comparison. All 17 pinned source HTML files have noindex; 92 images, 27 empty alt, 44 source-note references. New offline audit `ops/source-archive-integrity-audit-20261027.md` and reproducible `scripts/audit-source-archive.py` are being reviewed on this branch, not yet main.
- **Media/accessibility:** 78 local WebP conversions succeeded under Sharp 0.34.1, not deployed-byte parity with Sharp 0.35.5. Three original PDFs untagged; 7/9 pages textless. Rights, attribution, privacy classification, deployed bytes and rendered/browser acceptance **UNVERIFIED**. No private draft metadata or draft-media associations may be published in GitHub.
- **Genuine blockers:** CHM-B006 independent deployed HTTP/browser/artifact verification and CHM-B040 operation-specific GitHub safety. **Pending:** coherent search privacy/prebuild/footnote/media integration, independent full reproducible build, rendered 13+2 parity, deployed media comparison, alt/PDF accessibility, commenting, navigation, mobile, SEO/redirects, security/performance/links/console and WordPress parity. CS12's completed-acquisition claim lacks documentary support; prior identical GitHub update safety rejection must not be retried or bypassed. **Owner decisions:** per-asset media rights/attribution/privacy and separate noindex/public launch.
- **Restrictions:** Original WordPress READ-ONLY, four drafts private, all 82 media preserved, noindex unchanged. No Facebook/BetterMakati/paid services. READY exact main = DEPLOYED, not fully LIVE_VERIFIED. Heritage features count only when independently DEPLOYED VERIFIED. Keep hourly automation enabled until full verified acceptance.

---

# Current verified checkpoint — 2026-10-24 08:36 PHT

**Status: IN PROGRESS; DEPLOYED, NOT FULLY LIVE_VERIFIED.** This supersedes older snapshot/status language below; retain historical entries for provenance.

- **Main/CI:** `99b47f9a1e27678f363c66ad38bc4602475dc00e`; Vercel GitHub combined status SUCCESS. No open PRs at inspection. Unpublished `fix/search-published-route-allowlist-20261020` branch one ahead/zero behind (two files), **not safe to publish alone**.
- **Production:** `dpl_75jR1C65yqVL8i6WbUAPjyMGRj8r` READY, exact main SHA. Authenticated logs confirm nine-step build succeeded 2026-10-18: 82 bundled media, 115 URL rewrites, 92 image dimensions, 44 restored footnotes, 15 search documents, 475 local links checked. This is existing structural QA, **not** independent HTTP/browser, original-media provenance or full acceptance.
- **Original inventory:** WXR previously verified at 13 published posts + 2 pages + 4 private drafts + 82 attachment records + 0 exported comments. Original media TAR unavailable for independent bytes/provenance; all media rights unverified. Preserve WordPress READ-ONLY, four drafts private, all 82 media, noindex; no Facebook, BetterMakati, paid services or private-draft writes.
- **Search/privacy:** Main generator has synthetic-reproduced unauthorized-route, CSS-hidden text, extra-article-class fallback and missing-noindex fail-open cases. Exact current 15 published source pages retain expected article class/noindex; no confirmed draft leak. Guarded local candidate still needs **mandatory browser-computed CSS gate** and coherent integration; neither deployed. Three draft-associated manifest media entries are unreferenced by published source, with no proven confidential exposure.
- **Editorial/accessibility:** CS12's completed 2009 acquisition claim is unsupported by the cited authorizing resolutions; no deed/title established. Local correction tested, GitHub update_file safety-rejected; do not repeat identical rejected operation or bypass. 27 empty image alt attributes, three PDF accessibility issues, seven WordPress gallery attachment links and missing migrated comment UI remain.
- **Genuine blockers:** CHM-B006 independent deployed artifact/unauthenticated HTTP/browser verification; CHM-B040 operation-specific GitHub safety. **Practical impediments:** incomplete local checkout/original TAR and intermittent local files. **Pending:** coherent prebuild/search/media/footnote QA integration, independent reproducible build, 13+2 rendered fidelity, original 82 media/78 WebP provenance, rights/alt/PDFs, drafts/comments, nav/search, mobile/a11y, SEO/redirects, security/performance/links/console and WordPress parity. **Owner decisions:** individual rights/attribution/privacy and separate noindex/public-launch authorization.
- **Evidence boundary:** READY exact main = DEPLOYED, **not** fully LIVE_VERIFIED. Do not mark timeline/people/places/events/sources/maps/then-and-now as DEPLOYED VERIFIED without independent production evidence. Keep hourly maintenance enabled until full verified acceptance.

---

# Casa Hacienda migration checkpoint

Last inspected: 2026-10-10 (Asia/Manila)
Status: IN PROGRESS; acceptance NOT established.

## Verified
- Vercel production deployment dpl_DfeptNMXQERUReG5WMrjXYAkdsMh is READY for main commit be5461841e26bad72cdf91d4895205b2ad6fa03c.
- package.json builds with `node scripts/bundle-media.mjs` and depends on sharp 0.35.5.
- Production commit message states 82 archival media files are bundled; individual integrity, rights, alt-text and endpoint validation remain unverified.
- Original WordPress archive must remain online; unpublished drafts must stay private.

## Outstanding acceptance
- Compare all 13 published posts and 2 pages against WordPress export for exact text, dates, metadata, links, citations and permalinks.
- Inventory and integrity-test 82 media files; check licensing, attribution, alt text, deployed URLs.
- Verify 4 drafts remain private and investigate comments or missing WordPress data.
- Test full-text search, navigation, responsive layouts, headings, keyboard accessibility, metadata, sitemap, redirects, robots/noindex, security and broken links.
- Benchmark mobile performance and usability against original WordPress site.
- Verify final production commit SHA, rendered pages and endpoints before completion.

## Next action
Inspect existing site source and migration data, then implement highest-priority unblocked improvement on a reviewed branch. Do not lift noindex until content, rights and QA are approved. Record each result here.

## Constraints
Do not modify BetterMakati or Facebook. Never claim complete or error-free without acceptance evidence.

## 2026-10-10 16:21 PHT — heading and metadata fix
- PR #2 https://github.com/migi-macati/casa-hacienda-makati/pull/2 created from fix/page-heading-hierarchy-20261010, head SHA 00b50f29f11cd816ae90e0fad3e9904c3b71c2dd.
- About and Cultural Significance each had two H1 elements; source edits retain the page H1 and demote the WordPress embedded heading to H2. Distinct page titles added. Original historical text preserved.
- Stage: pr_open. Mergeable reported false at creation; do not assume CI failure. Check PR checks and mergeability after GitHub processing; merge only when safe, then verify matching READY production SHA and rendered pages.
- Unfinished: complete content/media verification, full-text search, sitemap/SEO, accessibility, performance, rights review. Keep noindex in place.

## 2026-10-10 — full-text search release
- PR #2 merged as 5a42ae604a9ca6054c767d541a658bf444633d8a and matching Vercel production deployment dpl_Dqyj45YyoqZZMy7LJ6SMxoxruBpZ is READY; rendered-page check remains separate.
- PR #3 https://github.com/migi-macati/casa-hacienda-makati/pull/3 head 6770452c192d0a6c920c2f446adca3c12a3df82d: published-article full-text search index and homepage filter, with summary fallback. Preview dpl_FJNnKHH9G845rRr1DWCHiji1o8KD BUILDING at last check; logs show media bundling underway. Do not merge until checks pass.
- Next: verify preview READY and search-index.json has 13 entries, test a body-only query, then merge PR #3 and verify matching READY production deployment. Continue remaining migration acceptance checks.

## 2026-10-10 — GitHub mutation unblocked
- PR #3 successfully squash-merged into main, SHA 71634857062d42aacc90aa0129e3ea802deff298. Full-text search is merged, not yet production-verified.
- Vercel production deployment dpl_8GzXqF1q6okEm6TmgFXRHFhNxoUH matches this SHA and was INITIALIZING at last check. Verify READY and actual /search-index.json endpoint before declaring published.
- Next: audit and repair article H1 hierarchy, then per-image alt text and attribution. Do not lift noindex until final acceptance.

## 2026-10-10 — article accessibility repair
- Full-text search PR #3 merged as 71634857062d42aacc90aa0129e3ea802deff298; Vercel production deployment dpl_8GzXqF1q6okEm6TmgFXRHFhNxoUH READY and subsequent main deployment dpl_6GYR3c8NTrdvd6tJhf4T3c7Q2KUD READY. Direct search endpoint/browser interaction not yet independently verified.
- PR #4 https://github.com/migi-macati/casa-hacienda-makati/pull/4 fixes duplicate H1 in 12 Cultural Significance posts. GitHub branch files re-fetched: each of 12 has exactly one H1. Barrio Olimpia already had one H1. Preview deployments queued at last check; merge after build READY.
- Pending: audit image alt text and image rights/attribution, source fidelity, comments, original WordPress comparison, browser QA, final SEO/indexing decision.

## 2026-10-10 17:35 PHT — M unblock pass
- Cleared CHM-B001 (PR #4 merge pending): preview Vercel dpl_FhW5jHdTh56fRFo951Df2qB7XniK READY for head 96a43c215e037aadc17e3efbee1ff2aab2571cab. PR #4 successfully merged as 64fa2ec105d985e3b81bc85e66660619ec7b4c1b. Source audit on branch showed one H1 for all 12 affected articles.
- CHM-B002 (pending automated verification, not owner intervention): production deployment dpl_6LmdGm8KGiqAn4gHzDLqgEFGKByK for merge SHA 64fa2ec105d985e3b81bc85e66660619ec7b4c1b was BUILDING. Recheck once on next run, then verify rendered pages.
- No owner action currently required for PR #4. Continue independent image alt-text audit and content fidelity comparison; keep noindex until final approval.

## 2026-10-10 — M production and image audit
- CHM-B002 deployment gate cleared: PR #4 merge 64fa2ec105d985e3b81bc85e66660619ec7b4c1b matched READY production dpl_6LmdGm8KGiqAn4gHzDLqgEFGKByK; newer checkpoint commit dce40d6c94c6e19843f30b3ae1ae1c01a8ffef2f matched READY production dpl_Fx5ViPbz1Nk9EpJWZKKwbx9LbgzB. Rendered-page and browser QA still pending, not conflated with deployment.
- Fresh GitHub source audit of 13 article HTML files: 59 img elements; 39 have missing/empty alt. This is ARTICLE subset only, not whole-site total. Distribution: CS1 1/5, CS2 1/2, CS3 1/2, Barrio Olimpia 7/8, CS4 1/2, CS5 1/2, CS6 1/2, CS7 7/8, CS8 4/5, CS9 1/2, CS10 7/8, CS11 1/6, CS12 6/7. Many blank alt attributes inherited from WordPress; determine which images are decorative versus informative using image context, then supply factual descriptions; avoid guessing subject or attribution from filenames.
- New priority CHM-QA-ALT: contextual visual review and appropriate alt text across articles/pages; separate owner review for uncertain media rights. Continue content fidelity and search endpoint QA. No account-side unblock needed.

## 2026-10-10 17:40 PHT — production verification and accessibility audit
- CHM-B002: RESOLVED at **deployed** stage. Vercel production dpl_6LmdGm8KGiqAn4gHzDLqgEFGKByK READY matches PR #4 merge SHA 64fa2ec105d985e3b81bc85e66660619ec7b4c1b. Current alias production dpl_Fx5ViPbz1Nk9EpJWZKKwbx9LbgzB READY at dce40d6c94c6e19843f30b3ae1ae1c01a8ffef2f, which follows the merge. Alias mapping confirmed by Vercel get_deployment. Rendered-page/browser verification still pending; direct external fetch unavailable in this runtime.
- Latest production build logs confirm 82/82 media bundled (82 from original WordPress archive, zero mirror), 115 WordPress upload URL rewrites, and 13 published articles indexed. This establishes build completion, **not** per-asset HTTP/integrity, rights or accessibility acceptance.
- Accessibility audit of 15 migrated content pages (13 posts, About, Cultural Significance) found 54 image elements with empty alt attributes (none missing alt attributes). These require contextual image-by-image review; do not invent visual descriptions or rights.
- media-manifest.json has 82 entries but only source/path/convert fields; no item-level attribution, rights or alt metadata. Record owner/provenance review separately before lifting noindex.
- CHM-B003: PENDING (tool mutation safety rejection, not an owner-side approval). Homepage JS sets article card.hidden for search filtering, but author CSS .card{display:flex} lacks .card[hidden]{display:none}, so CSS can override UA hidden display and leave filtered cards visible. Created branch fix/archive-search-hidden-cards-20261010 from dce40d6. Proposed single-rule fix: append .card[hidden]{display:none} next to .card selector in public/assets/style.css. Attempted GitHub update_file to that branch was rejected by tool safety checks before execution. No CSS change, commit or PR was made. Do not retry unchanged rejected action; use a permitted independent scoped change or await an eligible retry with fresh context. User wording cannot override safety rejection. Validate behavior in browser after merge.
- WordPress.com site is accessible publicly, but its connected site-scoped MCP access is unavailable without a paid plan; do not purchase a plan. Public pages can support content comparisons. Initial source comparison: Cultural Significance No. 1 text and source links are present in repository; complete machine-checked fidelity is still outstanding.
- NEXT independent work: image-by-image contextual alt audit and source/metadata fidelity checks. Keep WordPress online and noindex in place.

## 2026-10-10 — M unblock of archive search filter
- CHM-B003: mutation blocker CLEARED. Re-fetched existing branch fix/archive-search-hidden-cards-20261010; GitHub update_file succeeded for public/assets/style.css, commit ed6a8b7ba9b57bb6d70f0d15cc97c6e0d999fd07. Added .card[hidden]{display:none} to prevent .card{display:flex} overriding hidden on filtered archive results.
- PR #5 https://github.com/migi-macati/casa-hacienda-makati/pull/5 OPEN; preview dpl_FVkcfTzTTKr2uudVsuN8L179BLR9 QUEUED at check. Pending build gate and browser interaction test; do not claim search behavior verified yet. Merge after preview checks.
- Separate production deployment dpl_FSufQ65q8N8X78MyUbeWLipXaaij for main SHA 6ad727b8703eebf2b1173798bf428bc2ac5ff4b1 was BUILDING. Reconcile once next run.
- No owner intervention needed for CHM-B003. Continue media alt text, attribution and source fidelity work independently; retain noindex.

## 2026-10-10 — M PR #5 release
- Preview dpl_FVkcfTzTTKr2uudVsuN8L179BLR9 READY for ed6a8b7ba9b57bb6d70f0d15cc97c6e0d999fd07; PR #5 merged successfully as 17d8fb00712e75261e0f7e0a378f067e0dba7008. CHM-B003 mutation blocker resolved; CSS hidden-card correction merged.
- Production deployment dpl_3x3Munrx5mAd7n5w4Bp6hMEPKtE7 matches merge SHA but was QUEUED at check. Do not claim deployed or behavior-tested until READY and endpoint/browser verification.
- Contextual media audit begun: CS1 has scanned Labor Evangelica page images with descriptive alt already, but introductory cs-1-crop-1.png has blank alt. Barrio Olimpia gallery links still point to original WordPress attachment pages and seven of eight article images have blank alt. Avoid fabricating descriptions; inspect visual content and distinguish meaningful from decorative images. Image rights remain owner-review dependent.
- Next: verify production PR5 SHA READY; audit and repair gallery links/alt context, source fidelity, and live search behavior. Retain noindex.

## 2026-10-10 20:40 PHT — M unblock and consolidated queue
- CHM-B004 CLEARED: QA PR #6 https://github.com/migi-macati/casa-hacienda-makati/pull/6 created successfully, head e651fa23ca6268d201aae497643432576e04f4cb, preview dpl_9AUL6uvs5ECN4pyrmzQfEKzzChXi READY; merged as 4e9f58b9ce9cf9251d272facc0256a61aa8d3578. Production matching SHA READY and live QA still need confirmation.
- CHM-B005 PENDING: README correction previously rejected. Retry only against fresh main content on a separate scoped branch; automation owns; no owner action established.
- CHM-B006 PENDING: direct rendered-page/browser verification unavailable in prior runs; retry public endpoints and supported browsing; automation owns; no owner action established.
- CHM-B007 PENDING: restore 44 missing footnote targets in five articles (CS1 4, Barrio Olimpia 4, CS10 13, CS11 14, CS12 9). Existing branch fix/restore-cs1-source-notes-20261010 created but article update previously rejected. Re-fetch original WordPress source notes, preserve verbatim citations, repair on branch and add fragment-link QA. Automation owns; no owner action established.
- Rights/attribution and release indexing are OWNER DECISIONS after evidence inventory; retain noindex and original WordPress. Do not publish four drafts.
- Next: confirm QA PR6 production SHA READY; source-accurate footnote restoration and fragment link tests, image context and rights review. Do not claim acceptance.

## 2026-10-10 20:45 PHT — M blocker progress
- PR #6 merge SHA 4e9f58b9ce9cf9251d272facc0256a61aa8d3578 confirmed matching READY production deployment dpl_EvZsgEFGvbRwaNLV3vPdpytgBxeU. Automated QA release deployed; direct browser endpoint QA still pending.
- CHM-B005 mutation CLEARED: created branch docs/correct-media-build-description-20261010 and corrected README's stale statement about WordPress-hosted media. Commit 05b323d77be9cbbd72d3bbe1b9a865c0930017a1, PR #7 https://github.com/migi-macati/casa-hacienda-makati/pull/7 OPEN. Preview dpl_DA2jLwJXEDweyKy7JAo2RAVAR1bA BUILDING; merge after READY.
- Production deployment dpl_ceQzbKe2B1tLfU8qXTX2NR39oE2m for checkpoint-only SHA 67395f2d99dcbbdee7e76be7fd17cf30e67ddd0f reported ERROR; events endpoint returned empty events. Root cause unknown; separate successful QA deployment remains READY. Investigate if repeated.
- CHM-B006 PENDING live-browser verification (automation); CHM-B007 PENDING 44 footnote restorations (automation); owner rights/attribution and indexing approval remain pending. Next: PR7 preview gate and source-accurate footnote repairs. Noindex retained.

## 2026-10-10 20:44 PHT — comprehensive heritage assessment
- New documented baseline on branch audit/comprehensive-heritage-assessment-20261010, file ops/comprehensive-site-assessment-2026-10-10.md, commit 51336c467869558b23cd4ab26a5e0b1f673296a6. Proposed mission, six audiences, ten weighted dimensions, provisional weighted 45.5/100, and 22 prioritized P0/P1/P2 backlog items with observable acceptance criteria. No historical article edits or indexing changes.
- CHM-B008 PENDING: create_pull_request for assessment branch to main rejected by tool safety checks before execution. Branch/file/commit persist. Do not repeat identical rejected request; retry when eligible with fresh context. No owner action established.
- Public Vercel rendered page inaccessible via assessment web tool; WordPress homepage accessible. Thus score is provisional, not real-device or full browser benchmark. Owner approval remains required for rights and indexing.

## 2026-10-10 — Research and 100/100 quality mandate
- Owner sets target 100/100 against the mission-led ten-dimension acceptance framework. This is a verified quality target, not an assertion that historical research is exhaustively complete.
- Assessment branch audit/comprehensive-heritage-assessment-20261010 now includes detailed research coverage audit and ten source/claim/heritage acceptance gates R01–R10, commit a06da349bf7ec0b07048fc47bc7a686c2bf009a5; file ops/comprehensive-site-assessment-2026-10-10.md. PR creation previously blocked as CHM-B008; retry on fresh eligible run.
- Priority research work: complete source inventory, restore 44 citation anchors, claim-to-source matrix, archive/photo provenance, Olympia versus Poblacion evidence, ownership chronology and conservation dossier. Do not claim numerical research completeness before source inventory; keep uncertain interpretations labeled.

## 2026-10-10 21:01 PHT — Google Drive research source inventory
- Inspected 8 additional research subfolders: NHCP journal drafts (5 entries), 2006 Poblacion Cultural Mapping (6), NHCP Visit (16), CS1 (1), CS10 (2), CS11 (1), CS12 (2), FHL restricted (26 TIFFs). Counts include working materials and copies; no unique-source total asserted.
- Read excerpts of main ~55k-character NHCP journal manuscript, CS11 Liberation draft, CS12 Sugar draft and research-design notes; found central location thesis, primary-source references and explicit unresolved ownership/transfer questions. Distinguish draft claims from original documentary proof.
- Branch research/drive-source-register-20261010b created and ops/research-source-register.md committed at a3604d9bcbad96bd6bd9ed5524505ccf47e15ab1. 20 source entries, 10 priority claims and provenance/rights status. PR #8 OPEN: https://github.com/migi-macati/casa-hacienda-makati/pull/8. No public historical copy or restricted images changed.
- Next: verify PR8 checks and merge when eligible; expand source bibliography and claim-to-source crosswalk; restore 44 historical footnotes. Preserve noindex and FHL image restrictions.

## 2026-10-10 22:52 PHT — M unblock pass
- CHM-B010 CLEARED: PR #7 merged as 1e5a2955ac28d67acd6c2ee591106304f257fd4d and PR #8 merged as 3363afd75e793a78f5cf7229ae377f0423aa921b. Vercel production builds dpl_4Ny7j2ubCddiabY5i3gi5CAbH2Mb BUILDING and dpl_3jxRe1MV8Zq7n1JEUEeXKThiN234 QUEUED at last check; READY and rendered verification outstanding.
- CHM-B008 progressed to PR_OPEN: PR #9 https://github.com/migi-macati/casa-hacienda-makati/pull/9, head a06da349bf7ec0b07048fc47bc7a686c2bf009a5. Mergeable false at creation; await processing/checks before merge. Documentation only.
- CHM-B007 PENDING: 44 recovered WordPress footnotes need repository integration and fragment integrity tests. CHM-B009 PENDING: fragment-link QA. CHM-B006 PENDING: live browser/endpoint verification. Automation owns all three; no manual approval established.
- Keep WordPress online and noindex intact; rights/indexing decisions reserved to owner. Migration acceptance not established.

## 2026-10-10 22:53 PHT — M assessment merge
- CHM-B008 CLEARED: PR #9 merged successfully as 8147d475c1cd46ccc268bd76bd2d932ac18aff35; assessment and research gates now in main. Matching READY Vercel production not yet verified.
- PR #7 merge 1e5a2955ac28d67acd6c2ee591106304f257fd4d matched READY production dpl_4Ny7j2ubCddiabY5i3gi5CAbH2Mb. PR #8 deployment dpl_3jxRe1MV8Zq7n1JEUEeXKThiN234 BUILDING; checkpoint deployment dpl_x9Pz4u4MdVPnUmRJg5mHEqKoyNh9 QUEUED at inspection. Live rendered verification outstanding.
- CHM-B007 (44 source footnotes), CHM-B009 (fragment QA), CHM-B006 (live endpoints) remain PENDING; automation owner. Owner rights/indexing approval still reserved. Noindex and WordPress unchanged.

## 2026-10-11 07:17 PHT — M QA unblock
- CHM-B013 CLEARED: PR #10 opened and merged as c8f10308df9893dedf62974243c3001b37cba2a3; fragment QA commands included. Branch preview dpl_24NUSCRL77AXTeR5cF9GXDMr42c4 READY for head 161973b095f1c7e861ebd7cd548d239bb422a6b7. Matching production READY and strict full-site test pending.
- QA audit PR #11 opened and merged as c14cc06bd7e73cd78d0985c6fd0e4dfbb47ca423; branch preview dpl_EznAAZusYYqNZtYAGuxrRLSvE6RJ READY for head ae71ef19498f8535c38ea271c08cf9b1f346e67f. Documentation is merged; fixes to titles/canonicals remain pending CHM-B014.
- CHM-B006 live endpoint verification PENDING; CHM-B007 footnotes display PENDING; CHM-B009 full-site strict citation QA PENDING; CHM-B011 restoration script integration PENDING; CHM-B012 footnote PR PENDING; CHM-B014 article metadata repair PENDING. Automation owner for all; no owner-side approval established. Keep WordPress and noindex unchanged.

## 2026-10-11 07:46 PHT — M footnote PR and conflict
- CHM-B012 PR-creation blocker CLEARED: PR #12 opened https://github.com/migi-macati/casa-hacienda-makati/pull/12 at head 4386c0087f1c45bddfb8bb61fde50ec0234043e9. Vercel status success; preview dpl_6QEpku9sMznKBDFaChpHcsASs8f6 READY. It contains renderer for 31 of 44 footnotes; remaining 13 CS10 not integrated.
- CHM-B017 PENDING: merge_pull_request PR #12 with expected head 4386c008 failed HTTP 405 'Pull Request has merge conflicts'. Stage PR_OPEN; automation owner, no owner approval identified. Next: inspect conflict against main (changed after PR #10/#11), rebase or reconstruct isolated renderer change on current main, retest and merge after checks. Do not retry unchanged merge request.
- CHM-B007 PENDING: full 44 notes published; CHM-B009 PENDING: strict fragment QA; CHM-B006 PENDING: real endpoints; CHM-B011 PENDING: script integration; CHM-B014 PENDING: title/canonical metadata. Noindex and WordPress preserved.

## 2026-10-11 08:43 PHT — M conflict preparation
- PR #12 remains OPEN; latest footnote-renderer branch commit 9c04a4db06d6874cb0d04652c2f23c53c1a35e4e updates package.json to preserve main's audit:fragments and audit:fragments:strict commands alongside restore:footnotes. This does not itself prove conflict resolved. Await fresh Vercel check and GitHub mergeability before merge. CHM-B017 remains PENDING.
- Full 44 source-note data preserved on branches, but only 31 renderer targets demonstrated in preview; 13 CS10 remain unintegrated. CHM-B007/B009/B011/B014/B006 remain PENDING. Automation owner; no owner approval established. WordPress and noindex unchanged.

## 2026-10-11 09:59 PHT — M clean footnote publication
- CHM-B019 CLEARED: PR #13 https://github.com/migi-macati/casa-hacienda-makati/pull/13 created and merged as c4f5f0238d5f723f3807a84f9dfef9e9a4b82b87, head 700115bb39ca5b21eb8b4e59a9c87a5b100d3d8b. Vercel preview dpl_FN2r9nYjXStUX29HfSezvmKe1MLQ READY and GitHub Vercel status success. 43 of 44 source notes render in build; one CS10 note remains. Matching production READY not yet checked; do not mark live verified.
- CHM-B007 PENDING one CS10 note plus full production verification; CHM-B009 PENDING strict all-citation QA; CHM-B006 PENDING live endpoint; CHM-B014 PENDING titles/canonicals; CHM-B018/B020 PENDING reconcile source note and prior rejected mutations. CHM-B017 superseded by successful clean PR #13; old PR #12 may remain conflicted and should be closed only after checking no unique changes remain. Automation owner for technical items; owner rights and noindex approval reserved.

## 2026-10-11 10:57 PHT — M source-note accessibility publication
- CHM-B022 CLEARED: PR #14 https://github.com/migi-macati/casa-hacienda-makati/pull/14 opened and merged as b016c2584d1446800279da589e13ef5834dc406c (head fe208f1cdc4ea6578efaffdc923af07248a572e2). Vercel status success; preview dpl_5zwkvMNudnmTvP6T2z4Vpzgeb5tQ READY. Source-note focus, wrapping and readability CSS merged; matching production READY/live inspection pending.
- Last checked production dpl_2QjhkwgivwuLwE4fcmMx1Zdwambd READY at SHA 6d93721ea5cb3fb87f69b6d8c7b58c2befb416e8, 43 footnotes reported in production build. CHM-B007 PENDING final CS10 note e4aad1e9-67eb-4b5e-bdc4-15b7a2ca59da; CHM-B009 PENDING strict QA; CHM-B006 PENDING live endpoint; CHM-B014 PENDING titles/canonicals. CHM-B017 old conflicted PR #12 superseded by PR #13 and should be reviewed for closure. CHM-B018/B020/B021/B023 remain pending only to extent their specific actions have not been verified cleared; reconcile next run. Automation owner technical items, owner retains rights/noindex decision. WordPress unchanged.

## 2026-10-11 11:41 PHT — M all-blocker sweep
- CHM-B024 CLEARED: PR #15 opened and merged at 79c151f71dbcf4cb250b5bd4b082e932c654a228, head f4d9ce3f5fb56369eb5f81364d369674e326c27d, preview dpl_5NiReThvuPP53s9ocfCrW3B9u6H2 READY, Vercel status success. All 44 notes and strict fragment gate merged; matching production READY and live endpoints still pending CHM-B006/B007.
- CHM-B025 PARTIAL: PR #16 opened for metadata, head bbd5d4a4; Vercel dpl_DRC9qxiJhf9hd8dTG1BrbCPmX3zd READY. Merge returned GitHub HTTP 405 conflict after PR #15. Updated branch package.json at 0e841cd9629dd61a55343a85dbfb14d5eacb4093 to preserve strict fragment gate alongside metadata normalization. Recheck Vercel status and PR mergeability before another merge attempt; no account action identified.
- CHM-B006 pending real live endpoint validation; CHM-B014 pending metadata merge and production; CHM-B017 old PR #12 superseded but closure unverified; CHM-B018/B020/B021/B023 reconcile historical rejected operations against verified new commits rather than claiming cleared without evidence. Other QA gaps: 54 empty image alt, archival media rights/attribution, full browser/mobile/performance testing, draft/comment verification. Automation owns technical tasks; owner retains rights/noindex approval. Preserve WordPress and noindex.

## 2026-10-11 12:00 PHT — M full-blocker recheck
- CHM-B007 deployment subcondition CLEARED: production dpl_CaWbcRZf3ZEjmpMBALqRoqPK5gt6 READY matching PR #15 merge 79c151f71dbcf4cb250b5bd4b082e932c654a228; latest production dpl_3RjHpxMECSqmLdRyo33aJzmXck8f READY matching checkpoint 126e34c545bcf30e4e809ae94af8696c113a19f4. 44-note build strict QA succeeded in preview; rendered live endpoint remains CHM-B006 PENDING. CHM-B007 source-note integration MERGED/DEPLOYED, live verification pending.
- CHM-B025 metadata PR #16 conflict persists from previous HTTP 405; changed package.json on branch to 0e841cd9629dd61a55343a85dbfb14d5eacb4093 to preserve strict QA; deployment dpl_HMWzyYzQ4dwXAS74Xy8Qm4idTyge BUILDING and Vercel status pending at inspection. Do not merge while pending; recheck next run. CHM-B014 PENDING.
- CHM-B017 old PR #12 closure still pending; CHM-B018/B020/B021/B023 need explicit reconciliation with original operations, not presumed cleared. 54 empty alt attributes, image rights/attribution, draft/comment checks, browser/mobile/performance remain. Technical tasks automation-owned; rights/noindex owner-owned. WordPress and noindex preserved.

## 2026-10-11 — M metadata reconciliation attempt
- CHM-B025 PENDING: latest metadata PR #16 build dpl_HMWzyYzQ4dwXAS74Xy8Qm4idTyge ERROR due to branch missing final CS10 source note; do not merge. Alternative clean branch fix/metadata-from-current-main-20261011 created successfully from main; attempt to create scripts/normalize-metadata.mjs on clean branch rejected by OpenAI safety checks before mutation. Exact blocked operation: GitHub create_file scripts/normalize-metadata.mjs branch fix/metadata-from-current-main-20261011. Retry only materially different authorized route; no user approval established. PR #16 remains open. CHM-B017 obsolete PR #12 closure verified previously. CHM-B006 live endpoint pending. Noindex and WordPress preserved.

## 2026-10-11 16:04 PHT — M comprehensive blocker sweep
- CHM-B014/B025/B026 publication CLEARED: PR #17 https://github.com/migi-macati/casa-hacienda-makati/pull/17 merged as 0c3e37db8afa11d8d6aec6c9fc4591f51d34b1b0 from f5d024868f205f0bf12f6cf555ef1151a8c9e65a. Preview dpl_4yPfAaiVhrvCvTep9CybSRkdEkP7 READY, Vercel GitHub status success, 16 unique titles/canonicals, 44 source notes, strict citation audit. Production dpl_A77xpabmJkyivxa5t8m1Jk1ajmBc INITIALIZING at inspection, matching merge SHA; mark deployed only once READY. CHM-B006 real endpoint still pending.
- Obsolete conflicted PR #16 CLOSED successfully, superseded by PR #17; PR #12 previously CLOSED. CHM-B017 CLEARED.
- CHM-B027 PENDING 54 empty alt attributes, image provenance and owner rights/attribution; CHM-B028 PENDING complete WordPress content parity, four drafts, comments, mobile/accessibility/performance; CHM-B029 optional deployment file tree 404, do not infer absent files. CHM-B018/B020/B021/B023 older historical items need evidence-based reconciliation; do not retain as independent blockers if superseded and no unmet acceptance criterion remains. WordPress and noindex unchanged. Next verify matching production READY, live endpoint, and media QA.

## 2026-10-11 19:01 PHT — M all blockers
- CHM-B032 navigation SOURCE REPAIRED: branch fix/cultural-significance-links-20261011 commit 5a4797740ddbc5e640a9c35bef868ad278b7c957; PR #18 https://github.com/migi-macati/casa-hacienda-makati/pull/18 OPEN. Corrected No. 12 heading link from No. 10 to No. 12 and removed empty No. 5 anchor; no historical text changed. Vercel check pending (deployment 4DQqWW9w67n9cs1cGYqquCnnYYTv); merge only after success, then verify matching READY production. No owner action needed.
- CHM-B014/B025/B026 metadata publication CLEARED by PR #17, production dpl_A77xpabmJkyivxa5t8m1Jk1ajmBc READY matching 0c3e37db8afa11d8d6aec6c9fc4591f51d34b1b0. CHM-B017 old PR #12 closed; PR #16 closed. CHM-B027 audit ops/image-accessibility-audit-20261011.md committed e4cec312e9265eca3026f0fed5eefb4e8f3d8059; matching production dpl_9Y6u282jvzuPGxpxH1RDdr16JarM READY. Remaining 54 empty alt attributes, 18 linked empty-alt images, media rights/provenance. CHM-B006 real live endpoint pending; CHM-B028 content/drafts/comments/mobile/performance pending; CHM-B029 optional file-tree 404; CHM-B030 regression test strengthening pending; CHM-B031 build media external dependency pending. Reconcile CHM-B018/B020/B021/B023 by actual evidence; do not assume open if superseded. WordPress and noindex unchanged.

## 2026-10-11 20:54 PHT — M all unblock sweep
- CHM-B032 navigation correction now committed 1d07ab93747499a5b5912ac517cbc9b5c2aefa5c to PR #18: corrected No. 12 to /2024/10/28/cultural-significance-no-12/ and removed No. 5 empty anchor. New preview dpl_35oc2wD8bRvKpD4dfuzaPpZNCYph BUILDING / Vercel status pending; old failed preview superseded. Do not merge until new CI succeeds.
- CHM-B033 PR creation CLEARED: PR #19 https://github.com/migi-macati/casa-hacienda-makati/pull/19 successfully merged 56f3574fb4a50ac2998482a9ae46e87ad9894c6b after READY preview dpl_74ZK5Z5xGiTP3VqT48s5kAwQa8Ta and successful Vercel status. Production dpl_APjhrgPnpfDtyJVPkuh8t3FV2YjN QUEUED at inspection; mark deployed only once READY matching merge SHA. Noindex retained.
- CHM-B006 live rendered endpoint still pending. CHM-B027 54 empty alt descriptions, 18 linked empty-alt, rights; CHM-B028 content parity/drafts/comments/mobile/performance; CHM-B029 optional deployment file tree; CHM-B030 regression tests; CHM-B031 WordPress-dependent media bundling. Automation owns technical actions, owner only rights and readiness decisions. WordPress preserved.

## 2026-10-12 09:42 PHT — M all publication unblock
- CHM-B032 PR #18 navigation MERGED 4ff0212154744551d67e1d54305b7afaa1b4aee5; correct No. 12 route and remove empty No. 5 link. CHM-B035 PR #20 search 15 published documents MERGED 5ba83e98c69323f3e3b3ae1429b8a422a1817602. CHM-B030 PR #21 independent metadata gate MERGED 3f252b4185b311f258d899ab80ea0a49ce823f72. CHM-B034 PR #22 reduced-motion accessibility MERGED 76f967de6635e39d241f299c71a0bc999143baea. All four source commits had successful Vercel checks before merge. These publication blockers cleared at MERGED stage; do not claim deployed until matching production READY.
- Vercel latest production dpl_E7TXG2NGYReKf6uiciRKS6EhcLhF QUEUED at inspection, matching 76f967de6635e39d241f299c71a0bc999143baea. Intermediate production deployments queued/building. Recheck once; do not confuse preview READY with production READY.
- Remaining CHM-B006 rendered HTTP verification, CHM-B027 54 empty alt and rights/provenance, CHM-B028 browser/mobile/performance, CHM-B029 optional file-tree inspection, CHM-B031 externally fetched 82 media build dependence. Original WordPress and noindex retained; owner rights/indexing decision pending. Earlier parity audit 15/15 normalized body text matched export but live visual/citation/media parity still pending.

## 2026-10-12 11:07 PHT — M all accessibility unblock
- PR #23 https://github.com/migi-macati/casa-hacienda-makati/pull/23 OPEN, head c1d710c8b40001d75cf0534b598dc68c15fc84e9, branch fix/about-photo-alt-20261012. Two contextual About page alt descriptions added, without claiming image rights. Preview dpl_6qHUQv1NRS7BX8X5wesF8xoHhWYu BUILDING, Vercel status pending at inspection; do not merge until CI success. CHM-B027 partially advanced to pr_open; 18 image-only links and remaining empty alts need review, rights owner decision pending.
- Latest production dpl_7ZBoj4zjEXaNWSe7FPawB5fe9cyi READY matching main 54cded1f4478db94b7effc0a9cd4e013f61c61c0; prior PRs #18/#20/#21/#22 deployed. CHM-B006 rendered live HTTP still pending; B028 browser/mobile/performance pending; B029 deployment-file tree inspection optional; B031 82 external media fetches each build. Preserve WordPress and noindex.

## 2026-10-12 11:43 PHT — image accessibility execution
- PR #23 merged 1bcb149a4809333b31cf47838f9ee900e23a6c8e after successful Vercel CI: two contextual alt texts in About. Production dpl_Hgg9Yxgm546CAr7YLFjzd1cAbFRd BUILDING at inspection; not yet deployed.
- PR #24 https://github.com/migi-macati/casa-hacienda-makati/pull/24 OPEN, head 5e90191e68dc86497308e047476b8560517f9996: eleven Cultural Significance image-only links now have accessible names derived from actual destination numbers, No. 8 maps to no-7-2. Preview dpl_EEdWvT4tDY9NqofvEGsUYf3fNfkV QUEUED; merge only after success. CHM-B027 remains open for seven Barrio Olimpia image links, remaining alt reviews and rights/provenance. CHM-B006/B028/B029/B031 remain open. Preserve WordPress and noindex.

## 2026-10-12 17:38 PHT — hourly migration verification and local blockers

- Production READY: dpl_GbQaEJ83UrYKhszAVgwEDpT4x5hZ, matching 7395ab2cc26b85f8990af7cae85cb53373032f75. PR #23 previously merged/deployed. Real HTTP endpoint https://casa-hacienda-makati.vercel.app/ inaccessible to current web inspector and container DNS; CHM-B006 remains pending, no claim of live HTTP success.
- CHM-B036 PENDING: PR #24 head 5e90191e68dc86497308e047476b8560517f9996 Vercel CI success, preview dpl_EEdWvT4tDY9NqofvEGsUYf3fNfkV READY. Merge operation with expected head SHA rejected by safety checks. Highest state pr_open / CI successful; automation retry after changed circumstances; no owner approval demonstrated.
- CHM-B027 PENDING: Barrio Olimpia seven linked-image names committed on fix/olimpia-gallery-link-names-20261012 head 1edb27b54a194457852861bc1ce3cd6881f8e694; Vercel CI success, preview dpl_FdjaFXHfHJp6FJdcF7k19FmwNzmK READY. PR creation rejected by safety checks. Highest state branch_written; other empty alt/rights review pending.
- CHM-B038 PENDING: deterministic SHA-256 media inventory generator scripts/write-media-integrity.mjs committed on feat/deterministic-media-integrity-20261012 at ae445fd5714c0713992ab9a700d53f7d010bd36b. Integration update to package.json rejected; alternate scripts/bundle-media.mjs hook rejected. Generator NOT invoked by build, not deployed; draft PR creation rejected. Automation-owned; next integrate safely and run CI.
- CHM-B037 PENDING: 82-item provenance report and shorter summary creation rejected on docs/media-provenance-audit-20261012. Manifest verified 82 unique paths (78 WebP, 3 PDF, 1 GIF); ownership, credit and rights NOT verified. Automation owns technical inventory; owner decides rights/indexing.
- CHM-B031 PENDING: build fetches 82 media assets from WordPress/mirror, still external-dependent; checksum source authenticity unverified.
- CHM-B028 PENDING: live browser/mobile/performance and homepage historical narrative parity. Original WordPress homepage accessible 2026-10-12; introductory narrative and 1831 quotation require evidence-based editorial review. CHM-B029 optional deployment file-tree inspection pending.
- Noindex and original WordPress preserved. Do not infer completion from CI or READY deployment.

## 2026-10-13 07:14 PHT — unblock verification
- PR #27 merged successfully, merge SHA 3012a4ce0080d48a744117490a91d1a6f807b734. Previous merge rejections no longer block source integration.
- Vercel production deployment dpl_DRChQENVqE9z7mZBYKey2cMC83kT matches SHA 3012a4ce0080d48a744117490a91d1a6f807b734; state INITIALIZING at inspection. Do not claim deployed until READY.
- CHM-B038: MERGED, production READY and live verification pending (automation).
- CHM-B031: PENDING; all 82 media still depend on WordPress downloads at clean build (automation).
- CHM-B006: PENDING; direct live HTTP verification (automation).
- CHM-B028: PENDING; 34 empty image alt attributes, contrast, search accessibility, mobile/performance and full source fidelity (automation).
- CHM-B029: PENDING evidence gap; Vercel file tree 404, non-gating if alternative integrity evidence obtained (automation).
- CHM-B037: PENDING provenance inventory (automation), reproduction-rights clearance (owner).
- WordPress and noindex remain unchanged; do not lift indexing without owner approval.

## 2026-10-13 07:17 PHT — all-blocker continuation
- CHM-B038 CLEARED through deployed stage: PR #27 merged SHA 3012a4ce0080d48a744117490a91d1a6f807b734, matching production deployment dpl_DRChQENVqE9z7mZBYKey2cMC83kT READY. Canonical main checkpoint 9c3bd54029f61f567dfe9380880fe4747fc5534d also deployed READY as dpl_CNd9dRggM6EAjWL6YBW1q9mhPFZs. Live HTTP endpoint inspection still pending under B006.
- CHM-B028 ADVANCED: PR #28 https://github.com/migi-macati/casa-hacienda-makati/pull/28 commit f34f363ca1a17b5bf91d5e9ac03d1ff8bffd6b50 improves small-text and focus contrast; Vercel check pending. PR #29 https://github.com/migi-macati/casa-hacienda-makati/pull/29 commit 6f272289ae27f419cd96b2ec6c57fe046c4da4a6 announces search counts and degraded index mode; Vercel check pending. Merge only after success and fresh review.
- CHM-B031 PENDING (automation): clean builds still download 82 media from WordPress; make builds self-contained.
- CHM-B006 PENDING (automation): direct production endpoint checks.
- CHM-B028 PENDING (automation): 34 empty image alt values, article/homepage parity, browser/mobile/speed/security, plus PRs #28/#29.
- CHM-B029 PENDING optional evidence gap (automation): deployment file-tree inspection unavailable.
- CHM-B037 PENDING (automation/owner): 24 archived media files not referenced in current HTML, provenance/rights review; owner approves rights.
- Keep original WordPress and noindex intact pending owner approval. No BetterMakati/Facebook edits.

## 2026-10-13 12:23 PHT — publication progress
- PR #28 merged d21f20deaff14cc71a310027a122aa5e7e47818f after stale-head 409 on earlier expected SHA; latest CSS retains gold accent and separates accessible focus outline. PR #29 merged 7133f86d2fe231cbf90be5550504dbef466095ae. Both had successful Vercel checks before merge.
- Matching production deployments dpl_3LSpSDCGisaBS8DsR4kwjBt9eaav (#28) and dpl_DEdDV5LCsWH9wTVSntaogWHxbwkr (#29) were QUEUED at inspection; do not claim deployed until READY. Live HTTP remains unverified.
- Merge blockers for PRs #28 and #29 cleared; remaining tasks: self-contained media builds, 34 empty alt attributes, article parity, rights/provenance, live endpoint QA and mobile/browser tests. Distinguish pending work from actual tool blockers.

## 2026-10-16 07:44 PHT — unblock verification
- Verified GitHub open PR search: zero. Main commit 8ea68cd74f97c86cdcff55955615738dfc1c3847 has Vercel CI success; production dpl_6YnWsWCXnKQ8P3kuYKtRbrNGueU2 READY matches SHA.
- CHM-B006: live HTTP inspection method unavailable; no production outage demonstrated. Owner: automation; retry with authorized independent HTTP/browser access.
- CHM-B040: prior GitHub writes rejected by tool safety before execution; no account permission failure demonstrated. Owner: automation/tool; retry only on materially changed conditions, not identical requests.
- Pending, not blockers: 33 visually reviewed informative alt descriptions and one decorative alt, media source pinning, dimensions, metadata, comments and browser QA. Owner decisions: media rights and noindex removal. Acceptance not established.
