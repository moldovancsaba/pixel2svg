import unittest


class ReleaseGate(unittest.TestCase):
    def test_deliberately_fails(self):
        self.fail("Deliberate, to check that the live site does not take a version whose tests fail.")
