import unittest
from unittest.mock import patch
from scan_overlap import *
class TestScreen(unittest.TestCase):
    def test_known(self):
        self.assertTrue(supported(1,(6,6,6,6,12),2))
        self.assertFalse(supported(1,(2,2,2,2,3),2))
        self.assertTrue(supported(2,(2,2,4,4,4),2))
        self.assertFalse(supported(2,(2,2,2,4,8),2))
        self.assertTrue(supported(12,(6,6,6,6,12),2))
        self.assertFalse(supported(12,(4,4,4,16,16),2))
        self.assertTrue(supported(34,(16,16,16,32,32,32,127),3))
        self.assertTrue(supported(34,(8,16,16,16,32,32,32),3))
        self.assertFalse(supported(34,(7,16,16,16,32,32,32),3))
        self.assertFalse(supported(34,(24,24,24,48,48,48,48),3)) # q=6 excluded by v3
        self.assertTrue(supported(41,(24,24,24,48,48,48,288),3))
        self.assertFalse(supported(41,(24,24,24,48,48,48,280),3))
        self.assertTrue(supported(40,(24,48,48,48,96,96,96),3))
    def test_strength_and_evidence(self):
        r={'id':'QMOA-022','formula':'synthetic','strength':'2','parties':'General','summary':'test','proof':'test'}
        dims=[2,3,3,3,3,3,3]
        points=[{'id':'L-1','dimensions':dims,'strength':3,'status':'existence','evidence':'source-reported construction'},
                {'id':'L-2','dimensions':dims,'strength':1,'status':'existence','evidence':'source-method derivation'},
                {'id':'L-3','dimensions':dims,'strength':2,'status':'nonexistence','evidence':'exact bound'}]
        with patch.dict(FINGERPRINTS,{'QMOA-022':signature(r)}):
            x=scan(points,[r])['QMOA-022']
            self.assertEqual(x['confirmed_matches'][0]['label'],'confirmed_point_overlap_stronger_strength')
            self.assertEqual(x['confirmed_matches'][0]['evidence_category'],'source_reported')
            self.assertEqual(len(x['candidate_needing_review']),1)
            self.assertEqual(len(x['potential_conflicts']),1)
            y=scan(points,[dict(r,summary='changed')])['QMOA-022']
            self.assertEqual(y['status'],'review_required')
            self.assertFalse(y['confirmed_matches'])
    def test_ternary_set(self):
        self.assertFalse(supported(26,(2,3,3,3,3),1))
        self.assertEqual(len(Q6),26)
        self.assertEqual(len(set(range(8,1153))-(csum()|set(range(72,1153,9)))),111)
        self.assertTrue(set(range(8,949))<=csum())
if __name__=='__main__':unittest.main()
