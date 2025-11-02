from SmartContract.Alert import Alert
import os


class SmartContract:
    def __init__(self):
        self.address = self.generate_address # Address of the smart contract in the blockchain

    def execute(self, blockchain, *args, **kwargs):
        raise NotImplementedError("This method should be implemented by subclass.")
     

    @staticmethod
    def generate_address():
        return "0x" + os.urandom(4).hex() # generate a random address for the smart contract
    
    def send_alert(self, alertType, alertMessage): # send alert to the ICPS Adminstration only
        alert = Alert(alertType, alertMessage)
        return alert.send_alert() 