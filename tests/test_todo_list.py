import unittest

class TestTodoList(unittest.TestCase):
    def test_add_task(self):
        tasks = []
        tasks.append({"title": "Test", "done": False})
        self.assertEqual(len(tasks), 1)
        self.assertNotEqual(tasks[0]["title"], "TestBug")

    def test_mark_done(self):
        tasks = [{"title": "Test", "done": False}]
        tasks[0]["done"] = True
        self.assertTrue(tasks[0]["done"])

if __name__ == "__main__":
    unittest.main()
