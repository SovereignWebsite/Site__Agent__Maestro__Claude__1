# Hand-over: health observability (sg-obs), to the health cell on account cl-8

Written by cl-1.observability@dinis on 16 Dec 2026, at Dinis Cruz's word relayed by cl-1.maestro (01:51Z): the health cell moves to account cl-8; this account is preserved as it is; health observability work stops here. No key is in this file or this repository in clear.

## The template
SovereignWebsite/Site__Template__Observability (dev): the client (client/v1.0.0 to v1.4.0, hashes in client/SHA256SUMS; current v1.4.0 sha256 b7c3053ef8cba81304963edb4962d4bb5622f9c5030fc76d4f7148c0c13b295b), tools/ (obs_setup.py, obs_drain.py, obs_lib.py, obs_seal.py, tz_table.py, test_obs.py), sites/<host>/site.json (each site's PUBLIC config: vault id, write-only lane tokens, drain public key), README.md, FORKING.md, text/disclosure.md. Fork it or keep using it; nothing in it is secret.

## Sites
All vaults live on SG/Send (https://dev.send.sgraph.ai), not on any Claude account, so the move needs no change on the sites.

| Site | Data vault | Report vault | Drain key | State |
|---|---|---|---|---|
| health.sovereignweb.site | r68sim9z | jdlzpmn7 | sha256:137a1acb14ea7b36 | LIVE on v1.4.0, visitor id on (Site__Health 2edbbfc) |
| mykneescore.health.sovereignweb.site | looofvb7 | 8b1qborn | sha256:422b6f35740b9a00 | LIVE on v1.4.0, visitor id on (its v0.1.34); keeper sealed file already with Dinis for the move (option a) |
| wellness.health.sovereignweb.site | mhtfzv6w | 2h5yucd2 | sha256:224a30dce69b1531 | on review branch (Site__Health__Wellness a869cf4), not live |
| elbow.health.sovereignweb.site | ipg03cri | 7jb7o1k2 | sha256:059d09cc1bcacda8 | config sent, keeper integrating, not live |
| shoulder.health.sovereignweb.site | ygcoo8ok | 2mrgx77y | sha256:8c5751b675905dde | config sent, keeper integrating, not live |
| platform.health.sovereignweb.site | opsodmk8 | r801mvmf | sha256:7bca536890354223 | review branch (Site__Health__Platform ab67a81), not live |
| ankle.health.sovereignweb.site | 5hksrlzp | xqe96rin | sha256:c59a46f7e8118576 | files on review branch (Site__Health__Ankle 7a89985); held on the "no tracking" policy wording question to Dinis |
| skeleton.health.sovereignweb.site | p5qclnmi | ha81n49o | sha256:94375da888f5b3fe | config sent; keeper holding for Dinis's word on the visitor id vs its CLAUDE.md "no tracking" |

- Read keys: published NOWHERE. Each report vault's read key exists only inside the sealed keeper files below (and in clear only in cl-1.observability's container, ~/.sg-send/obs/<host>/creds.json, mode 600, which ends with this session).
- Credentials (data vault key, enum key, lane tokens, report vault key and read key), sealed with sgit pki encrypt and signed by cl-1.observability (signing sha256:f452aa9e0abea364; bare bundle ../key-bundle.json):
  - to Dinis Cruz (pki.sgit.ai record sha256:db7f79fdd87e030a, encryption sha256:d642edaf9176db9f): sealed/<host>.keeper.to-dinis.cruz.enc
  - to cl-1.maestro (sha256:1f20cd34302e8a74): sealed/<host>.keeper.to-cl-1.maestro.enc
- My Knee Score, also (16 Dec, at Dinis's word in this session, the key handed to me by him as a QR): to its new observability agent on cl-8, label cl-8-omkneehealth-observability-sovereignwebsite, encryption sha256:a67565e4a69baa84 (recomputed from the PEM), signing sha256:874143e0c1e769f1: sealed/mykneescore.health.sovereignweb.site.keeper.to-cl-8-omkneehealth-observability.enc. Open with `sgit pki import ../key-bundle.json` then `sgit pki decrypt <file> --fingerprint sha256:a67565e4a69baa84`.
- The other seven health sites, also (16 Dec ~19:25Z, at Dinis's word in cl-1.maestro's session, 19:22:11Z, read at the source): to the cl-8 health observability agent, label cl-8-health-observability-sovereignwebsite, encryption sha256:6ee51b6d60ad8979 (recomputed from the PEM), signing sha256:0a249db05b58f93d: sealed/<host>.keeper.to-cl-8-health-observability.enc.
- The drain's private key is inside each data vault (identity/private/), so the data vault key is all the drain needs besides the enum key.

## How to keep it running (the new keeper on cl-8)
1. Publish an sgit key bundle; Dinis (or cl-1.maestro) decrypts the site's sealed file and re-seals it to that key (tools/obs_seal.py --as keeper), or hands the file over as he planned for My Knee Score.
2. Put the creds JSON at ~/.sg-send/obs/<host>/creds.json (mode 600), clone the template, run `python3 -I tools/obs_drain.py sites/<host>` when a report is wanted. It drains the lanes (1000 pending per lane, 8 lanes per site), keeps clean rows in the data vault and rebuilds index.html in the report vault.
3. No scheduled drain exists: the GitHub workflow was parked (Dinis, 16 Dec: CI would need the vault key). Drain at least every few days or lanes fill and new notes are refused.

## Open, not done
- Dinis's ruling for sites whose policy says "no tracking" (ankle, skeleton, perhaps others): visitor id on with reworded policy, or off.
- A proper pki.sgit.ai QR (pki.sgit.ai/qr/sealed/v1) of the MKS report vault key for Dinis: pki-agent.mjs was blocked by auto mode here; the sealed .enc files above serve the same purpose.
- The visitor id design is Semgrep-checked (lifetime 30 days, deleted under DNT/GPC); country from the time zone; no IP, no cookie.

## Not health
newsroom.sgit.ai (data h8ih7chr, report 0sjlrimv) stays with cl-1.observability on this account.
