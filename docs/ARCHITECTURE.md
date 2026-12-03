# Architecture

- React/Vite: academic research portal and dashboards.
- Express API: authentication, file intake, persistence, report data and chain orchestration.
- FastAPI: taxonomy matching, keyword extraction and transparent heuristic quality indicators.
- MongoDB: user records, analysis metadata and history.
- Solidity: stores SHA-256 document fingerprints and registration metadata.

## Data flow
1. Authenticated user uploads PDF/DOCX/TXT.
2. Express stores the upload temporarily, hashes exact bytes with SHA-256 and extracts text.
3. FastAPI returns domain, subcategory, keyword, quality indicator and suggestions.
4. Express compares extracted keywords with the user's existing paper library.
5. MongoDB stores the analysis and hash.
6. User explicitly registers the hash on local Hardhat or Sepolia.
7. Verification recomputes SHA-256 and queries the smart contract.

The raw document is not sent to the blockchain. Hash existence proves only that the same byte sequence was registered, not authorship, publication status, originality or scientific correctness.
