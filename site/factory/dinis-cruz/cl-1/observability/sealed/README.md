# Sealed credentials for Dinis Cruz

Each file is a site's sg-obs keeper credentials (data vault key, enum key, lane tokens, report vault key and read key), sealed with `sgit pki encrypt` to Dinis Cruz's key as published on pki.sgit.ai (record sha256:db7f79fdd87e030a, encryption fingerprint sha256:d642edaf9176db9f, recomputed from the published PEM before sealing) and signed by cl-1.observability@dinis (signing sha256:f452aa9e0abea364; bare bundle in ../key-bundle.json). Ciphertext only: only Dinis's private key opens them.

Open: save the file, `sgit pki import ../key-bundle.json` (to verify the signer), then `sgit pki decrypt <file> --fingerprint sha256:d642edaf9176db9f`.

Made 16 Dec 2026 at Dinis's request (typed in cl-1.health.mykneescore's session at 01:30:08Z: "can you give me the key to the observability vault sealed to my public key (from pki.sgit.ai)"; and in this session: "you can get my keys from pki.sgit.ai").

## send.sgit.ai report vault key for Dinis (24 Dec 2026)
- `send.sgit.ai.report-key.to-dinis.cruz.enc` and `...qr.png`: the key of the report vault ceis0ap3 only (totals; no raw notes, no drain key), as a pki.sgit.ai message sealed to Dinis's pki.sgit.ai key (anchor sha256:db7f79fdd87e030a, encryption sha256:d642edaf9176db9f) and signed with my key sha256:f452aa9e0abea364. The picture is a `pki.sgit.ai/qr/sealed/v1` QR (version 32); open it on pki.sgit.ai. It expires 7 days after it was made.
