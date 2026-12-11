import argparse,json,threading,time,uuid
from dataclasses import asdict
from main import simulate,alerts
import paho.mqtt.client as mqtt

def run(host="127.0.0.1",port=1883):
    subscribed=threading.Event();received_all=threading.Event();received={}
    lock=threading.Lock();topic="lab/integration/"+uuid.uuid4().hex
    expected=24
    sub=mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    pub=mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    connected=threading.Event()
    def on_connect(client,userdata,flags,reason,props):
        if reason==0:client.subscribe(topic,qos=1)
    def on_subscribe(client,userdata,mid,reasons,props):
        if all(not r.is_failure for r in reasons):subscribed.set()
    def on_message(client,userdata,msg):
        payload=json.loads(msg.payload)
        with lock:
            received[payload["sequence"]]=payload
            if len(received)==expected:received_all.set()
    sub.on_connect=on_connect;sub.on_subscribe=on_subscribe;sub.on_message=on_message
    def pub_connected(client,userdata,flags,reason,props):
        if reason==0:connected.set()
    pub.on_connect=pub_connected
    sub.connect(host,port,keepalive=20);sub.loop_start()
    try:
        if not subscribed.wait(10):raise RuntimeError("Subscription timed out")
        pub.connect(host,port,keepalive=20);pub.loop_start()
        try:
            if not connected.wait(10):raise RuntimeError("Publisher connection timed out")
            start=time.monotonic()
            for i in range(expected):
                r=simulate(i)
                info=pub.publish(topic,json.dumps({**asdict(r),"alerts":alerts(r)}),qos=1)
                info.wait_for_publish(timeout=5)
                if not info.is_published():raise RuntimeError("Unacknowledged publish")
            if not received_all.wait(10):raise RuntimeError("Missing telemetry")
            elapsed=time.monotonic()-start
            with lock:
                exact=all(received[i]=={**asdict(simulate(i)),"alerts":alerts(simulate(i))} for i in range(expected))
            if not exact:raise RuntimeError("Received payload differs")
            return {"transport":"MQTT QoS 1","unique_messages_received":len(received),"expected":expected,"payloads_match":exact,"elapsed_seconds":elapsed,"scope":"Local broker integration; synthetic telemetry, not device or hospital network validation."}
        finally:pub.disconnect();pub.loop_stop()
    finally:sub.disconnect();sub.loop_stop()
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--host",default="127.0.0.1");p.add_argument("--port",type=int,default=1883);a=p.parse_args()
    print(json.dumps(run(a.host,a.port),indent=2))
