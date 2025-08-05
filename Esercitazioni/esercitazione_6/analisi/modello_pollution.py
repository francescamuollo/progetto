from esercitazione_5.analisi.modello_base import ModelloBase
import pandas as pd


import numpy as np
from datetime import datetime
from sklearn.preprocessing import StandardScaler
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import pearsonr
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error

class ModelloInquinamento(ModelloBase):

    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path)

    def sistemazione_dataframe(self):
        df_sistemato = self.dataframe.copy()



modello = ModelloInquinamento("../dataset/pollution.csv")
modello.analisi_generali(modello_dataframe)
modello.analisi_valori_univoci(modello_dataframe)
