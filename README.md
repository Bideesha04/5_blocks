# 🔗 Forensic Blockchain — Digital Evidence Management System

A Python-based blockchain implementation designed to securely store, hash, and verify digital forensic evidence using Merkle Trees and Proof-of-Work mining.

---

## 📌 Features

- **SHA-256 Hashing** — Every piece of evidence is hashed before storage
- **Merkle Tree** — Evidence within each block is organized into a tamper-evident Merkle Tree
- **Proof-of-Work Mining** — Blocks are mined with a configurable difficulty target
- **Chain Validation** — Full integrity check across all blocks
- **Evidence Verification** — Verify whether a specific evidence entry has been tampered with
- **Genesis Block** — Blockchain is initialized with a secure genesis block

---

## 📁 Project Structure

```
forensic-blockchain/
│
├── blockchain.py        # Core: MerkleTree, Block, ForensicBlockchain classes
├── main.py              # CLI interface to interact with the blockchain
└── README.md            # Project documentation
```

---

## ⚙️ Requirements

- Python 3.7+
- No external libraries required (uses Python standard library only)

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Bideesha04/5_blocks.git
cd 5_blocks
```

### 2. Run the Application

```bash
python main.py
```

---

## Sample Output

```
 Blockchain
========================================
Enter number of blocks: 5

Enter details for Block 1
Evidence ID: EV-26
Description: image

Enter details for Block 2
Evidence ID: EV-19
Description: files

Enter details for Block 3
Evidence ID: EV-57
Description: memory disk

Enter details for Block 4
Evidence ID: EV-49      
Description: documents

Enter details for Block 5
Evidence ID: EV-50    
Description: files

 Blockchain:

------------------------
Block 0
Hash: 0917b34552da92d932489775888cc8c8ee047d4d1315a41fabd30648eeea40fe
Prev: 0000000000000000000000000000000000000000000000000000000000000000
Nonce: 0
Merkle: 2e1cfa82b035c26cbbbdae632cea070514eb8b773f616aaeaf668e2f0be8f10d

------------------------
Block 1
Hash: 00245c145af6d765943b7d42ee7a4ccf711325306894c02e1b697d13aed1c123
Prev: 0917b34552da92d932489775888cc8c8ee047d4d1315a41fabd30648eeea40fe
Nonce: 126
Merkle: 6105d6cc76af400325e94d588ce511be5bfdbb73b437dc51eca43917d7a43e3d

------------------------
Block 2
Hash: 0076057baeea7b0179c891882252a8ce8af3d0242370daa8f273bdf96a51642c
Prev: 00245c145af6d765943b7d42ee7a4ccf711325306894c02e1b697d13aed1c123
Nonce: 466
Merkle: 3d7db37d08f9140fd09f12b9621cd0954b6d56a9d2f357fb2c7f5d62636d2fd1

------------------------
Block 3
Hash: 00c6e559b92761754e741acd6c063607215d28a1dc512024680ea9cefecd3e33
Prev: 0076057baeea7b0179c891882252a8ce8af3d0242370daa8f273bdf96a51642c
Nonce: 0
Merkle: 364e511317be6bf794033125156d5a2ed2744825835d91c94826e845a9ebdcd7

------------------------
Block 4
Hash: 00880a0ed7546663269ae375735fbd835e949aa4283f96644ef810ba1c333715
Prev: 00c6e559b92761754e741acd6c063607215d28a1dc512024680ea9cefecd3e33
Nonce: 127
Merkle: 9b16b44d0e0a5cac4f968befb0b5b5eba913f9ef3dfa1501ed728b6ead72a357

------------------------
Block 5
Hash: 00f4db533b6e587d3769556b943425c9a1120a1183abfee0decb78dfc8aadb7b
Prev: 00880a0ed7546663269ae375735fbd835e949aa4283f96644ef810ba1c333715
Nonce: 315
Merkle: 3d7db37d08f9140fd09f12b9621cd0954b6d56a9d2f357fb2c7f5d62636d2fd1

 Validating chain...
Valid: True

Enter Evidence ID to verify: EV-57      
Enter description again: memory disk
Evidence VALID


 Blockchain
========================================
Enter number of blocks: 2

Enter details for Block 1
Evidence ID: EV-50      
Description: disk

Enter details for Block 2
Evidence ID: EV-44
Description: image

 Blockchain:

------------------------
Block 0
Hash: f967f2f8910bd2600a3a14a21f887e34f39f4801b3673437497ed5c604feb91e
Prev: 0000000000000000000000000000000000000000000000000000000000000000
Nonce: 0
Merkle: 2e1cfa82b035c26cbbbdae632cea070514eb8b773f616aaeaf668e2f0be8f10d

------------------------
Block 1
Hash: 0096d4feb176272c837be8e91a78c8dd1848649b33d5508a19fe838053fadc1a
Prev: f967f2f8910bd2600a3a14a21f887e34f39f4801b3673437497ed5c604feb91e
Nonce: 106
Merkle: 1044dec7206e8d7c9fbb4ae8f766668406d2567fc7fc1a160a9d4700fcf8f8e9

------------------------
Block 2
Hash: 00a4b17b03dbb0ada1b55efbcbba2d8034ad4f318eee979c946ca47523ddcab7
Prev: 0096d4feb176272c837be8e91a78c8dd1848649b33d5508a19fe838053fadc1a
Nonce: 332
Merkle: 6105d6cc76af400325e94d588ce511be5bfdbb73b437dc51eca43917d7a43e3d

 Validating chain...
Valid: True

Enter Evidence ID to verify: EV-44
Enter description again: files
Evidence TAMPERED

---

## 🧠 How It Works

### Merkle Tree
Each block computes a **Merkle root** from the SHA-256 hashes of all evidence items. This allows efficient and secure verification — any tampering with a single piece of evidence changes the root hash, invalidating the block.

### Proof-of-Work
Before a block is added, it is **mined**: the nonce is incremented until the block's hash begins with a required number of leading zeros (default: `DIFFICULTY = 2`). This makes retroactive tampering computationally expensive.

### Chain Validation
The `is_valid()` method checks:
1. Each block's stored hash matches its recomputed hash
2. Each block's `previous_hash` matches the actual hash of the preceding block

### Evidence Verification
Re-hashing the original description and comparing it against the stored hash lets you confirm whether evidence has been modified after submission.

---

## 🔧 Configuration

In `blockchain.py`, you can change the mining difficulty:

```python
class ForensicBlockchain:
    DIFFICULTY = 2  # Increase for stronger proof-of-work (e.g., 4 or 5)
```


