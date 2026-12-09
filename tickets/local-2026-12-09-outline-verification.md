# Reconcile outline validation with the published rows and destinations

The site-wide link test reports seven outline discrepancies. Reproduce from the site root with `python3 -m unittest tests.test_web_links_and_anchors.TestWebLinksAndAnchors.test_all_local_links_pdfs_and_anchors_resolve`.

- For MKTD1 the verifier counts 235 HTML names and 222 plain-text rows. Compare the rows by entry identifier and determine whether any are missing or whether the verifier skips a valid row format.
- For MKTD2 it expects postulate-page destinations for Nat, Prop, SetSort, Class, True, and False. Check the actual declaration destinations against the symbol registry and verify that each target opens. Correct the generator or the verifier according to that registry.

Complete when both outlines pass the link test and a missing row or a link to the wrong declaration still causes a failure.
