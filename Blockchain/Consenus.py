#create a function that implements PoW consensus algorithm  
     
import hashlib


def PoW(self, block):
         nonce = 0
         while self.valid_proof(block, nonce) is False:
             nonce += 1
         return nonce


def valid_proof(self, block, nonce):
         guess = f'{block}{nonce}'.encode()
         guess_hash = hashlib.sha256(guess).hexdigest()
         return guess_hash[:4] == "0000"
