from testloader import TestLoader
from testloadertest import TestLoaderTest
from testrunner import TestRunner

loader = TestLoader()
suite = loader.make_suite(TestLoaderTest)

runner = TestRunner()
runner.run(suite)