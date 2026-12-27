<!-- ABOUTME: Entry point of a public practice repository for GitHub Advanced Security and repository hardening. -->
<!-- ABOUTME: The open pull request is vulnerable on purpose; everything here is fictional. -->

# Secure delivery lab

A personal practice repository. The code is fictional and **deliberately vulnerable in an open pull request**. Don't deploy it, and don't copy that branch.

| Control | Where | What it does here |
|---|---|---|
| Ruleset | [hardening/ruleset-main.json](hardening/ruleset-main.json) | Pull request, passing checks and clean code scanning before a merge; no force push, no bypass |
| Code scanning | CodeQL default setup | Blocks new high and critical security alerts |
| Dependency review | [pull-request.yml](.github/workflows/pull-request.yml) | Fails a pull request that adds a dependency with a known high or critical flaw |
| Secret scanning and push protection | Repository settings | Blocks supported secrets before they reach the repository |
| Dependabot | [dependabot.yml](.github/dependabot.yml) | Alerts, security fixes, and weekly updates after a waiting period |
| Provenance | [release.yml](.github/workflows/release.yml) | Signs where, how and from which commit the package was built |
| Environment | `production` | A person approves, and only `main` may deploy |

Verify a downloaded package:

```bash
gh attestation verify app.tar.gz --repo frankmeds/secure-delivery-lab \
  --signer-workflow frankmeds/secure-delivery-lab/.github/workflows/release.yml
```
