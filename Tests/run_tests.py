import unittest

if __name__ == "__main__":
    loader = unittest.TestLoader()
    tests = loader.discover("Tests", pattern="*_tests.py")

    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(tests)

    if not result.wasSuccessful():
        raise SystemExit(1)