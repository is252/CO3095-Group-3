import random
import unittest
from gp270.test.us17_helpers import PersistenceAssertions, project, task, member, account, empty, data

class TestUS17Random(PersistenceAssertions, unittest.TestCase):
    # RT17-01: valid randomly generated project graphs with independent roundtrip oracle.
    def test_rt17_01_random_roundtrips(self):
        rng=random.Random(27017)
        for index in range(70):
            n=rng.randint(1,8)
            d=empty(); d["projects"]=[project(1,"Random project")]
            d["projects"][0]["budget"]=rng.randint(0,1000000)
            d["team_members"]=[member(1,"Tester",[1])]
            d["users"]=[account("Tester","tester@example.com")]
            for tid in range(1,n+1):
                t=task(tid,1,[i for i in range(1,tid) if rng.random()<0.3])
                t["estimated_hours"]=rng.randint(1,1000)
                d["tasks"].append(t)
            d["future"]={"random":[rng.randint(-100,100),None,"café"]}
            with self.subTest(index=index):
                self.roundtrip(d)

    # RT17-02: inject invalid values by known partitions, preserve prior save.
    def test_rt17_02_random_invalid_save(self):
        rng=random.Random(27018)
        for index in range(60):
            d=data()
            choice=index%6
            if choice==0:
                d["projects"][0]["budget"]=-rng.uniform(0.01,100)
            elif choice==1:
                d["tasks"][0]["project_id"]=rng.randint(50,100)
            elif choice==2:
                d["tasks"][0]["estimated_hours"]=1000+rng.randint(1,10000)
            elif choice==3:
                d["tasks"][0]["dependencies"]=[rng.randint(50,100)]
            elif choice==4:
                d["team_members"][0]["available_hours"]=-rng.randint(1,100)
            else:
                d["projects"][0]["name"]=" "*rng.randint(0,20)
            with self.subTest(index=index,partition=choice):
                self.invalid_save(d)

if __name__ == "__main__":
    unittest.main()
