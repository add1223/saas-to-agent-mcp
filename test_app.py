from app import SaasController

def test_saas_uppercase():
    ctrl = SaasController()
    assert ctrl.process("uppercase", "hello") == "HELLO"

def test_saas_reverse():
    ctrl = SaasController()
    assert ctrl.process("reverse", "world") == "dlrow"

def test_saas_word_count():
    ctrl = SaasController()
    assert ctrl.process("word_count", "hello world") == "2"