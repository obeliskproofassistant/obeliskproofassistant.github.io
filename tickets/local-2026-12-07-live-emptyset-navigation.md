# Verify the deployed EmptySet links and retired context URL

Status: Open

After the [symbol-page release](local-2026-12-07-release-mktd2-symbol-pages.md), open `/generated/MKTD2/outline_mktd2.html` on obeliskproofassistant.github.io. Follow the empty-set symbol to `symbols/emptyset-const.html`, then follow its definition link to `definitions/def_empty_set.html`.

Complete when both links work through the deployed pages, the destination displays the checked definition for EmptySet, and a request to `/generated/MKTD2/context/EmptySet.html` returns HTTP 404. Record the deployment revision, observed URLs and HTTP statuses.
