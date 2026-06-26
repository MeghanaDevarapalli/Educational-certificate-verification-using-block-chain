# 🎓 Educational Qualifications Management and Verification System
### Countering Certificate Forgery Using Blockchain Technology

A decentralized application (DApp) that leverages blockchain technology to securely issue, store, and verify educational certificates — eliminating fraud and enabling tamper-proof credential management.

---

## 📌 Table of Contents

- [Abstract](#abstract)
- [Problem Statement](#problem-statement)
- [Proposed Solution](#proposed-solution)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Tech Stack](#tech-stack)
- [Modules](#modules)
- [Installation](#installation)
- [Usage](#usage)
- [Testing](#testing)
- [Future Enhancements](#future-enhancements)
- [References](#references)

---

## Abstract

Traditional paper-based education certificates are vulnerable to loss, tampering, and counterfeiting. This project uses **blockchain technology** to create tamper-proof, decentralized digital records of certificates. Each certificate is stored on the blockchain with a unique digital signature, ensuring authenticity and integrity — verifiable by anyone with appropriate permissions.

---

## Problem Statement

- Paper certificates are easily **forged or lost**
- Verification is slow, manual, and institution-dependent
- No universal, trustless mechanism exists for credential validation

---

## Proposed Solution

A blockchain-based certificate management system where:

- Universities issue and upload certificates to the Ethereum blockchain
- Students access and share credentials securely
- Companies request and verify certificates without involving the issuing institution

---

## Features

- 🔐 **Tamper-proof storage** — certificates stored as immutable blocks on Ethereum
- ✅ **Instant verification** — companies can verify credentials without contacting the university
- 🌍 **Global accessibility** — certificates accessible from anywhere via browser
- 👤 **User-controlled sharing** — students approve or reject company access requests
- 📜 **Audit trail** — all actions are transparently recorded on-chain

---

## System Architecture

The system follows the **Waterfall SDLC model** and consists of three user roles:

```
University (Admin)
    └── Registers students, uploads & updates certificates on blockchain

Student
    └── Views profile & certificates, manages company access requests

Company
    └── Sends access requests, views approved student certificates
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.10.8 |
| IDE | PyCharm |
| Frontend | HTML, CSS, JavaScript |
| Backend Framework | Django |
| Smart Contracts | Solidity |
| Blockchain Interaction | Web3.py |
| Local Blockchain | Ganache |
| OS | Windows 7 / 8 / 10 |

**Hardware Requirements:**
- Processor: Intel i3 or above
- RAM: 8 GB
- Storage: 160 GB HDD

---

## Modules

### 🏫 University (Principal) Module
- Sign up / Login
- Enrol students (stored on blockchain)
- Upload & update certificate credentials
- View all student profiles

### 🏢 Company Module
- Sign up / Login
- Send access requests to students
- View approved student certificates
- Track request status

### 🎓 Student Module
- Login using Student ID
- View personal profile and course details
- Access own certificates
- Approve or reject company access requests

---

## Installation

### Prerequisites

- Python 3.10.8
- PyCharm IDE
- Ganache (local Ethereum blockchain)
- MetaMask or Web3-compatible browser extension

### Steps

**1. Clone the repository**
```bash
git clone https://github.com/your-username/edu-cert-blockchain.git
cd edu-cert-blockchain
```

**2. Install Python dependencies**
```bash
pip install django web3 solidity
```

**3. Install additional packages as needed**
```bash
pip install numpy pandas matplotlib
```

**4. Start Ganache**

Launch the Ganache desktop app and start a local blockchain workspace.

**5. Deploy smart contracts**
```bash
# Compile and deploy Solidity contracts to your local Ganache network
```

**6. Run the Django server**
```bash
python manage.py migrate
python manage.py runserver
```

**7. Open in browser**
```
http://127.0.0.1:8000
```

---

## Usage

1. **University** signs up and logs in → enrolls students → uploads certificates to Ethereum
2. **Student** logs in with their ID → views their certificate → approves/rejects company requests
3. **Company** signs up → sends access request → views certificates after student approval

---

## Testing

| Test Type | Description | Result |
|---|---|---|
| Unit Testing | Validates individual modules (login, enrol, upload) | ✅ Passed |
| Integration Testing | Tests combined module interactions | ✅ Passed |
| Functional Testing | Verifies all business flows end-to-end | ✅ Passed |
| Black Box Testing | Input/output validation without internal knowledge | ✅ Passed |
| White Box Testing | Internal logic and code path validation | ✅ Passed |
| Acceptance Testing | Validates system against user requirements | ✅ Passed |

### Sample Test Cases

| # | Test Case | Input | Expected Output | Result |
|---|---|---|---|---|
| 1 | Company Registration | Name, email, password, address | Registered successfully | ✅ Pass |
| 2 | Company Login (valid) | Email + password | Login success | ✅ Pass |
| 3 | Company Login (invalid) | Wrong password | Login fail | ✅ Pass |
| 4 | University Login (valid) | Email + password | Login success | ✅ Pass |
| 5 | Certificate Upload | Valid file path | Uploaded successfully | ✅ Pass |

---

## Future Enhancements

- 🤖 **Smart contract automation** — auto-issue, renew, or revoke certificates based on predefined conditions
- 🔏 **Decentralized identity (DID)** — give students sovereign control over their credentials
- 🗄️ **Decentralized storage (IPFS)** — store certificate files off-chain with on-chain references
- 🧠 **AI integration** — detect suspicious verification patterns or fraudulent requests
- 🌐 **Global standards** — interoperability across institutions and industries worldwide

---

## References

1. Pop, C., & Stăncescu, R. (2018). Blockchain-based decentralized management of demand in education certificates. *Future Generation Computer Systems*, 86, 1231–1241.
2. Gafurov, I., & Khusanov, R. (2021). Blockchain technology for securing education certificates: A systematic literature review. *Sustainability*, 13(5), 2451.
3. Sari, S., & Celik, E. (2020). An analysis of blockchain technology in education. *Journal of Educational Technology & Society*, 23(4), 129–141.
4. Togou, M. A. M., & Kamsu-Foguem, B. (2021). A blockchain-based approach to secure and verify education certificates. *Sustainability*, 13(8), 4683.
5. Huang, C. H., Wu, C. H., & Chang, C. H. (2021). A blockchain-based system for secure education certificate issuance and verification. *IEEE Access*, 9, 21221–21233.

---

## License

This project is developed for academic purposes. Please contact the authors for usage permissions.
