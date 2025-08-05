
import pandas as pd
from scipy.stats import chi2_contingency
import numpy as np
import matplotlib.pyplot as plt

from moviesac.analisi.modello_base import ModelloBase


class ModelloMovie(ModelloBase):
    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path)

    def standardizza_lead_studio(self):
        self.dataframe['lead_studio'] = self.dataframe['lead_studio'].str.replace(r'.*Warner Bros.*', 'Warner Bros', case=False, regex=True)
        self.dataframe['lead_studio'] = self.dataframe['lead_studio'].str.replace(r'.*Columbia.*', 'Columbia Pictures',
                                                                                  case=False, regex=True)
        self.dataframe['lead_studio'] = self.dataframe['lead_studio'].str.replace(r'.*Fox.*', '20th Century Fox',
                                                                                  case=False, regex=True)
        self.dataframe['lead_studio'] = self.dataframe['lead_studio'].str.replace(r'.*Disney.*',
                                                                                  'Disney',
                                                                                  case=False, regex=True)
        self.dataframe['lead_studio'] = self.dataframe['lead_studio'].str.replace(r'.The Weinstein Company.*',
                                                                                  'The Weinstein Company',
                                                                                  case=False, regex=True)
        self.dataframe['lead_studio'] = self.dataframe['lead_studio'].str.replace(r'.Independent.*',
                                                                                  'Independent',
                                                                                  case=False, regex=True)
        self.dataframe['lead_studio'] = self.dataframe['lead_studio'].str.replace(r'.Paramount.*',
                                                                                  'Paramount',
                                                                                  case=False, regex=True)


modello = ModelloMovie("../dataset/data_movies_sistemato.csv")
modello.standardizza_lead_studio()
modello.analisi_valori_univoci(modello.dataframe, ["title", "director", "genre", "audience_score", "profitability"])


