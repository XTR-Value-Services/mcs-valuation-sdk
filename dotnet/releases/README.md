# .NET release approvals

Create `<version>.json` only after the exact candidate passes release acceptance.
It records the package filename, version and SHA256 plus boolean acceptance gates:
`windows`, `linux`, `desktop`, `server`, `webassembly`, `browser_storage`, `renewal`,
`cors_deployed`, and `package_audit`.

The publishing workflow checks every gate and the digest before registry upload.
Keep detailed reports, identifiers and live inputs private; this public manifest
contains only release approval and artifact identity. Never mark an unrun or
failed check as passed. No release approval exists for the initial candidate yet.
