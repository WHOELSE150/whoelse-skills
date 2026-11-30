import importlib.util, pathlib, tempfile, unittest
script=pathlib.Path(__file__).resolve().parents[1]/'scripts'/'validate.py'
spec=importlib.util.spec_from_file_location('validator',script); v=importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
class ValidatorTest(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory(); self.root=pathlib.Path(self.t.name)/'demo'; self.root.mkdir()
  self.p=self.root/'SKILL.md'; self.p.write_text('---\nname: demo\ndescription: Does work when asked.\n---\nHello.\n')
 def tearDown(self): self.t.cleanup()
 def test_good(self): self.assertEqual(v.check(self.root),[])
 def test_missing(self): self.p.unlink(); self.assertIn('missing SKILL.md',v.check(self.root))
 def test_bad_name(self): self.p.write_text(self.p.read_text().replace('name: demo','name: Demo')); self.assertIn('invalid name',v.check(self.root))
 def test_wrong_directory(self): self.p.write_text(self.p.read_text().replace('name: demo','name: other')); self.assertIn('name does not match directory',v.check(self.root))
 def test_missing_link(self): self.p.write_text(self.p.read_text()+'[x](missing.md)'); self.assertTrue(any('missing link' in x for x in v.check(self.root)))
 def test_missing_backtick_reference(self): self.p.write_text(self.p.read_text()+'`references/missing.md`'); self.assertTrue(any('missing resource' in x for x in v.check(self.root)))
 def test_duplicate(self): self.p.write_text(self.p.read_text().replace('name: demo','name: demo\nname: demo')); self.assertTrue(any('duplicate' in x for x in v.check(self.root)))
if __name__=='__main__': unittest.main(verbosity=2)
