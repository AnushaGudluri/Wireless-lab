#!/usr/bin/env python3
# Task 3: Three-switch/two-host Mininet topology with NAT.
# Run: sudo python3 task3.py
# In Mininet CLI: h1 curl -L https://YOUR-RENDER-SITE.onrender.com
from mininet.net import Mininet
from mininet.node import OVSSwitch
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel, info

def main():
    net = Mininet(controller=None, switch=OVSSwitch, link=TCLink,
                  build=False, autoSetMacs=True)
    s1, s2, s3 = [net.addSwitch("s%d" % i) for i in (1, 2, 3)]
    h1 = net.addHost("h1", ip="10.0.0.1/24", defaultRoute="via 10.0.0.254")
    h2 = net.addHost("h2", ip="10.0.0.2/24", defaultRoute="via 10.0.0.254")
    net.addLink(s1, s2)
    net.addLink(s2, s3)
    net.addLink(h1, s1)
    net.addLink(h2, s3)
    net.build()
    net.start()
    nat = net.addNAT(name="nat0", ip="10.0.0.254/24",
                     subnet="10.0.0.0/24").configDefault()
    net.addLink(nat, s2)
    info("*** Test: h1 ping -c 4 1.1.1.1\n")
    info("*** Website: h1 curl -L https://YOUR-RENDER-SITE.onrender.com\n")
    CLI(net)
    net.stop()

if __name__ == "__main__":
    setLogLevel("info")
    main()
