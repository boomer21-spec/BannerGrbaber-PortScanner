import unittest
import banner

class ParseServiceTests(unittest.TestCase):
    def test_ssh_banner(self):
        text = "SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.4"
        self.assertEqual(banner.parse_service(text), "OpenSSH 9.6")
    def test_nginx_server_handler(self):
        self.assertEqual(
            banner.parse_service("Server: nginx/1.24.0"),
            "nginx 1.24.0",
        )
    def test_unknown_and_none_are_clean(self):
        self.assertIsNone(banner.parse_service("random noise"))
        self.assertIsNone(banner.parse_service(None))  
 
 
if __name__ == "__main__":
    unittest.main()       
                                              