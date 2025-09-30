from testloader import TestLoader
from testcasetest import TestCaseTest
from testsuitetest import TestSuiteTest
from testloadertest import TestLoaderTest
from testsuite import TestSuite
from testrunner import TestRunner

loader = TestLoader()
test_case_suite = loader.make_suite(TestCaseTest)
test_suite_suite = loader.make_suite(TestSuiteTest)
test_load_suite = loader.make_suite(TestLoaderTest)

suite = TestSuite()
suite.add_test(test_case_suite)
suite.add_test(test_suite_suite)
suite.add_test(test_load_suite)

runner = TestRunner()
runner.run(suite)