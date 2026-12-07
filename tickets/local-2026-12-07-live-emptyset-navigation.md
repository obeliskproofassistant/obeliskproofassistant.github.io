# Verify the deployed EmptySet links and retired context URL

Status: Verified on the deployed site, 2026-12-07 UTC

After the [symbol-page release](local-2026-12-07-release-mktd2-symbol-pages.md), open `/generated/MKTD2/outline_mktd2.html` on obeliskproofassistant.github.io. Follow the empty-set symbol to `symbols/emptyset-const.html`, then follow its definition link to `definitions/def_empty_set.html`.

Complete when both links work through the deployed pages, the destination displays the checked definition for EmptySet, and a request to `/generated/MKTD2/context/EmptySet.html` returns HTTP 404. Record the deployment revision, observed URLs and HTTP statuses.

GitHub Pages deployed site commit `29e8ae5f9dc825cba954bd00806853cd50177b48`. The two links occurred in order in the live HTML. The destination displayed the statement, proof term and axiom dependencies of `def_empty_set`. [Deployment run](https://github.com/obeliskproofassistant/obeliskproofassistant.github.io/actions/runs/47815245748)

| Live URL on obeliskproofassistant.github.io | HTTP GET |
|---|---|
| `/generated/MKTD2/outline_mktd2.html` | 200 |
| `/generated/MKTD2/symbols/emptyset-const.html` | 200 |
| `/generated/MKTD2/definitions/def_empty_set.html` | 200 |
| `/generated/MKTD2/context/EmptySet.html` | 404 |

The deployed build metadata names prover revision `876bb0a` with a dirty source fingerprint. This navigation check establishes the behavior of that deployment.
