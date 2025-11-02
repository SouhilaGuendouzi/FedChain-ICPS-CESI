from SmartContract.SmartContract import SmartContract
import threading, random
from Enumeration.TransactionType import TransactionType
import time
### Fais attention Souhila, Notify Admin n'est pas complète, il manque de filtrer ça dépend la tache des edges


class RegistrationSmartContract(SmartContract):

    def __init__(self):
        super().__init__()
        self.transactions= None ## List of transactions that are waiting for registration
        self.waiting_edges=None   ## List of edges that are waiting for regitration , they are represented by their transactions
        self.results=None ## List of results of the registration transactions
        self.fixe=False ## to fix the winner of our consenus that is selected 
        self.random_fog=None ## the random fog selected by the consensus
        self.stop_pow=False  ## to stop the pow consensus
        self.block_added=True ## to check if the block is added or not
        self.winner=None  ## the winner of the consensus
        self.winners=[]  ## the list of winners of the consensus

        self.incoming=0 ## the number of incoming transactions
        self.execution_time=0  # Execution time of the smart contract
        self.previous_hashes = []  # List of previous hashes
        self.rounds=[] # List of rounds

 
    
    #static method to generate address randomly 
 
    

    def notify_fog_about_transaction(self, transaction):
        #print('Transaction received: ', transaction)
        self.transactions[transaction.id] = transaction
        #print('Transaction received: ', transaction)

    def evaluate_transaction(self, transaction):
      
        if transaction["type"] == "REGISTRATION":
            # Evaluate the transaction and return the result
            return True
        else:
            return False


    def evaluate_registration_submissions(self,results):
           shortest_distance = float('inf')  # Initialize the shortest distance to infinity
           selected_fog_id = {}  
           #
           # print("I am the smart contract", results)
           for transaction_id, values in results.items():
                #print(f"Transaction ID: {transaction_id}", values)
                #results = results.get(transaction_id,[])  # Get the result
                for result in values : #results
                    if result["distance"]!= None:
                         # Check if the result is accepted and its distance is less than the current shortest distance
              
                         if result['accepted'] and result['distance'] < shortest_distance:
                            selected_fog_id[(transaction_id)] = result['fog_id']  # Update the selected fog
                            
           #print(f"Selected fog server: {selected_fog_id}")  
           return selected_fog_id  # Return the selected fog server

    def set_execution_time(self, execution_time):
        self.execution_time = execution_time
    
  
      

    def notify_admin_about_newFog(self, transaction):
        task_transaction=transaction["ai_task"]
        if self.waiting_edges.get(task_transaction) is None:
            self.waiting_edges[task_transaction] = []
        self.waiting_edges[task_transaction].append(transaction)
        if len(self.waiting_edges.get(task_transaction)) > 3:
            return task_transaction
        else:
            return None
        
    
    def pow_consensus(self, fog_id, block, round):
        #with self.lock:  # Utilisation du verrou pour éviter les conditions de course
            #print(fog_id,round, '\t', self.rounds)
            if (round not in self.rounds):
                while  self.stop_pow:
                    #print(fog_id, 'waiting')
                    time.sleep(0.1)

            else :
                return None  # Si un gagnant a été déjà choisi, ignorer les autres soumissions

            # Marquer que le PoW est arrêté après le premier bloc accepté
            
            self.stop_pow = True
            self.rounds.append(round)
            self.winner = fog_id
            self.previous_hashes.append(block.previous_hash)
            self.block_added = False
            return self.winner
        

    def por_consensus(self, len):
        
        if (self.fixe==False):
         self.random_fog= random.randint(1,len)
         self.winner='fog'+str(self.random_fog)
         self.fixe=True 
        return self.winner
    
          
            

     

    