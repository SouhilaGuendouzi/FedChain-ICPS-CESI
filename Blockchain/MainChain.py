
from Blockchain.Blockchain import Blockchain
from SmartContract.RegistrationSmartContract   import RegistrationSmartContract

class MainChain(Blockchain):
    def __init__(self,  consensus_algorithm, hash, max_block_size=60):
        smart_contracts = {
            "registration": RegistrationSmartContract()
        }
        super().__init__(smart_contracts, consensus_algorithm, hash, max_block_size)

        
 