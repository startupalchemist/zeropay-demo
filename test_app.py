import unittest
from app import net_pay
from decimal import Decimal

class DemoTest(unittest.TestCase):
    def test_net(self):
        self.assertEqual(net_pay(2500, [400, 100]), Decimal("2000.00"))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            net_pay(100, [101])

if __name__ == '__main__':
    unittest.main()
