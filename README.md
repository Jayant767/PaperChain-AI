# PaperChain AI — IEEE Research Paper Classifier & Blockchain Verification

A local-first full-stack research paper analysis platform. It includes a React academic portal, Express API, Python/FastAPI analysis service, MongoDB persistence and a Solidity fingerprint registry for Hardhat / Ethereum Sepolia.

## Features
- Email/password registration and login (bcrypt + JWT).
- PDF, DOCX and TXT upload with temporary-file cleanup.
- IEEE-inspired domain/subcategory classification (transparent taxonomy baseline).
- Keyword extraction, summary, methodology indicator and improvement suggestions.
- Internal library keyword-overlap indicator. This is not a third-party plagiarism database.
- SHA-256 exact-file fingerprinting and smart-contract registration/verification.
- Research library, dashboard charts, compare UI scaffold and blockchain verification UI.

## Requirements
- Node.js 20+ and npm
- Python 3.10+
- MongoDB Community running locally
- Optional: MetaMask and Sepolia test ETH for public testnet deployment

## 1. Configure
Copy `.env.example` to `.env` in the project root. Set a strong `JWT_SECRET`. Keep MongoDB running at `mongodb://127.0.0.1:27017/paperchain`.

## 2. Install dependencies
From the project root:
```bash
npm run install:all
python -m venv ai-service/.venv
# Windows: ai-service\.venv\Scripts\activate
# macOS/Linux: source ai-service/.venv/bin/activate
pip install -r ai-service/requirements.txt
```

## 3. Start the services (four terminals)
Terminal A — Python AI service:
```bash
# activate ai-service virtual environment first
npm run dev:ai
```
Terminal B — API:
```bash
cd backend && npm run dev
```
Terminal C — frontend:
```bash
cd frontend && npm run dev
```
Terminal D — local blockchain (optional until registering):
```bash
cd contracts && npx hardhat node
```
Open http://localhost:5173. API health: http://localhost:5000/api/health. AI health: http://localhost:8000/health.

## 4. Deploy local contract
With the Hardhat node still running, in another terminal:
```bash
cd contracts
npx hardhat run scripts/deploy.js --network localhost
```
Copy the deployed address into root `.env` as `CONTRACT_ADDRESS=0x...`. Restart the backend. The local Hardhat node uses public deterministic development accounts; never use those keys with real funds.

## 5. Sepolia (optional)
Create a dedicated test wallet and obtain Sepolia RPC URL + test ETH. Add `SEPOLIA_RPC_URL` and `DEPLOYER_PRIVATE_KEY` to `contracts/.env` (copy `contracts/.env.example`). Deploy with `npm run deploy:sepolia`. Update root `.env` with the Sepolia RPC URL, chain ID `11155111`, deployed contract address and the same test-only deployer key. Never commit `.env` files.

## API overview
- `POST /api/auth/register` — `{name,email,password}`
- `POST /api/auth/login` — `{email,password}`
- `POST /api/papers/analyze` — multipart `paper` (Bearer token)
- `GET /api/papers` — user's papers and aggregate stats (Bearer token)
- `POST /api/blockchain/register` — `{paperId}` (Bearer token)
- `POST /api/blockchain/verify` — `{sha256}`
- `GET /api/blockchain/transactions` — registered user papers (Bearer token)

## Current implementation boundaries
- Classification is a taxonomy/keyword baseline, not a trained model validated against IEEE Xplore labels. Replace or fine-tune it using a licensed, curated dataset before academic evaluation.
- Quality score is a transparent heuristic and should not be represented as an IEEE acceptance score. Novelty requires a literature corpus and expert review.
- Similarity compares extracted keyword sets against the current user's uploaded library. It is not internet-wide plagiarism detection and is not a plagiarism verdict.
- Two-file comparison API returns shared and unique lexical terms with an overlap percentage. CSV export is available from the research library. PDF report printing uses the browser print dialog; the blockchain certificate downloads as HTML and can be printed to PDF.
- Authentication is a development baseline; harden security before public deployment.

See `docs/ARCHITECTURE.md` and `docs/SECURITY.md`.
