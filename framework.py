import torch
import random
from Entities.Edge import Edge
from Entities.Fog import Fog
from Datasets.Emnist import get_EMNIST
from Datasets.mnist import get_MNIST
from Datasets.mnistm import get_MNISTM
from Datasets.svhn import get_SVHN
from Datasets.usps import get_USPS
from Datasets.Dataset import Dataset
from Enumeration.DataType import DataType
from Enumeration.MachineLearning import MachineLearning
from Enumeration.ModelScope import ModelScope
from Enumeration.MessageType import MessageType
from Models.modelmnist import Model_mnist
from Models.modelemnist import Model_emnist
from Models.modelmnistm import Model_mnistm
from Models.modelsvhn import Model_svhn
from Models.modelusps import Model_usps
from Models.model import Model
from Blockchain.MainChain import MainChain
from Datasets.Dataset import verify_directory_contents, save_train_test_dataloaders, load_train_test_dataloaders, summarize_data_by_node
import time
import numpy as np
from options import args_parser
import time
import threading
import os




if __name__ == "__main__":
    os.environ['CUDA_LAUNCH_BLOCKING'] = '1'
    use_cuda= torch.cuda.is_available()
    use_mps = torch.backends.mps.is_available()
    if use_cuda:
           device = torch.device("cuda")
    elif use_mps:
          device = torch.device("mps")
    else:
        device = torch.device("cpu")


    
    args=args_parser()
    user=args.user

    history_path="C:/Users/"+user+"/OneDrive - Cesi/Documents/GitHub/BlockFederatedChain/History/"+args.history
    #C:/Users/bguendouzi/OneDrive - Cesi/Documents/GitHub/BlockFederatedChain
    #C:/Users/2476253/OneDrive - Cesi/Documents/GitHub/BlockFederatedChain/History/
    #create this repertory in your computer
    if not os.path.exists(history_path):
        os.makedirs(history_path)
    
    do_it=args.do_it

    mainChain=MainChain("PoS","sha256")
  
    fog_attributs = [random.randint(500, 1000) for _ in range(5)]
    fog_latitude = random.uniform(-90, 90)
    fog_longitude = random.uniform(-180, 180)
    port=args.port
    id=args.id
    task= args.task
    fog = Fog('fog'+str(id), '127.0.0.1', port, [fog_latitude, fog_longitude], *fog_attributs, task, 100)
    fog.trust=args.trust
    fog.initialize_shard_chain('sha256','PoOwn',256)
    mainChain.add_peer(fog.id, fog.ip_address, fog.port, fog.public_key)
    fog.mainChain=mainChain
    edges = []
    datasets=[]
    models=[]

    equib_trust=(100-args.trust)/(args.number_of_edges)

    
    if task == 'mnist':
          model = Model_mnist()
          model.to(device)
          directory="C:/Users/"+user+"/OneDrive - Cesi/Documents/GitHub/BlockFederatedChain/Storage/Datasets/"+task
          is_valid=verify_directory_contents(directory,args.number_of_edges*2)
          print(is_valid)
          if not is_valid:  #int(40000/args.number_of_edges)
              mnist_train_dls, mnist_test_dls, index, node_labels= get_MNIST("non_equitable",  200, 40, args.number_of_edges , 40, True)
              summarize_data_by_node(mnist_train_dls, mnist_test_dls, node_labels,'mnist.xlsx')
              save_train_test_dataloaders(mnist_train_dls, mnist_test_dls, directory)
          else: 
              mnist_train_dls, mnist_test_dls = load_train_test_dataloaders(directory, 40, True)

    elif task == 'emnist':
          model = Model_emnist()
          model.to(device)
          directory="C:/Users/"+user+"/OneDrive - Cesi/Documents/GitHub/BlockFederatedChain/Storage/Datasets/"+task
          is_valid=verify_directory_contents(directory,args.number_of_edges*2)
          print(is_valid)
          if not is_valid:  #int(40000/args.number_of_edges)
              mnist_train_dls, mnist_test_dls, index, node_labels= get_EMNIST("non_equitable",  200, 40, args.number_of_edges , 40, True)
              summarize_data_by_node(mnist_train_dls, mnist_test_dls, node_labels, "emnist.xlsx")
              save_train_test_dataloaders(mnist_train_dls, mnist_test_dls, directory)
          else: 
              mnist_train_dls, mnist_test_dls = load_train_test_dataloaders(directory, 40, True)
    
    elif task == 'mnistm':
          model = Model_mnistm()
          model.to(device)
          directory="C:/Users/"+user+"/OneDrive - Cesi/Documents/GitHub/BlockFederatedChain/Storage/Datasets/"+task
          is_valid=verify_directory_contents(directory,args.number_of_edges*2)
          print(is_valid)
          if not is_valid:  #int(40000/args.number_of_edges)
              mnist_train_dls, mnist_test_dls, index, node_labels= get_MNISTM("non_equitable",  200, 40, args.number_of_edges , 40, True)
              summarize_data_by_node(mnist_train_dls, mnist_test_dls, node_labels, "mnistm.xlsx")
              save_train_test_dataloaders(mnist_train_dls, mnist_test_dls, directory)
          else: 
              mnist_train_dls, mnist_test_dls = load_train_test_dataloaders(directory, 40, True)

    elif task=='svhn':
          model = Model_svhn()
          model.to(device)
          directory="C:/Users/"+user+"/OneDrive - Cesi/Documents/GitHub/BlockFederatedChain/Storage/Datasets/"+task
          is_valid=verify_directory_contents(directory,args.number_of_edges*2)
          print(is_valid)
          if not is_valid:  #int(40000/args.number_of_edges)
              mnist_train_dls, mnist_test_dls, index, node_labels= get_SVHN("non_equitable",  200, 40, args.number_of_edges , 40, True)
              summarize_data_by_node(mnist_train_dls, mnist_test_dls, node_labels,'svhn.xlsx')
              save_train_test_dataloaders(mnist_train_dls, mnist_test_dls, directory)
          else: 
              mnist_train_dls, mnist_test_dls = load_train_test_dataloaders(directory, 40, True)
    
    elif task=='usps':
        model = Model_usps()
        model.to(device)
        directory="C:/Users/"+user+"/OneDrive - Cesi/Documents/GitHub/BlockFederatedChain/Storage/Datasets/"+task#+'test'
        is_valid=verify_directory_contents(directory,args.number_of_edges*2)
        print(is_valid)
        if not is_valid:  #int(40000/args.number_of_edges)
            mnist_train_dls, mnist_test_dls, index, node_labels= get_USPS("non_equitable",  200, 40, args.number_of_edges , 40, True)
            summarize_data_by_node(mnist_train_dls, mnist_test_dls, node_labels,'usps.xlsx')
            save_train_test_dataloaders(mnist_train_dls, mnist_test_dls, directory)
        else:
            mnist_train_dls, mnist_test_dls = load_train_test_dataloaders(directory, 40, True)
            


    for i in range(args.number_of_edges):
        dataset= Dataset("Id"+task+"_"+str(i), task, task, [mnist_train_dls[i],mnist_test_dls[i]], DataType.IMAGE)
        print("Dataset ",i)
        dataset.print_data_distribution()
        #dataset.execute_augmentation_with_variation()
        #dataset.show_data_distribution()
      
        datasets.append(dataset)
        if task=="mnist":
          model=Model("IdModel"+task+"_"+str(i), ModelScope.LOCAL, MachineLearning.CNN, Model_mnist(),device)
        elif task=="emnist":
            model=Model("IdModel"+task+"_"+str(i), ModelScope.LOCAL, MachineLearning.CNN, Model_emnist(),device)
        elif task=="mnistm":
            model=Model("IdModel"+task+"_"+str(i), ModelScope.LOCAL, MachineLearning.CNN, Model_mnistm(),device)
        elif task=="svhn":
            model=Model("IdModel"+task+"_"+str(i), ModelScope.LOCAL, MachineLearning.CNN, Model_svhn(),device)
        elif task=="usps":
            model=Model("IdModel"+task+"_"+str(i), ModelScope.LOCAL, MachineLearning.CNN, Model_usps(),device)
        models.append(model)   

     
    

    for i in range(1, args.number_of_edges+1):

        edge_latitude = fog_latitude + random.uniform(-0.5, 0.5)  # Proximité géographique
        edge_longitude = fog_longitude + random.uniform(-0.5, 0.5)
        
        # Générer des attributs pour les edges avec des valeurs plus petites
        edge_attributs = [random.randint(1, attribut//2) for attribut in fog_attributs]  # Division par 2 pour simplifier
        
        edge = Edge('edge_'+str(id)+'_'+str(i), '127.0.0.1', port+i, [edge_latitude, edge_longitude], *edge_attributs, task, do_it)
        edge.trust=equib_trust
        edge.shard_chain = fog.shard_chain
        edge.dataset=datasets[i-1]
        edge.initialize_local_model(models[i-1], history_path)

        type_message=MessageType.request
        message={
             "subject": 'request',
              "content": {
                    "id": edge.id,
                    "ip_address": edge.ip_address,
                    
                    "port": edge.port,
                    "public_key": str(edge.public_key),
              }
          }
        
        edge.send_message_to_peer(message, fog.id, fog.ip_address, fog.port,True)

        for existing_edge in edges:
            
            edge.send_message_to_peer(message, existing_edge.id, existing_edge.ip_address, existing_edge.port,True)
            # Établir également une connexion dans l'autre sens: de l'edge existant vers le nouvel edge
        
            
        edges.append(edge)

     


    
    fog.shard_chain.smart_contracts["authentication"].nb_edges=args.number_of_edges
    fog.shard_chain.smart_contracts["authentication"].malicious_edges=args.malicious_edges
    fog.shard_chain.smart_contracts["authentication"].FL_rounds=50
    fog.shard_chain.smart_contracts["authentication"].local_epochs=10
    fog.shard_chain.smart_contracts["authentication"].FL_session=1
    fog.shard_chain.smart_contracts["authentication"].start_FL=True
    

    
    time.sleep(10)
    
    '''
    rounds=1

    while rounds<= fog.shard_chain.smart_contracts["authentication"].FL_rounds:
         if fog.shard_chain.smart_contracts["authentication"].start_FL==True:
                
          
         
    '''

    rounds=1
    first_round=True
    
    if args.do_it:
      while rounds<=50:
 
       if fog.shard_chain.smart_contracts["aggregation"].fine_tuning==fog.shard_chain.smart_contracts["aggregation"].authorised_edges :  #and ( (fog.shard_chain.smart_contracts["aggregation"].fine_tuning!=0 and rounds!=1) or (rounds==1 and fog.shard_chain.smart_contracts["aggregation"].fine_tuning!=0))
        if( (fog.shard_chain.smart_contracts["aggregation"].fine_tuning!=0 and rounds!=1) or (rounds==1 and fog.shard_chain.smart_contracts["aggregation"].fine_tuning==0)):
         if (rounds!=1): first_round=False
         print(f"Federated Learning Round {rounds} started")
         for edge in edges:
                 #threading.Thread(target=edge.start_FL, args=(2,1,20),daemon=True).start()
                 edge.start_FL(50,1,10,first_round)
         rounds+=1
         
         time.sleep(10)

       else: 
           #print(fog.shard_chain.smart_contracts["aggregation"].fine_tuning,fog.shard_chain.smart_contracts["aggregation"].authorised_edges)
           time.sleep(5)

    else :
     fog.shard_chain.smart_contracts["aggregation"].authorised_edges=args.number_of_edges
     while rounds<=50:
        if( (fog.shard_chain.smart_contracts["aggregation"].fine_tuning==args.number_of_edges and rounds!=1) or (rounds==1 and fog.shard_chain.smart_contracts["aggregation"].fine_tuning==0)):
         if (rounds!=1): first_round=False
         print(f"Federated Learning Round {rounds} started")
         for edge in edges:
                 #threading.Thread(target=edge.start_FL, args=(2,1,20),daemon=True).start()
               
                 edge.start_FL(50,1,10,first_round)
         rounds+=1
         
         time.sleep(10)
        else: 
           #print(fog.shard_chain.smart_contracts["aggregation"].fine_tuning,fog.shard_chain.smart_contracts["aggregation"].authorised_edges)
           time.sleep(5)
  
    while True:
        user_input = input("Entrez 'exit' pour terminer l'exécution: ")
        if user_input.lower() == "exit":
            print("Arrêt en cours...")
            # Ici, vous pouvez ajouter toute logique nécessaire pour nettoyer avant de fermer
            # Par exemple, fermer les sockets ou arrêter les threads si nécessaire
            break


 