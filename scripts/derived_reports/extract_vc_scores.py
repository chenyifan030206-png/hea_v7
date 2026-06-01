"""Read-only: extract VC scores from frozen Pareto and profile CSVs."""
import pandas as pd, os

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
pareto = pd.read_csv(os.path.join(ROOT, "manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv"))
prof   = pd.read_csv(os.path.join(ROOT, "manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/09_REFERENCE_PROFILE_SCALARIZATION.csv"))

vcs = {"VC-1":(25,19,23,23,4,6),"VC-2":(18,15,29,24,7,7),"VC-3":(22,15,35,18,5,5),
       "VC-4":(22,21,32,16,4,5),"VC-5":(24,20,23,23,4,6),"VC-6":(20,16,34,24,4,2),"VC-S1":(19,16,28,23,6,8)}

rows = []
for vn, (fe,co,ni,cr,al,ti) in vcs.items():
    m = pareto[(abs(pareto["Fe"]-fe)<0.5)&(abs(pareto["Co"]-co)<0.5)&(abs(pareto["Ni"]-ni)<0.5)&(abs(pareto["Cr"]-cr)<0.5)&(abs(pareto["Al"]-al)<0.5)&(abs(pareto["Ti"]-ti)<0.5)]
    if len(m) == 0:
        print(vn + ": NOT FOUND")
        continue
    r = m.iloc[0]
    cid = r["candidate_id_or_row"]
    pfs = prof[prof["candidate_id_or_row"] == cid]
    row = {"VC":vn, "Fe":int(r["Fe"]), "Co":int(r["Co"]), "Ni":int(r["Ni"]), "Cr":int(r["Cr"]), "Al":int(r["Al"]), "Ti":int(r["Ti"]),
           "O1":round(r["O1"],4), "O2":round(r["O2"],4), "O3":round(r["O3"],4), "O4":round(r["O4"],4), "O5":round(r["O5"],3),
           "pareto_front_rank":r["pareto_front_rank"], "front_membership_flag":r["front_membership_flag"],
           "chemistry_soft_penalty":r["chemistry_soft_penalty"]}
    for _, pf in pfs.iterrows():
        pn = pf["profile_name"]
        row[pn + "_score"] = round(pf["profile_score"], 4)
        row[pn + "_rank"] = pf["profile_rank"]
        row["penalty_total"] = pf["penalty_total"]
        row["OOD_warning"] = pf["OOD_warning"]
        row["uncertainty_warning"] = pf["uncertainty_warning"]
        row["chemistry_flags"] = pf["chemistry_flags"]
    rows.append(row)
    print("{}: O1={:.4f} O2={:.4f} O3={:.4f} O4={:.4f} O5={:.3f} front={}".format(vn, r["O1"], r["O2"], r["O3"], r["O4"], r["O5"], r["pareto_front_rank"]))

out = os.path.join(ROOT, "docs/final_material_pool_gap_closure/vc_score_table.csv")
pd.DataFrame(rows).to_csv(out, index=False)
print("Done: {} VCs".format(len(rows)))
