from discount import discount
def test_1():
    assert discount(60000000, 2000000) == 0.1
def test_2():
    assert discount(30000000, 2000000) == 0
def test_3():
    assert discount(49000000, 2000000) == 0.1
