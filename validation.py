from main import simulate,alerts
from collections import Counter
from dataclasses import asdict

def evaluate():
    devices=[('pump-01','ICU'),('monitor-02','ER'),('ventilator-03','General')]
    counters=Counter();expected=0;misses=0;false_faults=0;records=0
    by_device={}
    for device,ward in devices:
        count=Counter()
        for i in range(480):
            r=simulate(i,device,ward);flags=alerts(r);records+=1
            injected=i%12>=9;expected+=int(injected)
            both={'overtemperature','vibration'}.issubset(flags)
            misses+=int(injected and not both)
            false_faults+=int(not injected and bool({'overtemperature','vibration'}&set(flags)))
            count.update(flags);counters.update(flags)
        by_device[device]=dict(count)
    return {'simulated_readings':records,'injected_fault_samples':expected,'missed_injected_faults':misses,'false_fault_samples':false_faults,'alerts_by_type':dict(counters),'alerts_by_device':by_device,'example':asdict(simulate(10)),'warning':'Deterministic simulator replay; not a broker transport or hardware test.'}

if __name__=='__main__':
    import json
    print(json.dumps(evaluate(),indent=2,allow_nan=False))
