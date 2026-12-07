# Publish the MKTD2 symbol-page correction with its prover changes

Status: Released and verified on 2026-12-07 UTC.

The prover checkout contains the new symbol index and the generated website contains the corrected EmptySet page. The two checkouts also contain unrelated edits. A release needs matching generator and site revisions.

Review the symbol-related changes, including new source files and retired generated paths. Commit the required changes in their respective repositories, regenerate from the recorded prover revision and publish the matching site revision through the usual release process.

Complete when the ticket records both revisions and the successful deployment. The live navigation check is tracked in [Verify the deployed EmptySet links](local-2026-12-07-live-emptyset-navigation.md).

GitHub Pages deployed website revision `a164fc4d3a7a5bca876c8528f4eade779198eb2a` with clean prover revision `40300490622dff3e3f0e0f11d77cc039e3e01059`. Both downloaded theory databases matched their published SHA-256 values, and the kernel pass named the same prover revision. The live outline linked to the empty-set symbol and its definition. The retired context URL returned HTTP 404. [Deployment run](https://github.com/obeliskproofassistant/obeliskproofassistant.github.io/actions/runs/47854489412)
