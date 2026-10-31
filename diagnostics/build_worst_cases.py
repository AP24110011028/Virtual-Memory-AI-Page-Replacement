import csv,json
from pathlib import Path

def main(root):
    out=Path(root)/'diagnostics/results'; rows=[]
    with (out/'replacement_decisions.csv').open() as f:
        for row in csv.DictReader(f):
            if row['victim_match_opt']!='True': continue
            continue
    with (out/'replacement_decisions.csv').open() as f:
        for row in csv.DictReader(f):
            if row['victim_match_opt']=='True': continue
            actual=json.loads(row['actual_next_use_distance'])
            gru=str(row['gru_selected_victim'])
            opt=str(row['opt_selected_victim'])
            row['_regret']=int(actual.get(gru,0))-int(actual.get(opt,0))
            rows.append(row)
    rows.sort(key=lambda x:x['_regret'])
    cols=['dataset','frame_count','access_step','requested_page','resident_pages_before_replacement','gru_selected_victim','opt_selected_victim','gru_predicted_next_use_distance','actual_next_use_distance','prediction_error','error_category']
    with (out/'worst_cases.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore');w.writeheader();w.writerows(rows[:100])
if __name__=='__main__':
    import argparse;p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);main(p.parse_args().root)
