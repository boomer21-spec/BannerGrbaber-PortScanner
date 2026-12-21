import unittest
import utils

class ParsePortsTests(unittest.TestCase):
    def test_parses_a_comma_list(self):
        self.assertEqual(utils.parse_ports("22,80,443"),[22, 80, 443])
        
    def test_strips_spaces_and_sorts(self):
        self.assertEqual(utils.parse_ports(" 80 , 22 "), [22, 80])
    
    def test_rejects_out_of_range(self):
        with self.assertRaises(ValueError):
            utils.parse_ports("70000")        
            
class SeviceNameTests(unittest.TestCase):
    def test_known_port(self):
        self.assertEqual(utils.service_name(443), "HTTPS") 
    def test_unknown_port(self):
        self.assertEqual(utils.service_name(9999), "unknown")               
            
class ExpandTargetsTests(unittest.TestCase):
    def test_dash_range_inclusive(self):
        self.assertEqual(
            utils.expand_targets("10.0.0.5-10.0.0.7"),
            ["10.0.0.5","10.0.0.6","10.0.0.7"],
        ) 
                   
    def test_cidr_Skips_network_and_broadcast(self):
        self.assertEqual(
            utils.expand_targets("192.168.1.0/30"),
            ["192.168.1.1","192.168.1.2"],
        )  
    def test_hostname_passes_through(self):
        self.assertEqual(
            utils.expand_targets("scanme.nmap.org"),
            ["scanme.nmap.org"],
        )   
        
if __name__ == "__main__":
    unittest.main()         