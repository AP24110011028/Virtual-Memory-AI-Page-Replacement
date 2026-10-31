"""Causal post-decision diagnostics for the frozen Original GRU."""
import csv,json,math,hashlib
from pathlib import Path
from collections import Counter,OrderedDict
import numpy as np
import torch
from src.phase2.data import load_processed,boundaries
from src.phase2.model import load_model
from src.phase2.features import History,HORIZON
from src.phase2.policy import warmup

FRAMES=(4,8,16,32,64); TEST_SIZE=150000

@torch.inference_mode()
def causal_scores(model, history, residents):
    ids,ev=history.sequence_inputs(); cand_ids,cand=history.candidate_inputs(residents,[True]*len(residents))
    state=model.encode(torch.from_numpy(ids)[None,:],torch.from_numpy(ev)[None,:]).expand(len(residents),-1)
    pred=model.score(state,torch.from_numpy(cand_ids),torch.from_numpy(cand)).clamp(0,math.log1p(HORIZON)).expm1().tolist()
    return pred,cand

def next_distance(seq, index, page):
    for j in range(index+1,len(seq)):
        if seq[j]==page:return j-index
    return len(seq)-index

def run(root):
    root=Path(root); out=root/'diagnostics/results';out.mkdir(parents=True,exist_ok=True)
    model=load_model(root/'models/gru_reuse.pt');warmup(model);torch.set_num_threads(1)
    decisions=[]; summary=[]; categories=[]
    for name in ('gcc','swim'):
        full,ops=load_processed(root/f'dataset/processed/{name}_pages.csv'); a,b=boundaries(len(full))[-1]
        pages=[int(x) for x in full[a:b]]; operations=[str(x) for x in ops[a:b]]
        for frame_count in FRAMES:
            history=History(); resident=OrderedDict(); hits=faults=0; matches=0; total_decisions=0
            for i,(page,op) in enumerate(zip(pages,operations)):
                history.observe(page,op)
                if page in resident:
                    hits+=1
                    continue
                faults+=1
                if len(resident)<frame_count:
                    resident[page]=None; continue
                residents=list(resident)
                # The following prediction is the original online GRU decision.
                predicted, cand_features=causal_scores(model,history,residents)
                gru_victim=residents[int(np.argmax(predicted))]
                # Decision is now frozen. Future values are computed only below.
                actual={p:next_distance(pages,i,p) for p in residents}
                opt_victim=max(residents,key=lambda p:actual[p])
                match=gru_victim==opt_victim; matches+=int(match);total_decisions+=1
                pred_by_page=dict(zip(residents,predicted)); errors={p:pred_by_page[p]-actual[p] for p in residents}
                margin=sorted(predicted,reverse=True)[0]-sorted(predicted,reverse=True)[1] if len(predicted)>1 else 0
                category='victim agreement' if match else ('close/ambiguous prediction' if margin <= max(1.0,0.1*max(predicted)) else ('long-range reuse underestimated' if actual[gru_victim]<actual[opt_victim] and pred_by_page[gru_victim]<pred_by_page[opt_victim] else 'short-range reuse overestimated'))
                categories.append({'dataset':name.upper(),'frame_count':frame_count,'access_step':a+i+1,'category':category,'gru_victim':gru_victim,'opt_victim':opt_victim,'prediction_margin':margin})
                decisions.append({'dataset':name.upper(),'frame_count':frame_count,'access_step':a+i+1,'requested_page':page,'resident_pages_before_replacement':json.dumps(residents),'gru_selected_victim':gru_victim,'opt_selected_victim':opt_victim,'victim_match_opt':match,'hit_or_fault':'PAGE FAULT','cumulative_hits':hits,'cumulative_faults':faults,'gru_predicted_next_use_distance':json.dumps(pred_by_page,sort_keys=True),'actual_next_use_distance':json.dumps(actual,sort_keys=True),'prediction_error':json.dumps(errors,sort_keys=True),'candidate_features':json.dumps({str(p):cand_features[k].tolist() for k,p in enumerate(residents)}), 'error_category':category})
                del resident[gru_victim]; resident[page]=None
            summary.append({'dataset':name.upper(),'frame_count':frame_count,'total_gru_replacement_decisions':total_decisions,'gru_victim_matches_opt':matches,'gru_victim_differs_from_opt':total_decisions-matches,'victim_agreement_rate':matches/total_decisions if total_decisions else 0,'original_gru_page_faults':faults,'original_gru_hits':hits,'original_gru_hit_rate':hits/len(pages)})
    fields=list(decisions[0]);
    with (out/'replacement_decisions.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(decisions)
    with (out/'diagnostic_summary.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
    with (out/'error_categories.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(categories[0]));w.writeheader();w.writerows(categories)
    wrong=[d for d in decisions if not d['victim_match_opt']]; wrong.sort(key=lambda d: max(json.loads(d['actual_next_use_distance']).values())-json.loads(d['actual_next_use_distance'])[str(d['gru_selected_victim'])],reverse=True)
    with (out/'worst_cases.csv').open('w',newline='') as f:
        cols=['dataset','frame_count','access_step','requested_page','resident_pages_before_replacement','gru_selected_victim','opt_selected_victim','gru_predicted_next_use_distance','actual_next_use_distance','prediction_error','error_category'];w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(wrong[:100])
    print(json.dumps({'decisions':len(decisions),'summary_rows':len(summary),'model_sha256':hashlib.sha256((root/'models/gru_reuse.pt').read_bytes()).hexdigest()},indent=2))

if __name__=='__main__':
    import argparse;p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);a=p.parse_args();run(a.root)
