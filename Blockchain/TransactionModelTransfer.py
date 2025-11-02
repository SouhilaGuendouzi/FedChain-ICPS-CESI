from .Transaction import Transaction 
from Enumeration import TransactionType
from cryptography.hazmat.primitives import serialization
import base64
class TransactionMT(Transaction):

    def __init__(self, id, from_entity, from_address, from_port, public_key, model_ipfs, model_type, FL_session, FL_round):
        super().__init__(id, from_entity,from_address,from_port, public_key, "MLTRANSFER")
        self.model_ipfs=model_ipfs # the ipfs hash of the model using the interplanetary file system (IPFS)
        self.model_type=model_type #  the type of the modal: local, partial, global
        self.FL_session=FL_session # the session of the federated learning process 
        self.FL_round=FL_round # the round of the federated learning process


    
    def to_dict(self):

      public_key_bytes = self.public_key.public_bytes(
       encoding=serialization.Encoding.Raw,
       format=serialization.PublicFormat.Raw
    )
      public_key_hex = public_key_bytes.hex()
      signature_base64 = base64.b64encode(self.signature).decode('utf-8')
      return {
        "id": self.id,
        "timestamp": str(self.timestamp),
        "from_entity": str(self.from_entity),
        "from_address": self.from_address,
        "from_port": str(self.from_port),
        "public_key": public_key_hex,
        "type": str(self.type),
        "status": str(self.status),
        "model_ipfs":str(self.model_ipfs),
        "model_type":self.model_type,
        "FL_session":self.FL_session,
        "FL_round":self.FL_round,
        "signature": signature_base64,      
    }

    


      

    