#!/usr/bin/env python3
# Task 1: Mininet-WiFi roaming and UDP test
# Student ID/password: 25086466 | UDP port: 5591
# Run: sudo python3 task1.py
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI
from mn_wifi.link import wmediumd
from mn_wifi.wmediumdConnector import interference

STUDENT_ID = "25086466"
UDP_PORT = 5591

def main():
    net = Mininet_wifi(link=wmediumd, wmediumd_mode=interference)
    sta1 = net.addStation("sta1", ip="192.168.10.1/24",
                          position="10,30,0", passwd=STUDENT_ID, encrypt="wpa2")
    udp = net.addStation("udp", ip="192.168.10.2/24",
                         position="20,30,0", passwd=STUDENT_ID, encrypt="wpa2")
    ap1 = net.addAccessPoint("ap1", ssid="AS-AP1", mode="g", channel="1",
        position="15,30,0", range=35, model="DI524",
        passwd=STUDENT_ID, encrypt="wpa2", failMode="standalone")
    ap2 = net.addAccessPoint("ap2", ssid="AS-AP2", mode="g", channel="6",
        position="85,30,0", range=35, model="DI524",
        passwd=STUDENT_ID, encrypt="wpa2", failMode="standalone")
    net.setPropagationModel(model="logDistance", exp=3)
    net.configureWifiNodes()
    net.addLink(ap1, ap2)  # Physical wired link between APs
    net.build()
    ap1.start([])
    ap2.start([])
    net.startMobility(time=0, model="RandomWayPoint", min_v=1, max_v=5)
    net.mobility(sta1, "start", time=10, position="15,30,0")
    net.mobility(sta1, "stop", time=20, position="85,30,0")
    net.stopMobility(time=21)
    try:
        net.plotGraph(max_x=110, max_y=60)
    except Exception as e:
        print("Topology GUI unavailable:", e)
    print("CLI commands:")
    print("sta1 ping -c 4 192.168.10.2")
    print("sta1 iw dev sta1-wlan0 link")
    print("udp iperf -s -u -p 5591 -i 1 &")
    print("sta1 iperf -c 192.168.10.2 -u -b 10M -t 120 -p 5591")
    CLI(net)
    net.stop()

if __name__ == "__main__":
    main()
