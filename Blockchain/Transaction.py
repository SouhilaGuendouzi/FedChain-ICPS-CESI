from datetime import datetime


class Transaction():
    id_counter=0
    def __init__(self,id, from_entity,from_address,from_port, public_key, transaction_type):
        self.id = id
        self.timestamp = datetime.now()   # the time the transaction was created 
        self.from_address = from_address # the address of the entity that created the transaction
        self.from_port = from_port # the port of the entity that created the transaction
        self.from_entity=from_entity # the id of the entity that created the transaction
        self.public_key = public_key # the public key of the entity that created the transaction
        self.type = transaction_type # the type of the transaction (e.g., registration, authentication, aggregation, etc.)
        self.status = "PENDING" # the status of the transaction (PENDING, APPROVED, REJECTED)
        self.signature = None # the signature of the transaction
        self.approval_status="PENDING" # the approval status of the transaction (PENDING, APPROVED, REJECTED)

    @staticmethod
    def generate_id():
        if not hasattr(Transaction, "counter"):
            Transaction.counter = 0
        Transaction.counter += 1
        return Transaction.counter 
    
    def data_to_sign_verify_integrity(self, metaData):
        # this function is used to prepare data to be signed or to verify the integrity of the transaction. It includes the id, timestamp, from_entity, from_address, from_port, and type of the transaction
        data=str(self.id)+ str(self.timestamp)+str(self.from_entity)+ str(self.from_address)+str(self.from_port)+ str(self.type)
        for item in metaData:
            data+=str(item)
        return data
    
        

        
      

