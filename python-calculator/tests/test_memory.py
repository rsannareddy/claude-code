from calculator.memory import Memory

def test_memory():
    m=Memory();m.store(5);assert m.recall()==5
