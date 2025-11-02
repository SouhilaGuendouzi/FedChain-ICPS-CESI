from SmartContract.SmartContract import SmartContract

class PartialAggregationContract(SmartContract):
     def __init__(self):
        super().__init__()

    
        self.address = self.generate_address() # Generate the address
        
        self.metrics=   {}

        self.authorised_edges=0

        self.fine_tuning=0

      


     def choose_best_partial_model(self, tab_metrics):
         selected_key = None
         id= tab_metrics['id']

         parameters= tab_metrics['parameters']
         self.metrics[id]=parameters
         
         if len(self.metrics)==self.authorised_edges:
             self.middle=[]
             for key, value in self.metrics.items():
                  self.middle.append(value)
                 
             
             max_keys_per_dict = []

             for entry in self.middle:
                 # Find the maximum second value in the current dictionary
                 max_value = max(value[1] for value in entry.values())
                 # Find all keys that have this maximum second value
                 max_keys = {key for key, values in entry.items() if values[1] == max_value}
                 max_keys_per_dict.append(max_keys)

                 # Find the intersection of all sets to identify common keys across all dictionaries
                 common_keys = set.intersection(*max_keys_per_dict)

                 print(f"The keys that consistently have the highest second values across all dictionaries are: {common_keys}")

                  # Assuming we have the 'common_keys' set from the previous calculation
                 if common_keys:
                   selected_key = next(iter(common_keys))
                   #print(f"The selected key from the common keys with the highest second values is: {selected_key}")
                 #else:
                   #print("No common key found across all dictionaries.")
           
                
         
           
         return selected_key
        
