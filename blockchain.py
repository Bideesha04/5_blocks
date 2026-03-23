import hashlib
import json
import datetime
from typing import List

# MERKLE TREE
class MerkleTree:
    def __init__(self, evidence_hashes: List[str]):
        self.leaves = evidence_hashes
        self.root = self._build_tree(evidence_hashes)

    def _sha256(self, data: str) -> str:
        return hashlib.sha256(data.encode()).hexdigest()

    def _build_tree(self, hashes: List[str]) -> str:
        if not hashes:
            return self._sha256("empty")

        if len(hashes) == 1:
            return hashes[0]

        if len(hashes) % 2 != 0:
            hashes.append(hashes[-1])

        new_level = []
        for i in range(0, len(hashes), 2):
            combined = hashes[i] + hashes[i + 1]
            new_level.append(self._sha256(combined))

        return self._build_tree(new_level)

    def get_root(self):
        return self.root

#BLOCK
class Block:
    def __init__(self, index, evidence_list, previous_hash):
        self.index = index
        self.timestamp = datetime.datetime.utcnow().isoformat()
        self.evidence_list = evidence_list
        self.previous_hash = previous_hash
        self.nonce = 0

        evidence_hashes = [e["sha256_hash"] for e in evidence_list]
        self.merkle_root = MerkleTree(evidence_hashes).get_root()

        self.block_hash = self.compute_hash()

    def compute_hash(self):
        data = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "merkle_root": self.merkle_root,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True)

        return hashlib.sha256(data.encode()).hexdigest()

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "merkle_root": self.merkle_root,
            "previous_hash": self.previous_hash,
            "block_hash": self.block_hash,
            "nonce": self.nonce,
            "evidence_list": self.evidence_list
        }

#BLOCKCHAIN
class ForensicBlockchain:
    DIFFICULTY = 2

    def __init__(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis = Block(0, [], "0" * 64)
        self.chain.append(genesis)

    def get_last_block(self):
        return self.chain[-1]

    def mine_block(self, block):
        prefix = "0" * self.DIFFICULTY

        while not block.block_hash.startswith(prefix):
            block.nonce += 1
            block.block_hash = block.compute_hash()

        return block

    def add_block(self, evidence_list):
        new_block = Block(
            len(self.chain),
            evidence_list,
            self.get_last_block().block_hash
        )

        mined_block = self.mine_block(new_block)
        self.chain.append(mined_block)
        return mined_block

    def is_valid(self):
        for i in range(1, len(self.chain)):
            curr = self.chain[i]
            prev = self.chain[i - 1]

            if curr.block_hash != curr.compute_hash():
                return False

            if curr.previous_hash != prev.block_hash:
                return False

        return True

    def print_chain(self):
        for block in self.chain:
            print("\n------------------------")
            print(f"Block {block.index}")
            print(f"Hash: {block.block_hash}")
            print(f"Prev: {block.previous_hash}")
            print(f"Nonce: {block.nonce}")
            print(f"Merkle: {block.merkle_root}")