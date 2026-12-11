import pandas as pd
from sklearn.metrics import f1_score

df = pd.read_csv("results/agentic_results_test.csv")

#Absolute errors
df["classifier_error"] = abs(df["classifier_trl"]-df["actual"])
df["verifier_error"] = abs(df["verifier_trl"]-df["actual"])

#After Verification
print("Improved : ", (df["verifier_error"] < df["classifier_error"]).sum())
print("Worsened : ", (df["verifier_error"] > df["classifier_error"]).sum())
print("Unchanged : ", (df["verifier_error"] == df["classifier_error"]).sum())

print("Decreased TRL: ",(df["verifier_trl"] < df["classifier_trl"]).sum())
print("Increased TRL: ",(df["verifier_trl"] > df["classifier_trl"]).sum())
print("Unchanged TRL: ",(df["verifier_trl"] == df["classifier_trl"]).sum())

#Mean TRL
print("Mean actual: ", df["actual"].mean())
print("Mean classifier: ", df["classifier_trl"].mean())
print("Mean verifier: ", df["verifier_trl"].mean())

for trl,trl_group in df.groupby("actual"):
    print("TRL : ", trl)
    print("Total : ", len(trl_group))
    print("Classifier accuracy : ", (trl_group["classifier_error"] == 0).mean())
    print("Verifier accuracy : ", (trl_group["verifier_error"] == 0).mean())

    print("Classifier within one : ", (trl_group["classifier_error"] <= 1).mean())
    print("Verifier within one : ", (trl_group["verifier_error"] <= 1).mean())

    print("Classifier f1 :", f1_score(df["actual"], df["classifier_trl"],
                                      labels =[trl], average="macro"))

    print("Verifier f1 :", f1_score(df["actual"], df["verifier_trl"],
                                    labels=[trl], average="macro"))

#Changed from correct
correct_error = df[(df["classifier_error"]==0) & (df["verifier_error"] > 0 )]
print("Changed from correct : ", correct_error)