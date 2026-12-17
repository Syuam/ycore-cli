import unittest,tempfile,json
from pathlib import Path
from unittest.mock import patch
import ycore
class Tests(unittest.TestCase):
 def test_base(self):
  self.assertEqual(ycore.endpoint('https://example.com/v1/'),'https://example.com')
  for bad in ('https://host;echo','https://host$(id)','https://host:99999','http://localhost','https://john@example.com','https://example.com/?key=x','https://example.com/v1/v1','https://example.com/#a','https://example.com\nX'):
   with self.assertRaises(ValueError):ycore.endpoint(bad)
 def test_no_redirect(self):self.assertIsNone(ycore.NoRedirect().redirect_request())
 def test_config(self):
  with tempfile.TemporaryDirectory() as d:
   conf=ycore.templates('https://example.org','model-x')
   self.assertIn('YCORE_API_KEY',conf['codex.toml'])
   self.assertEqual(json.loads(conf['openclaw.json'])['agents']['defaults']['model']['primary'],'custom/model-x')
   ycore.export(d,conf);ycore.export(d,conf)
   self.assertEqual(len(list(Path(d).glob('*.bak-*'))),3)
 def test_check(self):
  with patch('getpass.getpass',return_value='test'),patch('urllib.request.build_opener') as op:
   op.return_value.open.return_value.__enter__.return_value.read.return_value=b'{"data":[{"id":"model"}]}'
   ycore.check('https://example.org')
   self.assertEqual(op.return_value.open.call_args.args[0].full_url,'https://example.org/v1/models')
