"""Deterministic synthetic reference model; does not validate the original workbook."""
import math, statistics, csv
from pathlib import Path
# Synthetic weekly demand, no claims about a real retailer.
demand=[100,104,98,110,106,114,108,116,112,120,118,124,121,127,123,130,128,134,131,139,135,141,138,145]
def moving_average(history,n=4):
    if n<1 or len(history)<n: raise ValueError("Insufficient history")
    return statistics.mean(history[-n:])
def evaluate(values, start=12):
    rows=[]
    for i in range(start,len(values)):
        actual=values[i]; forecast=moving_average(values[:i]); naive=values[i-1]
        rows.append((i+1,actual,forecast,naive))
    def stats(col):
        errors=[abs(r[1]-r[col]) for r in rows]
        return statistics.mean(errors),sum(errors)/sum(r[1] for r in rows)
    return rows,stats(2),stats(3)
def inventory(annual_demand,order_cost,holding_cost,weekly_mean,weekly_sd,lead_weeks,z=1.645):
    if min(annual_demand,order_cost,holding_cost,weekly_mean,lead_weeks)<=0 or min(weekly_sd,z)<0: raise ValueError("Invalid inventory inputs")
    eoq=math.sqrt(2*annual_demand*order_cost/holding_cost)
    safety=z*weekly_sd*math.sqrt(lead_weeks)
    return eoq,safety,math.ceil(weekly_mean*lead_weeks+safety)
def main():
    rows,ma,naive=evaluate(demand)
    eoq,ss,rop=inventory(5200,50,5,100,20,2)
    assert round(eoq,2)==322.49 and rop==247
    assert len(rows)==12 and rows[0][2]==118.5
    assert abs(ma[1]-sum(abs(r[1]-r[2]) for r in rows)/sum(r[1] for r in rows))<1e-12
    assert inventory(5200,50,5,100,20,4)[2]>rop
    print("Synthetic rolling holdout: MAE/WAPE",ma,"naive:",naive)
    print("EOQ, safety stock, reorder point",eoq,ss,rop)
    with (Path(__file__).parent/"reference-results.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["week","actual","moving_average_4","naive"]);w.writerows(rows)
if __name__=="__main__": main()
