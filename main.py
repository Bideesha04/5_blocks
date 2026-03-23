from blockchain import ForensicBlockchain
import hashlib

def sha256(data):
    return hashlib.sha256(data.encode()).hexdigest()

bc = ForensicBlockchain()

print("\n Blockchain")
print("=" * 40)

n = int(input("Enter number of blocks: "))

for i in range(n):
    print(f"\nEnter details for Block {i+1}")

    evidence_id = input("Evidence ID: ")
    desc = input("Description: ")

    evidence = [{
        "evidence_id": evidence_id,
        "sha256_hash": sha256(desc)
    }]

    bc.add_block(evidence)

print("\n Blockchain:")
bc.print_chain()

print("\n Validating chain...")
print("Valid:", bc.is_valid())

# Verify evidence
eid = input("\nEnter Evidence ID to verify: ")
desc = input("Enter description again: ")

hash_val = sha256(desc)

found = False
for block in bc.chain:
    for ev in block.evidence_list:
        if ev["evidence_id"] == eid:
            found = True
            if ev["sha256_hash"] == hash_val:
                print("Evidence VALID")
            else:
                print("Evidence TAMPERED")

if not found:
    print("Evidence not found")
