# Palo Alto health assessment — preview

One vendor template, with `firewall` and `panorama` product sections. Version 0.1.0
contains 21 firewall and 17 Panorama explicit XML configuration checks. This is
an initial local-app test, **not Nathan's complete health-check parity release**.

The companion NTK preview app bundles 0.1.0. `channel/palo-alto-preview.json` is
an Ed25519-signed 1.0.0 update. Stable support and released applications are not
changed. Installing the preview requires the local app implementation.

## Test the update

1. Settings → Health assessment templates → Run firewall demo.
2. Minimum password length passes: the fictional declaration is 13, threshold 12.
3. Check template update, close and reopen NTK, run the same demo again.
4. The version is 1.0.0 and that rule reports a finding: threshold is now 14.
5. Restore previous template stages the verified previous version for restart.

This example threshold is an editable organisational policy, not a claim that
every PAN-OS account must have a 14-character password.

## Editing

Edit this one `template.json` file. Each product has a label, supported software
major versions, and checks. Rules contain stable ID, title, XML path, operator,
expected value, recommendation, official reference and tags. Supported operators:
`all-equal`, `minimum`, `range`, `distinct-minimum`, `count-minimum`.
Selectors support child/descendant element names and wildcards, not arbitrary
XPath expressions. This initial engine evaluates complete XML only, no executable
code, CLI or API commands are downloaded. Native collectors own read-only access.

Bump `version` and monotonically increase `sequence`; set issued/expiry times.
Sign reviewed JSON using the preview signing key with `sign_preview.py`. The key
is held outside repositories. The public key is pinned in the local app; do not
substitute production support-pack trust. Changing a key requires an app update.

Missing declarations, unavailable XML and unsupported software are unknown, not
passes. Never infer safe deletions, apply configuration or expose raw credentials.
Counts are evidence of configuration declarations, not proof of operational health.
Panorama's own configuration is not a health check of all managed firewalls.

## Remaining parity work

Operational HA, content/subscription dates, sessions/ARP/NDP capacity, CVEs,
certificate expiry, scoped security/decryption/profile/zone-protection analysis,
unused-rule hit windows and paginated system logs remain follow-up work. Broader
CLI/API bindings, product/model variants and per-context policy evaluation are
not enabled in preview engine 1. Missing functionality is not labelled a pass.

Fixtures are fictional, use documentation addresses and contain no secrets.
