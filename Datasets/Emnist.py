
from torchvision.datasets import EMNIST
from torchvision import transforms
import torch
from Datasets.splitDatasets import iid_split, non_iid_split, non_iid_split_new, non_equitable_random_split


def normalize(data_tensor):
    '''re-scale image values to [-1, 1]'''
    return (data_tensor / 255.) * 2. - 1. 


def get_emnist(path='.',split='digits',train=True):

      transform_list = [transforms.ToTensor()] #,transforms.Lambda(lambda x: normalize(x))
      
                                      

      emnist_dataset = EMNIST(root=path, split=split, train=train,
         download=True,transform=transforms.Compose(transform_list)) # transform=transforms.Compose(transform_list)

      


      return  emnist_dataset


def  get_EMNIST(type="iid", n_samples_train=500, n_samples_test=100, n_clients=3, batch_size=25, shuffle=True):
     
     
     dataset_loaded_train = get_emnist(path='./data',split='digits',train=True)
     dataset_loaded_test= get_emnist(path='./data',split='digits',train=False)

     if type=="iid":
        train=iid_split(dataset_loaded_train, n_clients, n_samples_train, batch_size, shuffle)
        test=iid_split(dataset_loaded_test, n_clients, n_samples_test, batch_size, shuffle)
     elif type=="non_iid":
        train=non_iid_split_new(dataset_loaded_train, n_clients, n_samples_train, batch_size, shuffle)
        test=non_iid_split_new(dataset_loaded_test, n_clients, n_samples_test, batch_size, shuffle)
     elif type=="server":
        train=[]
        test=torch.utils.data.DataLoader(dataset= dataset_loaded_test, shuffle=True)

     elif type=="non_equitable":
        print("non_equitable", n_samples_train*0.5, n_samples_train)
        train, test, index, node_labels=non_equitable_random_split(dataset_loaded_train, n_clients, int(n_samples_train*0.2), n_samples_train, batch_size, shuffle)
        

       
     return train, test,index, node_labels

          