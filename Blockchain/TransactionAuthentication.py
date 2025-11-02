from .Transaction import Transaction 
from cryptography.hazmat.primitives import serialization
import base64
class TransactionAUT(Transaction):

     def __init__(self, id, from_entity, from_address, from_port, public_key, meta_data):
        super().__init__(id, from_entity,from_address,from_port, public_key,"AUTHENTICATION")
        self.meta_data=meta_data # [self.AiTask, self.dataset.size, session_id, round_id, trust]
        self.approval_status="PENDING" # the approval status of the transaction (PENDING, APPROVED, REJECTED)


            
     def to_dict(self):
      # this function is used to convert the transaction to a dictionary to make it easy to send it over the network
      # convert the public key to bytes and then to hex
      public_key_bytes = self.public_key.public_bytes(
       encoding=serialization.Encoding.Raw,
       format=serialization.PublicFormat.Raw
    )
      public_key_hex = public_key_bytes.hex()
      # convert the signature to base64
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
        "approval_status": self.approval_status,
        "signature": signature_base64,
        # these are the meta data of the transaction, which are also used to sign the transaction
        "ai_task": self.meta_data[0], #[self.AiTask, self.dataset.size, session_id, round_id]
        "dataset_size": self.meta_data[1],
        "FL_session":self.meta_data[2],
         "FL_round": self.meta_data[3],
          "trust": self.meta_data[4],
           
    }

    

