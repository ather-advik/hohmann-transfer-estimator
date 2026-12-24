import math,unittest
from transfer import transfer
class TransferTests(unittest.TestCase):
 def test_equal_orbits_zero(self): self.assertEqual(transfer(3.986e14,7e6,7e6),(0.,0.,0.,0.))
 def test_raises_orbit_increases_energy(self):
  a=transfer(3.986e14,7e6,14e6);b=transfer(3.986e14,14e6,7e6);self.assertAlmostEqual(a[2],b[2]);self.assertGreater(a[3],0)
 def test_higher_mu_shortens_time(self): self.assertLess(transfer(8e14,7e6,14e6)[3],transfer(4e14,7e6,14e6)[3])
 def test_invalid_radius(self):
  with self.assertRaises(ValueError): transfer(1,0,2)
