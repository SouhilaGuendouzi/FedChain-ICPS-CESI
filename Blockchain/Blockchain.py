
from Blockchain.Block import Block
from SmartContract import SmartContract
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
import time, random
class Blockchain:
    def __init__(self,smart_contracts, consensus_algorithm, hash, max_block_size=20):
        self.blocks = [self.get_genesis_block()]
        self.entities = {}      #each entity has an id, a public key, ip_address, and the port ==> id: { "public_key":public_key, "ip_address":ip_address, "port":port}
        self.current_transactions = []   #Tips
        self.smart_contracts = smart_contracts # list of smart contracts
        self.consensus = consensus_algorithm 
        self.hash=hash 
        self.max_block_size = max_block_size  # maximum number of transactions per block
        self.time_rate= 10 # time rate for the block creation, 10 seconds
        self.difficulty = 2 # difficulty for the proof of work algorithm

        self.total_transactions = 0
        
        
    def get_last_block(self):
        return self.blocks[-1]
    
    def get_genesis_block(self):
        return Block(0, "0", [], 0)

    def add_peer(self, id,  ip_address, port, public_key):
        self.entities[id] = {"public_key":public_key, "ip_address":ip_address, "port":port}
   
    # function to delete entity
    def delete_peer(self, id):
        self.entities.pop(id)
    
    def get_peer(self, id):
       return self.entities.get(id)
    
    # function the blocks created by a given entity, noting that the block has an entity_id attribute
    def get_blocks_by_entity(self, entity_id):
        return [block for block in self.blocks if block.entity_id == entity_id]
    
    # function to get the last block created by a given entity
    def get_last_block_by_entity(self, entity_id):
        blocks = self.get_blocks_by_entity(entity_id)
        return blocks[-1] if blocks else None
    
    def add_block(self, block: Block):
        self.total_transactions += len(block.transactions)
        self.blocks.append(block)
    
    def get_block(self, block_number):
        for block in self.blocks:
            if block.block_number == block_number:
                return block
        return None
    
    def validate(self):
        for i in range(1, len(self.blocks)):
            if self.blocks[i].previous_hash != self.blocks[i-1].hash:
                return False
        return True
    
    #######
    def print_total_transactions(self):
        next_run_time= time.time() + 10
        nom_fichier = 'Results/TPS_'+str(1000)+'_'+str(self.max_block_size)+'_'+self.consensus+'.txt'
        count = 10  #for each 10 seconds
        while True:
            current_time = time.time()
            if current_time >= next_run_time:
                #print(f"Total transactions: {self.total_transactions}")
                with open(nom_fichier, 'a') as fichier:
                   tab= [self.total_transactions, count]
                   fichier.write(f'{tab}\n')
                next_run_time = current_time + 10
                count += 10
            time.sleep(0.1)
        

    
    def execute_smart_contract(self, smart_contract: SmartContract):
        return smart_contract.execute(self)
    



   

       


  

    

    

   





