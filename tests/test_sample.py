from approvaltests import verify
from approvaltests.namer import get_default_namer
from approvaltests.reporters import PythonNativeReporter


def test_minimal():
    verify("smoke", PythonNativeReporter(), namer=get_default_namer(".txt"))
