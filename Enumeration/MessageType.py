from enum import Enum

class MessageType(Enum):
    request = 'request'  # from peers to peers 
    register = 'register'    # from edge to fogs
    authenticate = 'authenticate'  # from edge to 1_fog/edges
    register_result = 'register_result'  # from fog to edge
    auth_result = 'auth_result'  # from fog/edges to edges/fog

    FL_train = 'FL_train'     # from fog to edges
    FL_localModel = 'FL_localModel'  # from edge to fog/edges
    FL_partialModel = 'FL_partialModel'  # from edge to fog/edges
    FL_globalModel = 'FL_globalModel' # from fog to fogs



'''
The data exchanged in the network is defined by :
{
"subject": MessageType,
"content": {
  Transaction 
}
}
'''