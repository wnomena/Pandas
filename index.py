import pandas as pd
import numpy as np
#importation du fichier excel
data = pd.read_excel("./dataset_powerquery.xlsx")
#enlevement des espaces vides
without_na = data.dropna()
#segmentation de la date en 3 partie
data_segmented = [[str(element).split("-")[0],str(element).split("-")[1],str(element).split("-")[2]] for element in np.array(without_na["Date commande"])]
je = pd.DataFrame(data_segmented)
je.columns = ["Années","Mois","Jours"]
original_without_date_commande = without_na[["Code","Prix unitaire","Quantité vendue","Suivi paiement","Client"]]

product_name = pd.DataFrame([element.split("-")[4] for element in np.array(without_na["Produit"])])
product_name.columns = ["Nom de produit"]
date_filtrer = pd.concat([je,product_name,original_without_date_commande],axis=1,join="inner")
argent_perdue = date_filtrer[date_filtrer["Suivi paiement"] == "non-payé"]

