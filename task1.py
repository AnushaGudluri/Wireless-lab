
#!/usr/bin/env python3

# Task 1: Mininet-WiFi roaming and UDP test
import matplotlib

matplotlib.use('TkAgg')

from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI
from mn_wifi.link import wmediumd
from mn_wifi.wmediumdConnector import interference

STUDENT_ID = '25086466'
UDP_PORT = 5591


def main():

    net = Mininet_wifi(
        controller=None,
        link=wmediumd,
        wmediumd_mode=interference
    )

    try:

        # Create mobile station
        sta1 = net.addStation(
            'sta1',
            ip='192.168.10.1/24',
            mac='02:00:00:00:00:01',
            position='20,25,0',
            passwd=STUDENT_ID,
            encrypt='wpa2',
            min_v=1,
            max_v=5
        )

        # Create UDP server station
        udp = net.addStation(
            'udp',
            ip='192.168.10.2/24',
            mac='02:00:00:00:00:02',
            position='65,20,0',
            passwd=STUDENT_ID,
            encrypt='wpa2'
        )

        # Create Access Point 1
        ap1 = net.addAccessPoint(
            'ap1',
            ssid='AS-AP1',
            mode='g',
            channel='1',
            position='20,30,0',
            mac='02:00:00:00:00:03',
            range=35,
            model='DI524',
            passwd=STUDENT_ID,
            encrypt='wpa2',
            failMode='standalone'
        )

        # Create Access Point 2
        ap2 = net.addAccessPoint(
            'ap2',
            ssid='AS-AP2',
            mode='g',
            channel='6',
            position='60,30,0',
            mac='02:00:00:00:00:04',
            range=35,
            model='DI524',
            passwd=STUDENT_ID,
            encrypt='wpa2',
            failMode='standalone'
        )

        # Configure propagation model
        net.setPropagationModel(
            model='logDistance',
            exp=3
        )

        # Configure wireless nodes
        net.configureWifiNodes()

        # Physical wired link between APs
        net.addLink(ap1, ap2)

        # Build and start network
        net.build()
        ap1.start([])
        ap2.start([])

        # Display network GUI before mobility
        net.plotGraph(max_x=100, max_y=60)

        # Start scheduled mobility
        # ssf = Strongest Signal First
        net.startMobility(time=0, ac_method='ssf')

        # STA1 starts moving at 10 seconds
        net.mobility(
            sta1,
            'start',
            time=10,
            position='20,25,0'
        )

        # STA1 reaches AP2 at 20 seconds
        net.mobility(
            sta1,
            'stop',
            time=20,
            position='60,25,0'
        )

        # Stop mobility simulation
        net.stopMobility(time=21)

        # Display useful commands
        print('After mobility, run these commands in the WiFi CLI:')
        print('sta1 iw dev sta1-wlan0 link')
        print('sta1 ping -c 4 192.168.10.2')
        print('udp ping -c 4 192.168.10.1')
        print('xterm sta1 udp')
        print(f'UDP xterm: iperf -s -u -p {UDP_PORT} -i 1')
        print(f'STA1 xterm: iperf -c 192.168.10.2 -u -b 10M -t 120 -p {UDP_PORT} -i 1')

        # Start Mininet-WiFi CLI
        CLI(net)

    finally:
        # Stop network and release resources
        net.stop()


if __name__ == '__main__':
    main()
