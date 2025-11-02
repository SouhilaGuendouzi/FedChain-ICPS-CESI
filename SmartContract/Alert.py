from Enumeration.AlertType import AlertType
# Alerts are sent to the ICPS Adminstration only

class Alert(object):
    
    def __init__(self, alertType: AlertType, alertMessage:str):
        self.alertType = alertType 
        self.alertMessage = alertMessage

    def send_alert(self):
        print(f"Alert Type: {self.alertType}, Alert Message: {self.alertMessage}")
        return True