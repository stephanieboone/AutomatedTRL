#%%
## testing/exploring what the TechPort df looks like... looking specifically at TRL values

import pandas as pd

df = pd.read_pickle("techport_df.pkl")

print(df[["projectId", "trlBegin", "trlCurrent", "trlEnd"]].to_string(index=False))

print("Missing current TRLs:", df["trlCurrent"].isna().sum())



# %%
