import unittest
from workbench.service import COMMON_MAP, COMMON_TASKS, catalog, tool
from workbench.server import TASKS
class CommonCrosswalk(unittest.TestCase):
    def test_all_tasks_and_references(self):
        self.assertEqual(set(COMMON_TASKS),set(TASKS))
        self.assertEqual(len(COMMON_TASKS),30)
        ids={f"CR-{i:02}" for i in range(1,15)}
        actual=set()
        for k,v in COMMON_TASKS.items():
            self.assertTrue(v["common_requirements"])
            self.assertEqual(len(v["common_requirements"]),len(set(v["common_requirements"])))
            self.assertLessEqual(set(v["common_requirements"]),ids)
            actual.update(v["common_requirements"])
            self.assertEqual(COMMON_MAP["mapping"][k]["acceptance_ref"],"runtime/workbench/tasks.json#"+k)
            self.assertEqual({f:v[f] for f in TASKS[k]},TASKS[k])
        self.assertEqual(actual,ids)
        self.assertEqual(catalog()["tasks"],tool("list_implementation_tasks",{}))
        for domain in {x["domain"] for x in TASKS.values()}:
            result=tool("list_implementation_tasks",{"domain":domain})
            self.assertEqual(len(result),6)
            self.assertTrue(all(v["domain"]==domain for v in result.values()))
