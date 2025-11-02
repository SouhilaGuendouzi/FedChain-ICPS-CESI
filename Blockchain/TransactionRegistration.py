from .Transaction import Transaction 
from cryptography.hazmat.primitives import serialization
import base64
class TransactionRG(Transaction):

    def __init__(self, id, from_entity, from_address, from_port, public_key, meta_data):
        super().__init__(id, from_entity,from_address,from_port, public_key, "REGISTRATION")
        self.meta_data=meta_data  # the metadata of the entity that is being registered, which is a dictionary that includes the location of the entity, the domain task of the entity
    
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
        "approval_status": self.approval_status,
        "signature": signature_base64,
        "location_lt": self.meta_data[0],
        "location_lg":self.meta_data[1],
        "ai_task": self.meta_data[2]
    }

 