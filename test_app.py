import unittest
import app
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

class ControlTests(unittest.TestCase):
    def test_before_and_after(self):
        self.assertEqual(len(app.audit(app.inventory())),10)
        self.assertEqual(app.audit(app.inventory(True)),[])
    def test_controls_individually(self):
        for code,kind,key,*_ in app.CONTROLS:
            with self.subTest(control=code):
                self.assertEqual([r['control'] for r in app.audit({'x':(kind,{key:True},[])})],[code])
    def test_inventory_links_resolve(self):
        inventory=app.inventory()
        for _,_,links in inventory.values():
            self.assertTrue(set(links)<=inventory.keys())
    def test_exports(self):
        self.assertEqual(len(app.view('/export.csv',{},False)[2].splitlines()),11)
        self.assertEqual(json.loads(app.view('/export.json',{'mode':'after'},False)[2]),[])
