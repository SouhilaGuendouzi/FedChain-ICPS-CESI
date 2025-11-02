
from torchvision.datasets import MNIST
from torchvision import transforms
import torch
from Datasets.splitDatasets import iid_split, non_iid_split, non_iid_split_new, non_equitable_random_split



def get_mnist(path,train=True):

      transform_list = [transforms.ToTensor() ,transforms.Resize((28,28))]
      mnist_dataset = MNIST(root=path, train=train,
         download=True,transform=transforms.Compose(transform_list)) 

      
      return  mnist_dataset



def get_mnist_small(path,train=True):

      transform_list = [transforms.ToTensor() ,transforms.Resize((28,28))]
      mnist_dataset = MNIST(root=path, train=train,
         download=True,transform=transforms.Compose(transform_list)) 

      mnist_dataset.data = mnist_dataset.data[:1000]
      mnist_dataset.targets = mnist_dataset.targets[:1000]
      
      return  mnist_dataset




def  get_MNIST(type="iid", n_samples_train=500, n_samples_test=100, n_clients=3, batch_size=25, shuffle=True):
   
    dataset_loaded_train = MNIST(
            root="./data",
            train=True,
            download=True,
            transform=transforms.ToTensor()
    )
    dataset_loaded_test = MNIST(
            root="./data",
            train=False,
            download=True,
            transform=transforms.ToTensor()
    )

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



