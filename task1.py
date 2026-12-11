#!/usr/bin/env python3
# Task 1: Mininet-WiFi roaming and UDP test
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt

from mininet.log import setLogLevel
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI
from mn_wifi.link import wmediumd
from mn_wifi.wmediumdConnector import interference

STUDENT_ID = '25086466'


def main():
    net = Mininet_wifi(controller=None, link=wmediumd,
                       wmediumd_mode=interference)
    try:
        sta1 = net.addStation('sta1', ip='192.168.10.1/24',
                              mac='02:00:00:00:00:01',
                              position='20,25,0', passwd=STUDENT_ID,
                              encrypt='wpa2', min_v=1, max_v=5)
        udp = net.addStation('udp', ip='192.168.10.2/24',
                             mac='02:00:00:00:00:02',
                             position='65,20,0', passwd=STUDENT_ID,
                             encrypt='wpa2')
        ap1 = net.addAccessPoint('ap1', ssid='AS-AP1', mode='g',
                                 channel='1', position='20,30,0',
                                 mac='02:00:00:00:00:03', range=35,
                                 model='DI524', passwd=STUDENT_ID,
                                 encrypt='wpa2', failMode='standalone')
        ap2 = net.addAccessPoint('ap2', ssid='AS-AP2', mode='g',
                                 channel='6', position='60,30,0',
                                 mac='02:00:00:00:00:04', range=35,
                                 model='DI524', passwd=STUDENT_ID,
                                 encrypt='wpa2', failMode='standalone')
        net.setPropagationModel(model='logDistance', exp=3)
        net.configureWifiNodes()
        net.addLink(ap1, ap2)
        # Register the plot and mobility before building the network.
        net.plotGraph(max_x=100, max_y=60)
        net.startMobility(time=0, ac_method='ssf')
        net.mobility(sta1, 'start', time=10, position='20,25,0')
        net.mobility(sta1, 'stop', time=20, position='60,25,0')
        net.stopMobility(time=21)

        net.build()
        ap1.start([])
        ap2.start([])

        # Show any figure created by Mininet-WiFi without blocking the CLI.
        plt.show(block=False)
        plt.pause(0.1)
        CLI(net)
    finally:
        net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    main()
