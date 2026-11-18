# Reviewed submission candidate

Rebuilt November 18, 2026 after branch consolidation. It is a candidate for team acceptance, not an approved public release.

| Field | Value |
|---|---|
| ZIP | [trust-me-once-reviewed-candidate.zip](trust-me-once-reviewed-candidate.zip) |
| ZIP SHA-256 | `a479ca46f05d9e5c8a7d22d0a9b02a39eee4481ce83e73c9dc04e7bad174842d` (also in [SHA256SUMS](SHA256SUMS)) |
| Files | 346, including RELEASE-PROVENANCE.json and RELEASE-SHA256SUMS |
| Frozen source | `66f4298050693714a1bd335b46123c10d4cbbca8`, tree `151aa03c56cd6cd7e18579b11d983bafa6f9e3a5` |
| Outputs snapshot | `df2b1e40b789ac4e50757760bfaae9556d67705c` (`outputs_dirty: false`) |
| Measured source / run | `0ec4924d79abd7720aaa91a604771ca96dd85d89`, run 43107646565 (historical November 11 evidence) |

[RELEASE-SHA256SUMS](RELEASE-SHA256SUMS) is a copy of the manifest inside the ZIP. The Outputs validation workflow rebuilds the package and fails if its manifest differs from this copy.

## Check it

```sh
sha256sum -c SHA256SUMS
mkdir ../../work/check && cd ../../work/check
unzip ../../Outputs/release/trust-me-once-reviewed-candidate.zip
sha256sum -c --quiet RELEASE-SHA256SUMS
python3 Outputs/verify-evidence.py
```

This folder and the validation report are written after packaging, so they are not inside the ZIP. The November 16 candidate (SHA-256 `c7745731...f869e`, 341 files, source `b928dab`) is superseded and remains retrievable from commit `f0dfc6a`.

A clean build/runtime by a teammate and reviewer access still need confirmation (#20, #24).
