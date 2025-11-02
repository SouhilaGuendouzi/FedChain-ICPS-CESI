import warnings
warnings.filterwarnings('ignore', category=UserWarning, message="The 'delay_after_gen' parameter is deprecated")

import torch
from torch import nn
import pygad
import pygad.torchga as tg
import time
from torch.autograd import Variable
from sklearn.metrics import f1_score, accuracy_score

class FederatedGA:
    def __init__(self, id_aggregator, weights, initial_model, benchmark_dataset, dataset_name):
        self.id = id_aggregator
        self.initial_population = weights
        self.model = initial_model
        self.dataset = benchmark_dataset
        self.dataset_name = dataset_name
        self.loss_function = nn.CrossEntropyLoss()
        
        # Set the device to CPU
        self.device = torch.device("cpu")
        self.model.to(self.device)  # Ensure model is on the CPU

        self.initial_population = [self.flatten_model_weights(model_weights) for model_weights in weights]

        self.num_generations = 20
        self.num_parents_mating = len(self.initial_population)
        self.parent_selection_type = "rank"
        self.crossover_type = "single_point"
        self.mutation_type = None
        self.mutation_percent_genes = 10
        self.keep_parents = -1

    def fitness(self, ga_instance, solution, solution_idx):
        loss = 0.0  # Initialize loss
        model_weights_dict = tg.model_weights_as_dict(model=self.model, weights_vector=solution)
        self.model.load_state_dict(model_weights_dict)
        self.model.eval()  # Set the model to evaluation mode
        all_targets = []
        all_predictions = []
        for idx, (data, target) in enumerate(self.dataset):
            # Move data and target to the CPU
            data, target = data.to('cpu'), target.to('cpu')
            data, target = Variable(data), Variable(target)

            #print(self.dataset_name)


            if self.dataset_name == 'usps':
                vector = target.tolist()
                #target = torch.tensor(vector)
                target=target.view(-1) 
                data = torch.reshape(data, (len(data), 1, 28, 28))

        

            # If working with MKL-DNN tensors, convert to dense
            if data.is_mkldnn:
                data = data.to_dense()
            if target.is_mkldnn:
                target = target.to_dense()

            # Pass data through model
            prediction = self.model(data)

        
            if self.dataset_name == 'usps':
                vector = prediction.tolist()
                prediction = torch.tensor(vector)

            
            preds = torch.argmax(prediction , dim=1)
            all_targets.extend(target.cpu().numpy())
            all_predictions.extend(preds.cpu().numpy())
            
            #print(prediction.shape, target.shape, preds.shape)
        # Calculate metrics after each epoch
          
            # Compute loss and add a small number to avoid division by zero

            loss += self.loss_function(prediction, target).detach().item() + 1e-8

        # Average loss over the dataset
        accuracy = accuracy_score(all_targets, all_predictions)
        f1 = f1_score(all_targets, all_predictions, average='weighted')
        loss /= len(self.dataset)
        #print(f"{self.id} Solution {solution_idx} Loss: {loss}, Accuracy: {accuracy}")
        # Return the reciprocal of the loss to treat it as a fitness value (higher is better)
        #print(f"{self.id} Solution {solution_idx} Loss: {loss}, Accuracy: {accuracy}, F1: {f1}")
        return f1

    def callback_generation(self, ga_instance):
        #print(f"{self.id} : Generation = {ga_instance.generations_completed}")
        time.sleep(1)  # Delay for 1 second

    def run(self):
        ga_instance = pygad.GA(num_generations=self.num_generations,
                               num_parents_mating=self.num_parents_mating,
                               initial_population=self.initial_population,
                               fitness_func=self.fitness,
                               parent_selection_type=self.parent_selection_type,
                               crossover_type=self.crossover_type,
                               mutation_type=self.mutation_type,
                               mutation_percent_genes=self.mutation_percent_genes,
                               keep_parents=self.keep_parents,
                               on_generation=self.callback_generation)

        ga_instance.run()

        solution, solution_fitness, solution_idx = ga_instance.best_solution()
        best_solution_weights = tg.model_weights_as_dict(model=self.model, weights_vector=solution)
        self.model.load_state_dict(best_solution_weights)

        return best_solution_weights

    @staticmethod
    def flatten_model_weights(model_weights):
        flat_weights = []
        for tensor in model_weights.values():
            flat_weights.extend(tensor.cpu().detach().numpy().flatten().tolist())
        return flat_weights
