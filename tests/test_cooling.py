import hashlib
import json
import math
import os
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / 'lecture-modules/cooling'


class CoolingTest(unittest.TestCase):
    def test_cooling(self):
        raw = (BASE / 'model.json').read_bytes()
        model = json.loads(raw)
        self.assertEqual((model['ambient_C'], model['initial_C'], model['validation_s']),
                         (20, 84, 180))
        diagram = (BASE / 'prediction.svg').read_bytes()
        labels = [node.text for node in ET.fromstring(diagram).findall('.//{*}text')]
        for i in range(4):
            predicted = 20 + 64 * math.exp(-model['rate_per_s'] * 60 * i)
            expected = 20 + 64 / 2**i
            self.assertAlmostEqual(predicted, expected, places=8)
            self.assertEqual(labels[3+2*i:5+2*i], [f'{expected:.1f}', str(60*i)])
        if 'COOLING_RESEARCH' in os.environ or 'COOLING_VISUAL' in os.environ:
            research = Path(os.environ['COOLING_RESEARCH'])
            visual = Path(os.environ['COOLING_VISUAL']) / 'examples/physics/cooling'
            source = (research / 'projects/cooling/observations.csv').read_bytes()
            self.assertEqual(hashlib.sha256(source).hexdigest(), model['sha256'])
            self.assertEqual((research / 'exports/cooling/model.json').read_bytes(), raw)
            self.assertEqual((visual / 'model.json').read_bytes(), raw)
            self.assertEqual((visual / 'prediction.svg').read_bytes(), diagram)
