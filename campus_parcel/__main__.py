
from .core import *
def main():
    ps=demo_data(); buddies=[Buddy("Lin","Dorm A",5,("North Gate","South Gate")),Buddy("Mei","Dorm B",6)]
    print("CampusParcel demo - one trip, no forgotten parcels")
    for point,items in plan(ps):
        print(f"\nPickup point: {point}")
        for i in items: print(f"  {i['code']} dorm={i['dorm']} hours_left={i['hours_left']} weight={i['weight_kg']}kg urgency={i['urgency']}")
    print("\nBuddy matches (same dorm, capacity checked):")
    for code,name in match_buddies(ps,buddies): print(f"  {code} -> {name or 'self pickup'}")
    print(f"\nAudit hash: {audit(ps)}  parcels={len(ps)} points={len(plan(ps))}")
    print("Offline stdlib only. No real parcel data, no carrier API.")
if __name__=="__main__": main()
