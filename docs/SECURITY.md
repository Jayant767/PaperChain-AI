# Security notes before real deployment

- Replace JWT_SECRET with a long random secret.
- Use HTTPS, secure cookies or short-lived access tokens and refresh-token rotation.
- Configure strict CORS and rate limits.
- Scan uploaded files, enforce file size/type limits and store outside the web root.
- Add account recovery, email verification, audit logs and deletion controls.
- Do not commit wallet private keys. Use a dedicated test wallet for Sepolia only.
- Do not expose the deployer key in frontend code.
- Add authorization checks and per-user quotas to every endpoint.
- Similarity scores are internal lexical overlap indicators, not plagiarism determinations.
- Quality and novelty outputs are heuristic screening aids, not peer review.
