
import unittest
from campus_parcel.core import *
class T(unittest.TestCase):
    def test_urgency(self): self.assertGreater(Parcel("a","p","d",1,1,True).urgency(),Parcel("b","p","d",40).urgency())
    def test_plan_groups(self): self.assertEqual(plan(demo_data())[0][0],"North Gate")
    def test_buddy_capacity(self):
        m=dict(match_buddies(demo_data(),[Buddy("Lin","Dorm A",5,("North Gate","South Gate"))]))
        self.assertEqual(m["ZT-909"],"Lin")
    def test_audit_stable(self): self.assertEqual(audit(demo_data()),audit(demo_data()))
    def test_no_cross_dorm(self):
        m=dict(match_buddies([Parcel("x","p","Dorm A",1)],[Buddy("Bo","Dorm B",9)])); self.assertIsNone(m["x"])
if __name__=="__main__": unittest.main()
