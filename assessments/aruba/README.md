# aruba healthcheck module

Version 1.0.0 · NTK assessment engine 3.

Products:

- Aruba AOS-CX
- Aruba AOS-Switch / ProCurve
- Aruba Mobility Controller / Conductor
- Aruba ClearPass

These are initial, bounded read-only checks for network acceptance testing, not a compliance certification or proof of every model/firmware release. Missing or unrecognised evidence is reported as unable to assess. Declared configuration does not establish operational reachability.

The module defines command sources, selectors, comparisons, thresholds, guidance and references. Edit it in NTK Administration → Development tools, export locally and test before uploading a revision. SSH commands use one capture group; XML uses a restricted XPath; REST GET uses a dotted JSON field selector. API calls require an authenticated product transport.

Upload edits to this file on main, then use Update modules in the new local NTK build and restart. No release, signing step or GitHub validation job is required for module-only changes. Older app versions retain their previous behaviour. No customer data or credentials belong here.
