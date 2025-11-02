import torch

import matplotlib.pyplot as plt
import random

from torch.utils.data import Subset, DataLoader, TensorDataset


def non_iid_split(dataset, nb_nodes, n_samples_per_node, batch_size, shuffle, shuffle_digits=False):
    assert(nb_nodes>0 and nb_nodes<=10)

    digits=torch.arange(10) if shuffle_digits==False else torch.randperm(10, generator=torch.Generator().manual_seed(0))

    # split the digits in a fair way
    digits_split=list()
    i=0
    for n in range(nb_nodes, 0, -1):
        inc=int((10-i)/n)
        digits_split.append(digits[i:i+inc])
        i+=inc

    # load and shuffle nb_nodes*n_samples_per_node from the dataset
    loader = torch.utils.data.DataLoader(dataset,
                                        batch_size=nb_nodes*n_samples_per_node,
                                        shuffle=shuffle)
    dataiter = iter(loader)
    images_train_mnist, labels_train_mnist = next(dataiter)

    data_splitted=list()
    for i in range(nb_nodes):
        idx=torch.stack([y_ == labels_train_mnist for y_ in digits_split[i]]).sum(0).bool() # get indices for the digits
        data_splitted.append(torch.utils.data.DataLoader(torch.utils.data.TensorDataset(images_train_mnist[idx], labels_train_mnist[idx]), batch_size=batch_size, shuffle=shuffle))

    return data_splitted



def iid_split(dataset, nb_nodes, n_samples_per_node, batch_size, shuffle):
    # load and shuffle n_samples_per_node from the dataset
    loader = torch.utils.data.DataLoader(dataset,
                                        batch_size=n_samples_per_node,
                                        shuffle=shuffle)
    dataiter = iter(loader)
    
    data_splitted=list()
    for _ in range(nb_nodes):
        data_splitted.append(torch.utils.data.DataLoader(torch.utils.data.TensorDataset(*(next(dataiter))), batch_size=batch_size, shuffle=shuffle))

    return data_splitted


def non_iid_split_new(dataset, nb_nodes, n_samples_per_node, batch_size, shuffle, shuffle_digits=False):
    assert(nb_nodes > 0)
    digits = torch.arange(10) if not shuffle_digits else torch.randperm(10, generator=torch.Generator().manual_seed(0))

    # Répète les digits pour couvrir tous les nœuds, et les divise de façon équitable autant que possible
    repeated_digits = digits.repeat((nb_nodes + 9) // 10)  # Répète les labels pour atteindre au moins nb_nodes
    digits_split = list()
    
    # Diviser les labels répétés entre les nœuds
    for i in range(nb_nodes):
        # Chaque nœud reçoit un label du set répété de labels
        digits_split.append(repeated_digits[i::nb_nodes])

    # Charge et mélange nb_nodes*n_samples_per_node depuis le dataset
    loader = torch.utils.data.DataLoader(dataset, batch_size=nb_nodes*n_samples_per_node, shuffle=shuffle)
    dataiter = iter(loader)
    images_train_mnist, labels_train_mnist = next(dataiter)

    data_splitted = list()
    for i in range(nb_nodes):
        # Obtient les indices pour les labels attribués à ce nœud
        idx = torch.stack([labels_train_mnist == y_ for y_ in digits_split[i]]).sum(0).bool()
        # Crée un DataLoader pour chaque sous-ensemble de données
        data_splitted.append(torch.utils.data.DataLoader(torch.utils.data.TensorDataset(images_train_mnist[idx], labels_train_mnist[idx]), batch_size=batch_size, shuffle=shuffle))

    return data_splitted


    
def plot_samples(data, channel:int, title=None, plot_name="", n_examples =20):

    n_rows = int(n_examples / 5)
    plt.figure(figsize=(1* n_rows, 1*n_rows))
    if title: plt.suptitle(title)
    X, y= data
    for idx in range(n_examples):
        
        ax = plt.subplot(n_rows, 5, idx + 1)

        image = 255 - X[idx, channel].view((28,28))
        ax.imshow(image, cmap='gist_gray')
        ax.axis("off")

    if plot_name!="":plt.savefig(f"plots/"+plot_name+".png")

    plt.tight_layout()
   




def non_equitable_random_split(dataset, nb_nodes, min_samples_per_node, max_samples_per_node, batch_size, shuffle, train_ratio=0.8):
    import random
    from torch.utils.data import DataLoader, TensorDataset
    
    assert nb_nodes > 0
    print("Total dataset size:", len(dataset))
    
    # Load and shuffle the entire dataset
    loader = DataLoader(dataset, batch_size=len(dataset), shuffle=shuffle)
    dataiter = iter(loader)
    images, labels = next(dataiter)
    
    remaining_indices = list(range(len(labels)))
    random.shuffle(remaining_indices)
    
    data_splitted = [[] for _ in range(nb_nodes)]
    node_labels = []

    # Distribute indices ensuring constraints are met
    for node_index in range(nb_nodes):
        num_samples = random.randint(min_samples_per_node, max_samples_per_node)
        num_samples = min(num_samples, len(remaining_indices))
        
        selected_indices = remaining_indices[:num_samples]
        remaining_indices = remaining_indices[num_samples:]
        
        data_splitted[node_index].extend(selected_indices)
        node_labels.append(labels[selected_indices])

    # Create DataLoader for each node
    train_loaders, test_loaders, index_data = [], [], []

    for i, indices in enumerate(data_splitted):
        num_train_samples = int(len(indices) * train_ratio)
        train_indices = indices[:num_train_samples]
        test_indices = indices[num_train_samples:]
        
        train_images, train_labels = images[train_indices], labels[train_indices]
        test_images, test_labels = images[test_indices], labels[test_indices]
        
        train_loaders.append(DataLoader(TensorDataset(train_images, train_labels), batch_size=batch_size, shuffle=shuffle))
        test_loaders.append(DataLoader(TensorDataset(test_images, test_labels), batch_size=batch_size, shuffle=shuffle))
        
        index_data.append((train_indices, test_indices))

    return train_loaders, test_loaders, index_data, node_labels


