# create a class to load the fashion mnist dataset, such as: mnist.py file
#
from torchvision.datasets import FashionMNIST
from torchvision import transforms
from Datasets.splitDatasets import iid_split, non_iid_split
import torch


def  get_FashionMNIST(type="iid", n_samples_train=200, n_samples_test=100, n_clients=3, batch_size=25, shuffle=True):
    dataset_loaded_train = FashionMNIST(
            root="./data",
            train=True,
            download=True,
            transform=transforms.ToTensor()
    )
    dataset_loaded_test = FashionMNIST(
            root="./data",
            train=False,
            download=True,
            transform=transforms.ToTensor()
    )

    if type=="iid":
        train=iid_split(dataset_loaded_train, n_clients, n_samples_train, batch_size, shuffle)
        test=iid_split(dataset_loaded_test, n_clients, n_samples_test, batch_size, shuffle)
    elif type=="non_iid":
        train=non_iid_split(dataset_loaded_train, n_clients, n_samples_train, batch_size, shuffle)
        test=non_iid_split(dataset_loaded_test, n_clients, n_samples_test, batch_size, shuffle)
    elif type=="server":
        train=[]
        test=torch.utils.data.DataLoader(dataset= dataset_loaded_test, shuffle=True)

    return train, test