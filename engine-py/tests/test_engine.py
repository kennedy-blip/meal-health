import sys,unittest
sys.path.insert(0,'engine-py')
from meal_engine.rational import rational,scale,display
from meal_engine.ingredient_parser import parse_ingredient
from meal_engine.units import to_base
from meal_engine.shopping import consolidate
class EngineTests(unittest.TestCase):
 def test_exact_scaling(self): self.assertEqual(scale(rational(3,2),4,6),rational(9,4)); self.assertEqual(scale(scale(rational(5,7),3,7),7,3),rational(5,7))
 def test_display(self): self.assertEqual(display(rational(25,4)),'6 1/4'); self.assertEqual(display(rational(25,4),'decimal'),'6.25')
 def test_parser(self): self.assertEqual(parse_ingredient('2 1/2 cups flour, sifted')['amount'],rational(5,2)); self.assertTrue(parse_ingredient('1-2 eggs')['needsReview'])
 def test_units_and_pantry(self):
  need={'name':'rice','amount':to_base(rational(500),'g')['amount'],'dimension':'mass','unit':'g'}
  stock={'name':'rice','amount':to_base(rational(200),'g')['amount'],'dimension':'mass'}
  self.assertEqual(consolidate([need],[stock])['active'][0]['amount'],rational(300))
if __name__=='__main__':unittest.main()
