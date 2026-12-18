import argparse,json,random,time,math
from dataclasses import dataclass,asdict
@dataclass(frozen=True)
class Reading:
    device:str; ward:str; sequence:int; temperature:float; vibration:float; battery:float

def simulate(sequence,device='pump-01',ward='ICU'):
    if type(sequence)!=int or sequence<0:raise ValueError('Expected nonnegative integer sequence')
    if not isinstance(device,str) or not device or not isinstance(ward,str) or not ward:raise ValueError('Invalid device or ward')
    r=random.Random(sequence+sum(map(ord,device))); fault=sequence%12>=9
    return Reading(device,ward,sequence,round(37+r.uniform(-1,1)+9*fault,2),round(.12+r.uniform(0,.05)+.8*fault,3),round(max(0,100-sequence*.25),2))
def alerts(reading):
    if not all(type(x) in (int,float) and math.isfinite(x) for x in (reading.temperature,reading.vibration,reading.battery)) or not 0<=reading.battery<=100 or reading.vibration<0:
        raise ValueError('Invalid telemetry; do not treat it as normal')
    return [label for label,condition in [('overtemperature',reading.temperature>42),('vibration',reading.vibration>.6),('battery_low',reading.battery<20)] if condition]
def main():
    p=argparse.ArgumentParser();p.add_argument('--mqtt');p.add_argument('--count',type=int,default=24);p.add_argument('--interval',type=float,default=.15);args=p.parse_args()
    if args.count<1 or not math.isfinite(args.interval) or args.interval<0: p.error('invalid count or interval')
    client=None
    if args.mqtt:
        import paho.mqtt.client as mqtt
        client=mqtt.Client(mqtt.CallbackAPIVersion.VERSION2);client.connect(args.mqtt,1883,60);client.loop_start()
    try:
        for n in range(args.count):
            for device,ward in [('pump-01','ICU'),('monitor-02','ER')]:
                row=simulate(n,device,ward);payload=json.dumps({**asdict(row),'alerts':alerts(row),'ts':int(time.time())});print(payload,flush=True)
                if client:
                    info=client.publish(f'hospital/{ward}/{device}/telemetry',payload,qos=1)
                    if info.rc!=0:raise RuntimeError('MQTT publish failed')
                    info.wait_for_publish(timeout=5)
                    if not info.is_published():raise RuntimeError('MQTT publish acknowledgement timed out')
            time.sleep(args.interval)
    finally:
        if client: client.disconnect();client.loop_stop()
if __name__=='__main__':main()
