# Contributing to Passish

Start with the target repository's instructions and use a feature branch. Describe
a concrete problem and desired behavior, provide reproducible synthetic evidence,
and keep changes focused. The platform design preserves O, D, BC, V and phase IDs;
decision acceptance, validation evidence and implementation progress stay separate.

Issues track actionable work; Discussions hold questions and proposals where enabled.
Do not create placeholder Issues for every accepted opportunity. Significant design
changes should use RFCs and accepted decisions should be recorded as ADRs in the
platform monorepo. Maintainers review changes; no contribution authorizes deployment.

Keep private chats, customer data, personal/employer details and credentials out of
public contributions. Follow SECURITY.md for confidential reporting. No AI coauthor
trailers, bot bylines, generated credits or AI attribution may appear in commits or
PR titles/bodies. Preserve real human authorship and existing credit; never invent
signatures or DCO sign-offs. DCO is proposed and not currently enforced.

For this repository run `python3 scripts/check_community.py`; for product code use
the target repository's documented checks. Report commands actually run and remaining
gaps. Documentation uses CC BY 4.0 and verification tooling AGPL-3.0-only here.
The platform core uses AGPL-3.0-only and independent SDKs/clients use Apache-2.0.

Community checks run only on pull requests and cancel superseded runs for the same
PR. The existing Community content checks name and human-authorship policy remain
stable. Python 3.15.3 is the CI baseline; Actions use reviewed stable release tags
(actions/checkout v7.0.1 and actions/setup-python v7.1.0). Verify official releases
before updates; tags are mutable upstream. No push build, package installation,
Pages workflow or deployment is configured here. The runner is explicitly
`ubuntu-26.04`, listed in [supported runner images](https://github.com/actions/runner-images).
