# Smart Contract Auditor

AI-powered Solidity smart contract security auditor using MiMo v2.5 Pro.

## Features

- Scans for reentrancy, overflow, access control, and 10+ vulnerability classes
- CVSS-scored findings with severity ratings
- Vulnerable code highlighting with remediation steps
- Gas optimization suggestions
- Includes sample vulnerable contract for testing
- Dark-themed professional UI

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Access at `http://localhost:5014`

## Architecture

- **Backend**: Flask + MiMo AI (OpenAI-compatible API)
- **Frontend**: Vanilla HTML/CSS/JS, dark theme
- **AI Model**: xmtp/mimo-v2.5-pro

## Usage

1. Paste Solidity source code (or click "Load Sample" for a demo)
2. Click "Audit Contract"
3. Review findings with CVSS scores, impact analysis, and fixes

## API

`POST /audit` — Audit Solidity code
```json
{"code": "pragma solidity ^0.8.0; ..."}
```

Returns structured JSON with audit findings.
