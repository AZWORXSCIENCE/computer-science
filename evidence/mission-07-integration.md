# Mission 07 — engineering integration record

- Source: owner-provided `AZWORXSCIENCE-ComputerScience-Mission07.zip`; archive SHA-256: `3398afee7598f4fcf350594d4c02e34c249a1379758703f10a966c1da83c3e5e`.
- 53/53 non-empty original UTF-8 files were received. Source SHA-256 by path and changes are in [integration JSON](mission-07-integration.json). Source manifests and their historical research-session claims remain intact; only this engineering record describes our own tests.
- Pinned Core: `e4df870760fdefb39745a0663983d85fba404466`; activation decision: Science `6a3fed786834901d25ef646458331cd5377fcde4`.
- Structural validation: 6/6 Core schema 1.1.0; 36 concepts and 66 edges checked against the central plan, no dependency cycle in the new concept graph; reference keys matched locally, source contents and rights were not reviewed.
- Local execution: 155/155 manifest test rows passed, 0 failed, 0 skipped. See [row results](mission-07-test-results.json). A row may contain multiple assertions. No claim of independent scientific validation.
- Changes: Prose operations were translated into explicit finite test adapters without evaluating strings. Campus graph uses the exact six edges given by source examples and theory; other named graph fixtures use explicit minimal graphs consistent with the supplied test specifications (original inputs do not enumerate every edge). Compound rows run the supplied loop/dataset checks.
- Reproduce: `python -I -B tests/run_cases.py .` (stdlib only); CI additionally checks Core with pinned dependencies. The runner explicitly decodes declared non-finite numeric sentinels and translates supplied prose checks; no text expression evaluation.
- Status: L0, NOASSERTION. Independent scientific review and individual source rights review deferred at the owner's instruction. No new Deep Research, license grant, official release, or material merge authorization. GitHub Actions status is not claimed by this local record.
