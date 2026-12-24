
from dataclasses import dataclass, asdict
import hashlib, json
@dataclass
class Parcel:
    code:str; point:str; dorm:str; hours_left:float; weight_kg:float=1.0; fragile:bool=False
    def urgency(self):
        s=max(0,48-self.hours_left)*2 + self.weight_kg*3 + (10 if self.fragile else 0)
        return round(s,1)
@dataclass
class Buddy:
    name:str; dorm:str; capacity_kg:float; points:tuple=()
def plan(parcels):
    groups={}
    for p in sorted(parcels,key=lambda x:-x.urgency()):
        groups.setdefault(p.point,[]).append(p)
    route=sorted(groups.items(),key=lambda kv:-max(p.urgency() for p in kv[1]))
    return [(point,[asdict(p)|{"urgency":p.urgency()} for p in ps]) for point,ps in route]
def match_buddies(parcels,buddies):
    out=[]; cap={b.name:b.capacity_kg for b in buddies}
    for p in sorted(parcels,key=lambda x:-x.urgency()):
        cands=[b for b in buddies if b.dorm==p.dorm and cap[b.name]>=p.weight_kg and (not b.points or p.point in b.points)]
        if cands:
            b=min(cands,key=lambda b:cap[b.name]); cap[b.name]-=p.weight_kg; out.append((p.code,b.name))
        else: out.append((p.code,None))
    return out
def audit(parcels):
    h="GENESIS"
    for p in parcels: h=hashlib.sha256((h+json.dumps(asdict(p),sort_keys=True)).encode()).hexdigest()
    return h[:16]
def demo_data():
    return [Parcel("SF-1024","North Gate","Dorm A",5,2.5,True),Parcel("YT-778","Library Locker","Dorm A",30,0.8),Parcel("JD-331","North Gate","Dorm B",12,4.0),Parcel("ZT-909","South Gate","Dorm A",2,1.2)]
