"""Rebuild the comparison after running the V2 and V3 notebooks. Python 3.13."""
from pathlib import Path
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
out = root / "comparison"
out.mkdir(exist_ok=True)
all_rows, changes, crosscheck = [], [], []
def pct(r):
    return 100*((1+r).prod()-1)

for sym in ["M","CU"]:
    v3 = root/"V3"/"results"
    v2 = root/"V2"/"results"
    ledger = pd.read_csv(v3/f"{sym}_trades.csv")
    prior = pd.read_csv(v2/f"{sym}_trades.csv")
    ev = pd.read_csv(v3/f"{sym}_events.csv")
    tab = pd.read_csv(v3/f"{sym}_summary.csv")
    wealth = pd.read_csv(v3/f"{sym}_nav.csv",header=[0,1],index_col=0)
    for model in ["V1","V2"]:
        old = prior[(prior.model==model)&(prior.report>='2024-01-01')]
        new = ledger[ledger.model==model]
        cols=['report','entry','exit','contract','side','gross','cost','net']
        pd.testing.assert_frame_equal(old[cols].reset_index(drop=True),new[cols].reset_index(drop=True),atol=1e-11)
        crosscheck.append([sym,model,len(old),pct(old.net),pct(new.net)])
    for model,sub in tab.groupby("模型",sort=False):
        trs = ledger.loc[ledger.model==model]
        a,b = (wealth[key,model].dropna() for key in ["窗口A","窗口B"])
        path = np.r_[1.,a,b*a.iloc[-1]]
        net = pct(trs.net)
        assert abs(100*(path[-1]-1)-net)<1e-8
        assert abs(pct(sub["净收益%"]/100)-net)<1e-8
        omit = pct(trs.net.drop(trs.net.idxmax())) if len(trs)>1 else np.nan
        all_rows.append([sym,model,len(ev),len(trs),*sub["净收益%"],pct(trs.gross),net,
                         100*(path/np.maximum.accumulate(path)-1).min(),pct(trs.gross-2*trs.cost),
                         omit,trs.cost.sum()*1e4])
    if sym=='M':
        for base,alt in [('等权天气','V2'),('V2','仅延后')]:
            x,y = (ledger[ledger.model==m].set_index('report') for m in [base,alt])
            dates = x.index.union(y.index)
            for day in dates:
                q = x.loc[day] if day in x.index else None
                r = y.loc[day] if day in y.index else None
                if q is not None and r is not None and q.net==r.net:continue
                changes.append([base,alt,day,q.contract if q is not None else '',r.contract if r is not None else '',
                                100*q.net if q is not None else 0,100*r.net if r is not None else 0])
    else:
        print("偏离项改变指令的事件",sum(ev["side_去尾部项"]!=ev["side_V3"]))
data = pd.DataFrame(all_rows,columns=["品种","模型","事件数","交易笔数","A净收益%","B净收益%","毛收益%","净收益%",
                                      "最大回撤%","双倍成本%","去最高一笔%","累计逐笔成本bp"])
data.to_csv(out/"metrics.csv",index=False,encoding="utf-8-sig")
pd.DataFrame(crosscheck,columns=["品种","模型","核对笔数","旧版%","复现%"]).to_csv(out/"audit.csv",index=False,encoding="utf-8-sig")
pd.DataFrame(changes,columns=["原模型","新模型","报告日","原合约","新合约","原净收益%","新净收益%"]).to_csv(out/"meal_differences.csv",index=False,encoding="utf-8-sig")
print(data.round(3).to_string(index=False))
