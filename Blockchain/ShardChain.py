
from Blockchain.Blockchain import Blockchain
from SmartContract.AuthenticationContract import AuthenticationContract
from SmartContract.RegistrationSmartContract   import RegistrationSmartContract
from SmartContract.PartialAggregationContract import PartialAggregationContract

## Ici, il faut que j'importe els smartcontracts puis les passer en paramètre de la classe Blockchain

class ShardChain(Blockchain):
    def __init__(self, consensus_algorithm, hash, max_block_size, fog_id):
        smart_contracts = {
            "registration": RegistrationSmartContract(),
            "authentication": AuthenticationContract(),
            "aggregation":PartialAggregationContract()
        }
        super().__init__(smart_contracts, consensus_algorithm, hash, max_block_size)
        self.id = self.generate_id()
        self.Leader = fog_id # the leader of the shard chain is the fog node that created it


    @staticmethod
    def generate_id():
        if not hasattr(ShardChain, "counter"):
            ShardChain.counter = 0
        ShardChain.counter += 1
        return ShardChain.counter
    
    #create a static method that stores each instance of the class and pritnt the number of instances and their ids and their Leader 
    @staticmethod
    def print_instances():
        print("Number of instances: ", ShardChain.counter) # print the number of shard chains created in the network
        for instance in ShardChain.instances:
            print("Id: ", instance.id, "Leader: ", instance.Leader)



        