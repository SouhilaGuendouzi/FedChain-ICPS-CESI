from SmartContract.SmartContract import SmartContract
import os
class AuthenticationContract(SmartContract):
    def __init__(self):
        super().__init__()

        self.nb_edges = 0
        self.malicious_edges = 0  #% of malicious edges
        self.results ={}
        self.weights ={}
        self.address = self.generate_address()
        self.start_FL = False
        self.FL_rounds=0
        self.FL_session=0
        self.local_epochs=0
        self.initial_weights=[]
        self.matrix=[]

        self.stop_auth_consensus = False
    
        self.block_entrant=False
        self.entities=[]

    @staticmethod
    def generate_address():
        return "0x" + os.urandom(4).hex()


    def receive_results(self, result):
        entity= result["id"]
        matrix= result["matrix"]
        weight= result["trust"]
        if entity not in self.entities:
          self.entities.append(entity)   # à vider pour le prochain tour
          self.results[(entity)] = matrix
          self.weights[(entity)] = weight

   
        if len(self.results) == self.nb_edges+1:
            #print("Results: ", self.results)
            
            
            #self.block_entrant=True
            matrix = [[None  for j in range(self.nb_edges+1)] for i in range(self.nb_edges)]

            # Fonction pour trier les clés en tenant compte des numéros dans les chaînes
            def custom_sort_key(key):
                # Les clés qui ne commencent pas par 'edge_' seront traitées séparément et placées à la fin
               if not key.startswith('edge_'):
                 # On retourne (1, ) suivi de la clé pour assurer qu'elle soit triée à la fin
                  return (1, key)
               else:
                 # On retourne (0, ) suivi de la partie numérique pour les clés qui commencent par 'edge_'
                 parts = key.split('_')
                 numeric_parts = [int(part) if part.isdigit() else part for part in parts]
                 return (0,) + tuple(numeric_parts)
               

            # Tri des clés de self.results en utilisant la fonction de tri personnalisée
            sorted_keys = sorted(self.results.keys(), key=custom_sort_key)
            #print("sorted_keys: ", sorted_keys)
            sorted_results = {}
            for key in sorted_keys:
              value = self.results[key]
              if key.startswith('edge_'):
                  sorted_matrix = {k: value[k] for k in sorted(value.keys(), key=custom_sort_key)}
              else:
                 sorted_matrix = value  # Pas de tri si la clé n'est pas de la forme 'edge_'
              sorted_results[key] = sorted_matrix

            keys_order = list(sorted_results.keys())
            for i, row_key in enumerate(keys_order):
               if "fog" not in row_key:
                for j, col_key in enumerate(keys_order):
                    if i != j:  # We don't fill the diagonal (self decisions)
                        matrix[i][j] = sorted_results[col_key].get(row_key, None)  # Use .get to avoid KeyError if not found
            if (len(self.initial_weights)==self.nb_edges+1):self.initial_weights.clear()
            for weight in sorted_keys:
                self.initial_weights.append(self.weights[weight])

            #print("initial : ", self.initial_weights)
            #print(entity,matrix)
          
            return self.adjust_weights_and_authenticate(self.nb_edges, matrix, self.initial_weights, 0.1) #alpha=0.1
        else: return None
         
          
        
                
 
    def adjust_weights_and_authenticate(self, N, Votes, InitialWeights, alpha):
      # Initialisation
      W = InitialWeights.copy()
      AuthDecisions = [0] * N  # 0 pour désapprouver, 1 pour approuver

      # Évaluer l'authentification de chaque serveur
      
      for i in range(N):
          ApproveCount = 0
          DisapproveCount = 0
          for j in range(N + 1):
              if  Votes[i][j] is not None:  # On ignore la dernière colonne (poids) et les cases None ## j < N and
                  if Votes[i][j]:  # Équivalent à Votes[i][j] == True
                    ApproveCount += W[j]
                  else:
                    DisapproveCount += W[j]

          AuthDecisions[i] = 1 if ApproveCount > DisapproveCount else 0

      # Distribuer les pénalités et les récompenses
      for i in range(N):
          TotalPenalty = 0
          CorrectVotersCount = 0
          for j in range(N + 1):
              if  Votes[i][j] is not None:  # On ignore la dernière colonne (poids) et les cases None ## j < N and
                  if Votes[i][j] != AuthDecisions[i] and j != i:
                      Penalty = W[j] * alpha
                      W[j] -= Penalty
                      TotalPenalty += Penalty
                  if Votes[i][j] == AuthDecisions[i]:
                    CorrectVotersCount += 1

          # Pénaliser l'avant dernière ligne si majorité de décision négative
          if i == N - 2 and AuthDecisions[i] == 0:
              Penalty = W[i] * alpha
              W[i] -= Penalty
              TotalPenalty += Penalty

        # Distribuer la récompense entre les votants corrects
          if CorrectVotersCount > 0:
              RewardPerCorrectVoter = TotalPenalty / CorrectVotersCount
              for j in range(N + 1):
                  if  Votes[i][j] is not None:  # On ignore la dernière colonne (poids) et les cases None ## j < N and
                      if Votes[i][j] == AuthDecisions[i]:
                          W[j] += RewardPerCorrectVoter

    # Normaliser les poids
      TotalWeight = sum(W)
      for j in range(N + 1):
          W[j] = (W[j] / TotalWeight) * 100

      result = {
        "weights": W,
        "decision": AuthDecisions,
      }
      #print("Result: ", result)
      return result  # Retourner les poids et les décisions d'authentification
    

    def choose_entity(self,id_entity):  # j'ai cette fonction pour choisir l'entité qui va ajouter le block de transaction dans le cas ou il y'a <> entité avec le meme trust
      if self.stop_auth_consensus==False: 
         self.stop_auth_consensus = True
         #self.block_entrant=False
         return id_entity
      else:
            return None
       
    

    