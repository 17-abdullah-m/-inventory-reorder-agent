import unittest
from runtime import SPEC, evaluate


class ExampleTests(unittest.TestCase):
    def test_decisions(self):
        cases = [(SPEC["input"], 9), (dict(SPEC["input"], **SPEC["alternative"]), 24)]
        for data, expected in cases:
            with self.subTest(data=data):
                result = evaluate(data)["result"]
                for key in ['suggested_units', 'Citrus']:
                    result = result[key]
                self.assertEqual(result, expected)

    def test_missing_fields(self):
        with self.assertRaises(ValueError):
            evaluate({})


if __name__ == "__main__":
    unittest.main()
