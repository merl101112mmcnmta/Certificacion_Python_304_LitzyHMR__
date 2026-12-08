import unittest
"""Convertir grados Celcius a Fahrenheit"""
def celcius_a_fahernheit(celcius):
    return celcius * 9 / 5 + 32
class PruevaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celcius_a_fahernheit(0),32)
    def test_temperatura_decimal(self):
        self.assertAlmostEqual(celcius_a_fahernheit(32.2), 98.96)