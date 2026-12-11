#!/usr/bin/env python3
# Task 2: Seven-switch ring with REMOTE ONOS controller
# H2 is TCP client; Server2 is TCP server; port 1135.
# Run: sudo python3 task2.py
# If ONOS is remote: ONOS_IP=192.0.2.10 sudo -E python3 task2.py
import os
from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel, info

def main():
    onos_ip = os.environ.get("ONOS_IP", "127.0.0.1")
    net = Mininet(controller=None, switch=OVSSwitch, link=TCLink,
                  build=False, autoSetMacs=True)
    net.addController("onos", controller=RemoteController, ip=onos_ip, port=6653)
    switches = [net.addSwitch("s%d" % i, protocols="OpenFlow13",
                              failMode="secure") for i in range(1, 8)]
    for i in range(6):
        net.addLink(switches[i], switches[i+1])
    net.addLink(switches[6], switches[0])  # Complete the ring
    for i in range(6):
        host = net.addHost("h%d" % (i+1), ip="172.16.0.%d/16" % (i+2))
        net.addLink(host, switches[i])
    server1 = net.addHost("server1", ip="172.16.0.20/16")
    server2 = net.addHost("server2", ip="172.16.0.21/16")
    net.addLink(server1, switches[6])
    net.addLink(server2, switches[6])
    net.build()
    net.start()
    info("*** Remote ONOS controller %s:6653\n" % onos_ip)
    info("*** CLI: server2 iperf -s -p 1135 &\n")
    info("*** CLI: h2 iperf -c 172.16.0.21 -p 1135 -t 120\n")
    info("*** CLI: h2 ping -c 4 server2\n")
    CLI(net)
    net.stop()

if __name__ == "__main__":
    setLogLevel("info")
    main()
