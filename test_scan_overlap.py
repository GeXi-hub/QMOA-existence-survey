import unittest
from unittest.mock import patch
from scan_overlap import *
class TestScreen(unittest.TestCase):
    def test_recovered_crt_branch(self):
        self.assertTrue(poly046partial(27,6,4374,[12],3))
        self.assertFalse(poly046partial(27,6,4375,[12],3))
        self.assertFalse(poly046(27,6,4374,[12],3))
        self.assertTrue(supported(46,tuple(sorted([4374,12]+[27]*6)),3))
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
        self.assertTrue(supported(41,(24,24,24,48,48,48,280),3))
        self.assertFalse(supported(41,(24,24,24,48,48,48,287),3))
        self.assertTrue(supported(40,tuple(sorted([1146]+[48]*3+[96]*3)),3))
        self.assertFalse(supported(40,tuple(sorted([1151]+[48]*3+[96]*3)),3))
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
        self.assertEqual(len(Q6_OLD),26)
        self.assertEqual(len(Q6),271)
        self.assertTrue(Q6_OLD <= Q6)
        self.assertEqual(set(range(8,289))-Q6,{269,275,277,278,281,283,284,285,286,287})
        self.assertEqual(len(set(range(8,1153))-(csum()|set(range(72,1153,9)))),111)
        self.assertTrue(set(range(8,949))<=csum())
    def test_increment_boundary_rules(self):
        def check(i,q,n,a,m,k):return supported(i,tuple(sorted([m,a]+[q]*n)),k)
        self.assertIn((3,3,3,3),set(conditional_parents(42,(3,3,3,3,9),2)))
        self.assertIn((3,3,3,3),set(conditional_parents(43,(3,3,3,3,3,27),2)))
        self.assertFalse(list(conditional_parents(42,(2,2,2,4,4),2))) # only odd binary r is allowed by shape
        self.assertTrue(supported(44,tuple(sorted([2]*2+[4]*5)),3))
        self.assertTrue(supported(44,tuple(sorted([2]*3+[4]*4+[8])),3))
        self.assertFalse(supported(44,tuple(sorted([2]*3+[4]*4+[9])),3))
        self.assertTrue(supported(45,tuple(sorted([3]*4+[9]*5)),3))
        self.assertFalse(supported(45,tuple(sorted([6]*4+[36]*5)),3))
        self.assertTrue(supported(46,tuple(sorted([39366,6,9]+[27]*6)),3))
        self.assertFalse(supported(46,tuple(sorted([39367,6,9]+[27]*6)),3))
        self.assertTrue(check(47,16,4,10,1024,2))
        self.assertFalse(check(47,16,4,10,1025,2))
        self.assertTrue(check(48,64,4,22,5*64**2,2))
        self.assertFalse(check(48,64,4,20,5*64**2,2))
        self.assertTrue(check(49,25,4,10,10*25**2,2))
        self.assertFalse(check(49,25,4,10,10*25**2+1,2))
        self.assertTrue(check(50,81,4,27,27*81**2,2))
        self.assertFalse(check(50,81,4,36,36*81**2,2))
        self.assertTrue(check(51,9,4,9,9*9**2,2))
        self.assertFalse(check(51,25,4,15,15*25**2,2))
        self.assertTrue(check(52,27,4,9,9*27**2,2) is False)
        self.assertTrue(check(52,81,4,9,9*81**2,2))
        self.assertTrue(check(53,25,10,15,15*25**8,2))
        self.assertFalse(check(53,25,10,15,15*25**6,3))
        self.assertTrue(check(54,25,4,15,15*25**2,2))
        self.assertFalse(check(54,25,6,15,15*25**4,2))
        self.assertTrue(check(55,16,8,12,12*16**4,3))
        self.assertFalse(check(55,16,9,12,12*16**5,3))
        self.assertTrue(check(56,16,15,16,16*16**11,3))
        self.assertFalse(check(56,16,16,16,16*16**12,3))
        self.assertTrue(check(57,25,8,15,9375,4))
        self.assertFalse(check(57,25,8,15,9376,4))
    def test_conditional_needs_parent(self):
        r={'id':'QMOA-043','formula':'synthetic','strength':'2','parties':'General','summary':'test','proof':'test'}
        target={'id':'T','dimensions':[3,3,3,3,3,27],'strength':2,'status':'existence','evidence':'source-reported construction'}
        parent={'id':'P','dimensions':[3]*4,'strength':2,'status':'existence','evidence':'source-reported construction'}
        with patch.dict(FINGERPRINTS,{'QMOA-043':signature(r)}):
            a=scan([target],[r])['QMOA-043']
            self.assertEqual(a['confirmed_matches'],[])
            self.assertEqual(a['candidate_needing_review'][0]['label'],'conditional_output_shape_parent_not_indexed')
            b=scan([target,parent],[r])['QMOA-043']
            self.assertEqual(b['confirmed_matches'][0]['parent_witness']['id'],'P')
class IncrementThird(unittest.TestCase):
    def test_new_ranges(self):
        cases=[(58,[17,6,6,6,12],2,True),(58,[4,3,3,3,6],2,False),(58,[3,5,5,5,10],2,False),(59,[2,3,3,3,4,4,4],2,True),(59,[2,2,2,2,3,3,3],2,False),(60,[98,3,7,7,7,7],2,True),(60,[99,3,7,7,7,7],2,False)]
        for i,ds,k,expected in cases:
            self.assertEqual(supported(i,tuple(sorted(ds)),k),expected)
if __name__=='__main__':unittest.main()
