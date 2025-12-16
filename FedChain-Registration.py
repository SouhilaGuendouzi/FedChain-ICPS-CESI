import torch
import random
from Entities.Edge import Edge
from Entities.Fog import Fog
from Datasets.Emnist import get_emnist
from Datasets.mnist import get_MNIST
from Datasets.mnistm import MNISTM
from Datasets.svhn import get_svhn
from Datasets.usps import USPS
from Datasets.Dataset import Dataset
from Enumeration.DataType import DataType
from Enumeration.MachineLearning import MachineLearning
from Enumeration.ModelScope import ModelScope
from Enumeration.MessageType import MessageType
from Models.modelmnist import Model_mnist
from Models.model import Model
from Blockchain.MainChain import MainChain
from Plt.Matplolib import participants_time
import threading
import time
import numpy as np
from options import args_parser

if __name__ == "__main__":
    use_cuda= torch.cuda.is_available()
    use_mps = torch.backends.mps.is_available()
    if use_cuda:
           device = torch.device("cuda")
    elif use_mps:
          device = torch.device("mps")
    else:
        device = torch.device("cpu")
    #number
    ##########################################################  main_chain ##########################################################
    args=args_parser()

    main_chain=MainChain("PoR","sha256",args.bsize)
    main_chain.consensus="PoR"

    

    ##########################################################  fogs configuration ##########################################################
    tasks = ['MNIST', 'USPS', 'SVHN', 'MNISTM', 'EMNIST']
    fogs=[]
    for i in range(1,5+1):
     fog_attributs = [random.randint(500, 1000) for _ in range(5)]
     fog_latitude = random.uniform(-90, 90)
     fog_longitude = random.uniform(-180, 180)
     port=1200+i
     task= task = tasks[i % len(tasks)]
     fog = Fog('fog'+str(i), '127.0.0.1', port, [fog_latitude, fog_longitude], *fog_attributs, task, 100)
     fog.initialize_shard_chain('PoR','sha256',args.bsize)
     main_chain.add_peer(fog.id, fog.ip_address, fog.port, fog.public_key)
     fog.main_chain= main_chain
     fog.total_transactions=args.nbR
     for exisiting_fog in fogs:
        message={
             'subject':'request',
              'content':
              {
                   "id":fog.id,
                    "ip_address":fog.ip_address,
                    "port":fog.port,
                    "public_key":str(fog.public_key)
              }
        }
        fog.send_message_to_peer(message, exisiting_fog.id,  exisiting_fog.ip_address, exisiting_fog.port, True)
     
     fogs.append(fog)

    time.sleep(5)
    
    for fog in fogs:
        print(fog.id, ":",len(fog.fogs))
    

  ######################################################################## New Edges Simulation __Registration__ ##########################################################
   #create 2000 random edges
    edges=[]
    adr='127.0.0.1'
    
    for i in range(1,args.nbR+1):
          print('edge temp',i, 'creation')
          edge_attributs = [random.randint(500, 1000) for _ in range(5)]
          edge_latitude = random.uniform(-90, 90)
          edge_longitude = random.uniform(-180, 180)
          port=1250+i
          task= random.choice(['MNIST','USPS','SVHN', 'MNISTM', 'EMNIST'])
          id_edge='edge_temp_'+str(i)
          edge=Edge(id_edge, adr, port, [edge_latitude, edge_longitude], *edge_attributs, task)
          edges.append(edge)
 


    
    thread=threading.Thread(target=main_chain.print_total_transactions)
                   
    for edge in edges:
            message=edge.create_registration_transaction()
           
            edge.broadcast_registration_request(main_chain.entities,message)

    
    while True:
         if len(fogs[0].registration_transactions) == args.nbR: 
              #print(len(fogs[0].registration_transactions))
              thread.start()
              break
    



    while True:
        user_input = input("Entrez 'exit' pour terminer l'exécution: ")
        if user_input.lower() == "exit":
            print("Arrêt en cours...")
            thread.set()
            # Ici, vous pouvez ajouter toute logique nécessaire pour nettoyer avant de fermer
            # Par exemple, fermer les sockets ou arrêter les threads si nécessaire
            break
        break