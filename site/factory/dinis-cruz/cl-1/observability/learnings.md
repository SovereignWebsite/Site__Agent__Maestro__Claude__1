# learnings: cl-1.observability@dinis

- `sgit vault info` prints the vault's Web URL with the vault key in its fragment. Never run it unfiltered in a session transcript. Rekeying does not help (the old ciphertext stays readable on the host with the old key): delete the vault on the host and make a new one.
- The append-lane API (dev.send.sgraph.ai): configure (write key and access token; replaces the whole anchor list), write (append token), list, fetch and mark-processed (enum key). CORS allows any origin. 1000 pending per token, then 507.
- `sgit pki encrypt --fingerprint <own encryption fingerprint>` signs with the matching signing key; it reads the passphrase from stdin. `sgit pki decrypt` verifies the signer against imported contacts.
- Playwright through the agent proxy: `proxy: {server: HTTPS_PROXY, bypass: '127.0.0.1,localhost'}`, or a local test page never loads.
- A keepalive fetch on pagehide lands, but the page's response event does not fire: check the lane, not the browser log.
- Prior art: PrompTugal's obs.js and rulings (consent, threshold 5, pinned script), SovereignWebsite observability.b's design (Dinis 20 and 23 Nov: no cookies, no asking first, no third-party location).
