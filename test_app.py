from app import SaasController, AgentScheduler

def test_saas_uppercase():
    ctrl = SaasController()
    assert ctrl.process("uppercase", "hello") == "HELLO"

def test_saas_reverse():
    ctrl = SaasController()
    assert ctrl.process("reverse", "world") == "dlrow"

def test_saas_word_count():
    ctrl = SaasController()
    assert ctrl.process("word_count", "hello world") == "2"

def test_agent_uppercase():
    agent = AgentScheduler(model="qwen3.5:9b")
    result = agent.execute("Make text 'hello' uppercase")
    assert result == "HELLO"

def test_agent_reverse():
    agent = AgentScheduler(model="qwen3.5:9b")
    result = agent.execute("Reverse the word 'olleh'")
    assert result == "hello"

def test_agent_word_count():
    agent = AgentScheduler(model="qwen3.5:9b")
    result = agent.execute("Count words in 'hi there'")
    assert result == "2"