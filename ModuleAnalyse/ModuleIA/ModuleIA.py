from torch import nn, Dataset


class ModeleIA(nn.Module):
    def __init__(self):
        pass
    
    #fonction permettant d'entrainer le modèle sur un jeu de données en particulier
    def train(self, fonction_perte, donnees_entrainement, algo_optimisation):
        pass

    def save_state(self):
        pass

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
