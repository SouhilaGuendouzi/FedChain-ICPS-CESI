
import json
import random
from datetime import datetime
from Blockchain import Transaction
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
class Block:
  

    def __init__(self, block_number, previous_hash, transactions, entity_id, max_size=20):
        self.block_number = block_number
        self.previous_hash = previous_hash
        self.timestamp = datetime.now()
        self.transactions = transactions
        
        self.entity_id = entity_id
        self.merkle_root = self.calculate_merkle_root()
        self.size = self.calculate_size()
        self.max_size = max_size # Maximum number of transactions per block
        self.hash = self.calculate_hash()

        self.nonce = 0  # Used for proof of work
        
    def calculate_hash(self):
        # Convertisseur pour rendre les objets datetime sérialisables
        
        block_contents_dict = self.__dict__.copy()
        block_contents_dict.pop('hash', None)  # Retirer 'hash' si présent
        def json_converter(o):
            if isinstance(o, datetime):
                return o.__str__()
        # Création du hash SHA-256 des contenus du bloc
        digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
        block_contents = json.dumps(block_contents_dict, sort_keys=True, default=json_converter).encode()

        digest.update(block_contents)
        return digest.finalize().hex()

    def calculate_merkle_root(self):
        # Calculate the Merkle root using cryptography
        merkle = [self._hash_transaction(tx) for tx in self.transactions]
        while len(merkle) > 1:
            if len(merkle) % 2 != 0:  # if odd number of elements, duplicate last element
                merkle.append(merkle[-1])
            merkle = [self._hash_pair(merkle[i], merkle[i+1]) for i in range(0, len(merkle), 2)]
        return merkle[0] if merkle else None

    def _hash_transaction(self, transaction):
        digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
        transaction_data = json.dumps(transaction, sort_keys=True).encode() #transaction.to_dict()
        digest.update(transaction_data)
        return digest.finalize().hex()

    def _hash_pair(self, hash1, hash2):
        digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
        digest.update((hash1 + hash2).encode())
        return digest.finalize().hex()

    def calculate_size(self):
        # Calculate the size of the block (simply the number of transactions for this example)
        return len(self.transactions)

    def add_transaction(self, transaction: Transaction):
        # Add a transaction to the block
        self.transactions.append(transaction)
        # Recalculate the hash, Merkle root, and size because they change when transactions are added
        self.hash = self.calculate_hash()
        self.merkle_root = self.calculate_merkle_root()
        self.size = self.calculate_size()

    def validate(self):
        # Validate the block's transactions, hashes, and potentially other criteria
        current_hash = self.calculate_hash()
        return self.hash == current_hash and self.merkle_root == self.calculate_merkle_root()
    

    def verify_block(self, previous_block):

        # Verify the block's transactions, hashes, and potentially other criteria       
        #print(self.hash,'\t',self.previous_hash)
        if self.previous_hash != previous_block.hash:
            
            print("Invalid previous hash")
            return False
        if self.hash != self.calculate_hash():
            print("Invalid hash")
            return False
        if self.merkle_root != self.calculate_merkle_root():
            print("Invalid Merkle root")
            return False
        return True
    
    
    def proof_of_work(self, difficulty):
        difficulty_target = '0' * difficulty
        while True:
            self.nonce = random.randint(0, 1000000)  # Adjust nonce
            self.hash = self.calculate_hash()  # Recalculate hash with the new nonce
            if self.hash.startswith(difficulty_target):
                return self.nonce


        

       
            


        


