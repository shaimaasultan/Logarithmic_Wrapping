"""Check the divisor implementation against an independent sieve."""

import unittest
from math import isqrt
from composite_exclusion import classify, h_at_threshold


class CompositeExclusionTests(unittest.TestCase):
    def test_against_sieve_and_factor_witnesses(self):
        limit = 10000
        prime = bytearray(b'\x01') * (limit + 1)
        prime[0:2] = b'\x00\x00'
        for p in range(2, isqrt(limit) + 1):
            if prime[p]:
                for multiple in range(p * p, limit + 1, p):
                    prime[multiple] = 0
        for t in range(limit + 1):
            result = classify(t)
            self.assertEqual(result['status'] == 'prime', bool(prime[t]), t)
            if t >= 2 and not prime[t]:
                d, n = result['divisor'], result['sum_index']
                self.assertTrue(2 <= d <= isqrt(t), t)
                self.assertGreaterEqual(n, 4)
                self.assertEqual(result['cofactor'], n - 2)
                self.assertEqual(h_at_threshold(d, n), t)
                self.assertTrue(all(t % j for j in range(2, d)), t)

    def test_repeated_angles_do_not_decide_primality(self):
        a, b = classify(11), classify(35)
        self.assertEqual(a['ell_mod_6'], b['ell_mod_6'])
        self.assertEqual(a['angle_numerator_mod_12'], b['angle_numerator_mod_12'])
        self.assertEqual(a['status'], 'prime')
        self.assertEqual(b['status'], 'composite')
        self.assertEqual(h_at_threshold(11, 3), 11)
        self.assertEqual(h_at_threshold(11, 5), 33)

    def test_integer_boundaries(self):
        self.assertEqual(classify(-7)['status'], 'neither prime nor composite')
        self.assertEqual(classify(1009**2)['divisor'], 1009)
        self.assertEqual(classify(2**60)['divisor'], 2)
        with self.assertRaises(TypeError):
            classify(11.0)
        with self.assertRaises(TypeError):
            classify(True)
        with self.assertRaises(ValueError):
            h_at_threshold(7, 1)


if __name__ == '__main__':
    unittest.main()
