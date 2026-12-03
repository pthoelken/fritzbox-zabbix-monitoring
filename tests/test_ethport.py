import unittest
from unittest.mock import Mock, patch
from src import fritzbox_monitor as m

class EthernetTests(unittest.TestCase):
    def test_speeds(self):
        for speed, carrier in [(1000,1),(100,1),(0,0)]:
            lua = Mock()
            lua.ethernet_ports.return_value = {'eth':[{'ifname':'eth1','label':'LAN:2','speed':str(speed),'maxspeed':'1000','carrier':str(carrier)}]}
            result = m.collect_ethports(lua)
            self.assertEqual(result['fritzbox.ethport[eth1,speed]'],speed)
            self.assertEqual(result['fritzbox.ethport[eth1,carrier]'],carrier)
    def test_missing_speed(self):
        lua = Mock()
        lua.ethernet_ports.return_value = {'eth':[{'ifname':'eth1','label':'LAN:2','carrier':'1'}]}
        with self.assertRaises(ValueError):
            m.collect_ethports(lua)
    def test_https_header(self):
        lua = m.FritzBoxLUA('fritz.box','user','pass')
        lua.sid = 'test'
        lua._ensure_session = Mock(return_value=True)
        lua.session = Mock()
        lua.session.get.return_value.status_code = 200
        lua.ethernet_ports()
        args, kwargs = lua.session.get.call_args
        self.assertEqual(args[0],'https://fritz.box/api/v0/generic/eth_ports')
        self.assertEqual(kwargs['headers']['Authorization'],'AVM-SID test')
        self.assertFalse(kwargs['allow_redirects'])
    def test_exclusion(self):
        with patch.object(m,'EXCLUDED_ITEM_KEYS',{'test'}), patch.object(m,'ZABBIX_SERVER','localhost'), patch.object(m.subprocess,'run') as run:
            self.assertFalse(m.send_to_zabbix({'test':1}))
            run.assert_not_called()
