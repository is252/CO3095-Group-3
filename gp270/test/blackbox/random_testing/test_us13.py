import random
import unittest
from graphlib import TopologicalSorter, CycleError
from gp270.test.us13_helpers import DependencyAssertions, manager

class TestUS13Random(DependencyAssertions, unittest.TestCase):
    # RT13-01: deterministic DAGs; independent topological-sort oracle.
    def test_rt13_01_random_add(self):
        rng = random.Random(27013)
        for index in range(150):
            n = rng.randint(3, 15)
            graph = {i: [j for j in range(1, i) if rng.random() < 0.24]
                     for i in range(1, n+1)}
            a, b = rng.sample(list(graph), 2)
            m = manager(graph, projects={i:1 for i in graph})
            with self.subTest(index=index, task=a, dependency=b):
                if b in graph[a]:
                    self.reject(m, "add_dependency", (a,b), "Dependency already exists.")
                    continue
                proposed = {i:list(edges) for i,edges in graph.items()}
                proposed[a].append(b)
                try:
                    TopologicalSorter(proposed).prepare()
                except CycleError:
                    self.reject(m,"add_dependency",(a,b),"Circular dependency detected.")
                else:
                    self.change(m,"add_dependency",a,b,proposed[a])

    # RT13-02: randomly select removal of an existing edge and view the remainder.
    def test_rt13_02_random_remove_and_get(self):
        rng = random.Random(27014)
        for index in range(100):
            a = rng.randint(2, 20)
            edges = rng.sample(list(range(1,a)), rng.randint(1,a-1))
            b = rng.choice(edges)
            g = {i:[] for i in range(1,a+1)}
            g[a] = edges
            m = manager(g,projects={i:1 for i in g})
            expected = [i for i in edges if i != b]
            with self.subTest(index=index):
                self.change(m,"remove_dependency",a,b,expected)
                self.view(m,a,expected)

if __name__ == "__main__":
    unittest.main()
