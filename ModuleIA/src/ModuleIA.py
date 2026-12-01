from torch import nn, Dataset
import torch 

class CreationDonneesEntrainementIA:
    pass

class DonneesEntrainementIA(Dataset):
    def __init__(self, target, feature):
        self.target = target
        self.feature = feature

    def __len__(self):
        return len(self.target)
    
    def __getitem__(self, idx):
        x = self.target[idx]
        y = self.feature[idx]
        return (x, y)

class ModeleIA(nn.Module):
    def __init__(self):
        pass
    
    #fonction permettant d'entrainer le modèle sur un jeu de données en particulier
    def train(self, donnees_entrainement: DonneesEntrainementIA, fonction_perte = nn.CrossEntropyLoss, algo_optimisation = torch.optim.SGD):
        pass

    def save_state(self):
        pass
