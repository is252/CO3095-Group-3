#  This file was automatically generated using Pynguin.

import pytest
import sys
import source.task

task_ = sys.modules["source.task"]


def test_0():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []


def test_1():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()


def test_2():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)


def test_3():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()


def test_4():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()


def test_5():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)


def test_6():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(projects=var_8)
    task_.Task()


def test_7():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(projects=var_8)


def test_8():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)


def test_9():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()


def test_10():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []


def test_11():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task(tasks={})


def test_12():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()


def test_13():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)


def test_14():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()


def test_15():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []


def test_16():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()


def test_17():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()


def test_18():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()


def test_19():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_23 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_23.detect_overdue_tasks()
    task_.Task(projects=var_23)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)


def test_20():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21.detect_overdue_tasks()
    task_.Task(projects=var_21)


def test_21():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)


def test_22():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()


def test_23():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(team_members=(True, 0), projects=["kj]SMU }?\trw"])


def test_24():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=var_6)


def test_25():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(projects=var_11)
    task_.Task(projects=var_2)


def test_26():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task(projects=[])


def test_27():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task()
    var_25 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_35 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_35.detect_overdue_tasks()
    task_.Task(projects=var_35)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(tasks=var_25)


def test_28():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)


def test_29():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()


def test_30():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(projects=var_20)
    var_2.detect_overdue_tasks()


def test_31():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)


def test_32():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    var_25 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25.detect_overdue_tasks()
    var_25.detect_overdue_tasks()
    task_.Task(tasks=var_25)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_22)


def test_33():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_16)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_24 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_24.detect_overdue_tasks()
    task_.Task(projects=var_24)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()


def test_34():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()


def test_35():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    var_23 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23.detect_overdue_tasks()
    var_23.detect_overdue_tasks()
    task_.Task(tasks=var_23)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_36():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(projects=[])


def test_37():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    var_1.detect_overdue_tasks()


def test_38():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    var_15 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_15.detect_overdue_tasks()
    var_15.detect_overdue_tasks()
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task()
    task_.Task(tasks=("priority", 1))


def test_39():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = float
    task_.Task(tasks=var_8, projects=-1275.34)


def test_40():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(team_members=var_7, projects=var_4)


def test_41():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    var_14.detect_overdue_tasks()
    task_.Task(tasks=var_14)
    task_.Task()
    var_19 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_26 = task_.Task()
    var_27 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27.detect_overdue_tasks()
    task_.Task(projects=var_27)
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(projects=False)
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26.search_tasks()


def test_42():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    task_.Task(projects=var_16)
    task_.Task()
    var_20 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_20)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    var_34 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34.detect_overdue_tasks()
    var_34.detect_overdue_tasks()
    task_.Task(tasks=var_34)


def test_43():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9.detect_overdue_tasks()
    var_9.detect_overdue_tasks()
    task_.Task(tasks=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(projects=[])
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task(team_members=())


def test_44():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    var_13 = task_.Task(tasks=var_12)
    task_.Task()
    var_15 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_15.detect_overdue_tasks()
    var_15.detect_overdue_tasks()
    task_.Task(tasks=var_15)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_13)


def test_45():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)


def test_46():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()


def test_47():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()


def test_48():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    var_13 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=var_13)


def test_49():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_1.detect_overdue_tasks()
    task_.Task()


def test_50():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    var_30 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_30.detect_overdue_tasks()
    var_30.detect_overdue_tasks()
    task_.Task(tasks=var_30)
    task_.Task()
    var_35 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_35)
    task_.Task(team_members=(2120,))


def test_51():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    var_16 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16.detect_overdue_tasks()
    var_16.detect_overdue_tasks()
    task_.Task(tasks=var_16)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()


def test_52():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(projects=var_18)
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    task_.Task()
    task_.Task()
    task_.Task()
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(projects=False)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    var_36 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36.detect_overdue_tasks()
    var_36.detect_overdue_tasks()
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(projects=False)
    var_42 = lambda *args, **kwargs: []
    task_.Task(tasks=var_42)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_22.search_tasks()


def test_53():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)


def test_54():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task(projects=[])
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()


def test_55():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task()


def test_56():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11.detect_overdue_tasks()
    var_11.detect_overdue_tasks()
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_23 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_23)
    task_.Task()
    task_.Task(projects=False)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()


def test_57():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)


def test_58():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_38 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_38.detect_overdue_tasks()
    task_.Task(projects=var_38)
    task_.Task()


def test_59():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_30 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_30)
    task_.Task(team_members=b"\xeb\x9cn\x94")


def test_60():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(projects=var_8)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    var_26 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26.detect_overdue_tasks()
    var_26.detect_overdue_tasks()
    task_.Task(tasks=var_26)
    task_.Task()
    var_31 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_31)
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_39)
    var_42 = lambda *args, **kwargs: []
    task_.Task(tasks=var_42)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()


def test_61():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    task_.Task(team_members=var_4)


def test_62():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task()
    task_.Task(projects=False)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    var_22 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22.detect_overdue_tasks()
    var_22.detect_overdue_tasks()
    task_.Task(tasks=var_22)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_63():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    var_3 = task_.Task()
    var_4 = var_3.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(projects=var_8)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=var_4, projects=var_14)


def test_64():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)


def test_65():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(projects=var_25)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()


def test_66():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    var_3 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    var_10 = bool
    task_.Task(tasks=var_3, projects=var_10)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()


def test_67():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_21 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_25 = task_.Task()
    var_26 = var_25.detect_overdue_tasks()
    task_.Task(team_members=var_26)
    var_28 = bool
    task_.Task(tasks=var_21, projects=var_28)
    task_.Task()
    var_31 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_31)
    task_.Task()


def test_68():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_6)
    task_.Task()
    task_.Task()
    var_11 = task_.Task(projects=False)
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    var_16 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    var_23 = bool
    task_.Task(tasks=var_16, projects=var_23)
    task_.Task()
    task_.Task(projects=var_11)


def test_69():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_23 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_23.detect_overdue_tasks()
    task_.Task(projects=var_23)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_31 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_31)
    task_.Task()
    task_.Task(projects=False)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=var_26, team_members=None)


def test_70():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    var_14.detect_overdue_tasks()
    task_.Task(tasks=var_14)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_23)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    var_28 = task_.Task()
    var_29 = var_28.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_36 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_36.detect_overdue_tasks()
    task_.Task(projects=var_36)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_44 = lambda *args, **kwargs: []
    task_.Task(tasks=var_44)
    task_.Task()
    task_.Task(projects=[])
    var_0.detect_overdue_tasks()


def test_71():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_16)
    var_19 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_19.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    task_.Task(tasks=var_3, team_members=2882.62)


def test_72():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    var_9 = task_.Task()
    var_9.detect_overdue_tasks()
    task_.Task(projects=[])
    task_.Task()
    var_9.search_tasks()


def test_73():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()


def test_74():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_18 = bool
    task_.Task(tasks=var_11, projects=var_18)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=270.25)


def test_75():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()


def test_76():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    var_17 = task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_23 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_23.detect_overdue_tasks()
    task_.Task(projects=var_23)
    task_.Task()
    task_.Task(projects=var_17)


def test_77():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []


def test_78():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_31 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_31.detect_overdue_tasks()
    task_.Task(projects=var_31)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_37 = lambda *args, **kwargs: []
    task_.Task(tasks=var_37)
    task_.Task()
    var_40 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_40.detect_overdue_tasks()
    var_40.detect_overdue_tasks()
    task_.Task(tasks=var_40)
    var_44 = lambda *args, **kwargs: []
    task_.Task(tasks=var_44)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_55 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_55.detect_overdue_tasks()
    task_.Task(projects=var_55)
    task_.Task(projects=False)


def test_79():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(projects=[])
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(team_members=var_13)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_26)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    var_31 = task_.Task()
    var_32 = var_31.detect_overdue_tasks()
    task_.Task(team_members=var_32)
    task_.Task()


def test_80():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=2350, projects=var_6)


def test_81():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    var_10 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_10)
    task_.Task(tasks=True)


def test_82():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_10 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_10.detect_overdue_tasks()
    task_.Task(projects=var_10)


def test_83():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_11)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    var_22 = task_.Task()
    var_23 = var_22.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=var_13)


def test_84():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    var_12 = bool
    task_.Task(tasks=var_5, projects=var_12)
    task_.Task(tasks=-4263.33)


def test_85():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)


def test_86():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_23 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_23.detect_overdue_tasks()
    task_.Task(projects=var_23)
    var_26 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_30 = task_.Task()
    var_31 = var_30.detect_overdue_tasks()
    task_.Task(team_members=var_31)
    var_33 = bool
    task_.Task(tasks=var_26, projects=var_33)
    task_.Task(team_members=var_2, projects=var_26)


def test_87():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task()
    task_.Task(projects=False)
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(projects=var_18)
    task_.Task()
    var_22 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_22)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()


def test_88():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    var_7.detect_overdue_tasks()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    var_22 = task_.Task()
    var_23 = var_22.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    task_.Task(team_members=var_7, projects=810)


def test_89():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    var_9 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_9)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()


def test_90():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    var_10 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10.detect_overdue_tasks()
    var_10.detect_overdue_tasks()
    task_.Task(tasks=var_10)
    task_.Task()


def test_91():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_27 = task_.Task()
    var_28 = var_27.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_28)
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_42 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_42.detect_overdue_tasks()
    task_.Task(team_members=var_42)


def test_92():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_2.team_members == (-1056 - 656.7558258j)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_8)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    var_20 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20.detect_overdue_tasks()
    var_20.detect_overdue_tasks()
    task_.Task(tasks=var_20)
    var_24 = task_.Task()
    var_25 = var_24.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(team_members=True)


def test_93():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    task_.Task()
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_22)
    task_.Task()
    task_.Task(projects=False)
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    var_33 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_33.detect_overdue_tasks()
    var_33.detect_overdue_tasks()
    task_.Task(tasks=var_33)
    task_.Task()


def test_94():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    var_8 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_8)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    var_12 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_16 = task_.Task()
    var_17 = var_16.detect_overdue_tasks()
    task_.Task(team_members=var_17)
    var_19 = bool
    task_.Task(tasks=var_12, projects=var_19)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_26)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()


def test_95():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"


def test_96():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = task_.Task()
    var_7 = var_6.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    var_9 = bool
    task_.Task(tasks=var_2, projects=var_9)
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_25 = task_.Task()
    var_26 = var_25.detect_overdue_tasks()
    task_.Task(team_members=var_26)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_97():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_98():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(projects=[])
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_26 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_26.detect_overdue_tasks()
    task_.Task(projects=var_26)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")


def test_99():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()


def test_100():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_8)
    task_.Task(projects="S<1}bEYj")
    task_.Task()


def test_101():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_13 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_13)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(
        projects=[
            False,
            "name,deadline,Duplicate dependency.,deadline",
            "this is an invalid date formatpriority",
        ]
    )


def test_102():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    var_21 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21.detect_overdue_tasks()
    var_21.detect_overdue_tasks()
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task()
    task_.Task()
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_36.detect_overdue_tasks()
    task_.Task(team_members=var_36)
    var_21.detect_overdue_tasks()


def test_103():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(tasks=None, team_members=None)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_27 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27.detect_overdue_tasks()
    task_.Task(projects=var_27)
    task_.Task()


def test_104():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)


def test_105():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    task_.Task(tasks=None, team_members=None)
    var_3 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    var_10 = bool
    task_.Task(tasks=var_3, projects=var_10)
    task_.Task()


def test_106():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    var_11 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_14)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects="S<1}bEYj")
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task(tasks=var_11)


def test_107():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()


def test_108():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()


def test_109():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)


def test_110():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.team_members == []
    var_3 = var_2.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_3)
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    var_11 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_15, team_members=var_11)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(projects=var_22)
    task_.Task()
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task(team_members="Jz=s1YH0L|,7")


def test_111():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)


def test_112():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    task_.Task(tasks=None, team_members=None)
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    var_14.detect_overdue_tasks()
    task_.Task(tasks=var_14)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(team_members=500)


def test_113():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task(tasks=None, team_members=None)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_19 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_19.detect_overdue_tasks()
    task_.Task(projects=var_19)
    task_.Task()
    var_23 = task_.Task()
    var_24 = var_23.detect_overdue_tasks()
    task_.Task(team_members=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_24)
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task(tasks=var_30, team_members=())


def test_114():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2.detect_overdue_tasks()


def test_115():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    var_16 = bool
    task_.Task(tasks=var_9, projects=var_16)
    task_.Task()
    task_.Task()
    var_21 = task_.Task()
    task_.Task(tasks=var_21, team_members=var_0, projects=var_16)


def test_116():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")


def test_117():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_7)
    task_.Task(projects=var_2)


def test_118():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=())


def test_119():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_40 = lambda *args, **kwargs: []
    task_.Task(tasks=var_40)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()


def test_120():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(projects=var_25)


def test_121():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_6 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_6)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_10, team_members=var_6)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_32 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_32)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")


def test_122():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    task_.Task(tasks=var_7)


def test_123():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_21 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_21)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_25 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_25, team_members=var_21)
    task_.Task()
    var_28 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_28)
    task_.Task(projects="S<1}bEYj")
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    var_36 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_36)
    task_.Task(team_members=3)


def test_124():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    task_.Task(tasks=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_14)
    var_16 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    var_23 = bool
    task_.Task(tasks=var_16, projects=var_23)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects="S<1}bEYj")
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_40 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_40)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()


def test_125():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)


def test_126():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    var_22 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22.detect_overdue_tasks()
    var_22.detect_overdue_tasks()
    task_.Task(tasks=var_22)
    task_.Task(team_members=")%a<cee:Bn|]N)0rhY")


def test_127():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = task_.Task()
    var_7 = var_6.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_7)
    var_13 = list
    task_.Task(tasks=var_13)
    task_.Task()
    var_16 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_16)
    task_.Task(team_members=None)


def test_128():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_10)
    task_.Task()
    var_17 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_17)
    task_.Task()
    var_21 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_21)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_25 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_25, team_members=var_21)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_31 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_35 = task_.Task()
    var_36 = var_35.detect_overdue_tasks()
    task_.Task(team_members=var_36)
    var_38 = bool
    task_.Task(tasks=var_31, projects=var_38)
    var_40 = lambda *args, **kwargs: []
    task_.Task(tasks=var_40)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_46 = lambda *args, **kwargs: []
    task_.Task(tasks=var_46)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members={169})


def test_129():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    assert var_4.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    var_14.detect_overdue_tasks()
    task_.Task(tasks=var_14)
    task_.Task()
    var_19 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_23, team_members=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    var_28 = task_.Task()
    var_29 = var_28.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()


def test_130():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    var_1.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=None)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(projects=False)
    var_11 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_23 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_23)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_27 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_27, team_members=var_23)
    task_.Task()
    task_.Task(projects=False)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_11)


def test_131():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task()
    task_.Task()
    task_.Task()
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_22)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    var_39 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39.detect_overdue_tasks()
    var_39.detect_overdue_tasks()
    task_.Task(tasks=var_39)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_48 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_48.detect_overdue_tasks()
    task_.Task(projects=var_48)
    var_51 = lambda *args, **kwargs: []
    task_.Task(tasks=var_51)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_56 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_56.detect_overdue_tasks()
    task_.Task(team_members=var_56)
    task_.Task(projects={})


def test_132():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task()
    var_6 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_6)
    task_.Task(tasks=None, team_members=None)
    task_.Task()
    task_.Task()
    task_.Task()
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_22)
    var_28 = task_.Task()
    var_29 = var_28.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_29)
    var_35 = list
    task_.Task(tasks=var_35)


def test_133():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()


def test_134():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(projects=[])
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(team_members=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_24 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_24.detect_overdue_tasks()
    task_.Task(projects=var_24)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_32)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_40 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_40)
    var_42 = task_.Task()
    var_43 = var_42.detect_overdue_tasks()
    task_.Task(team_members=var_43)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_43)
    var_49 = list
    task_.Task(tasks=var_49)


def test_135():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_22)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_28 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_32 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_32, team_members=var_28)


def test_136():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = var_3.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=var_5)


def test_137():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=False)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    var_28 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28.detect_overdue_tasks()
    var_28.detect_overdue_tasks()
    task_.Task(tasks=var_28)
    task_.Task()


def test_138():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(projects=[])
    var_16 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    var_23 = bool
    task_.Task(tasks=var_16, projects=var_23)
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    task_.Task(projects=-860.28)


def test_139():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    task_.Task(projects=False)


def test_140():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_14)
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task()
    var_27 = var_26.detect_overdue_tasks()
    task_.Task(team_members=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_27)
    var_33 = list
    task_.Task(tasks=var_33)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_41 = lambda *args, **kwargs: []
    task_.Task(tasks=var_41)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()


def test_141():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_12)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21.detect_overdue_tasks()
    task_.Task(projects=var_21)
    task_.Task()
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    task_.Task()


def test_142():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()


def test_143():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(projects=var_15)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=1444.02)
    var_26 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_30 = task_.Task()
    var_31 = var_30.detect_overdue_tasks()
    task_.Task(team_members=var_31)
    var_33 = bool
    task_.Task(tasks=var_26, projects=var_33)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    task_.Task()
    task_.Task(projects=[])


def test_144():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_11)
    var_17 = list
    task_.Task(tasks=var_17)


def test_145():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9.detect_overdue_tasks()
    var_9.detect_overdue_tasks()
    task_.Task(tasks=var_9)
    var_13 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    var_20 = bool
    task_.Task(tasks=var_13, projects=var_20)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    var_33 = task_.Task()
    var_33.detect_overdue_tasks()
    task_.Task()
    task_.Task(team_members="C{Hk4i", projects=var_33)


def test_146():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    task_.Task(tasks=var_7)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    var_13 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(projects=var_22)
    task_.Task()


def test_147():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_12 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_12)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_16 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_16, team_members=var_12)
    task_.Task()


def test_148():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    var_18 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_18)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_22 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_22, team_members=var_18)
    var_24 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_24)
    task_.Task(tasks=None, team_members=None)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_35 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_35)
    task_.Task(team_members=var_24)


def test_149():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_14, team_members=var_10)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task(projects=-833.48)


def test_150():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    var_4 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_4)
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11.detect_overdue_tasks()
    var_11.detect_overdue_tasks()
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(projects=var_20)
    task_.Task()


def test_151():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = task_.Task()
    var_4 = var_3.detect_overdue_tasks()
    task_.Task(team_members=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_4)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(projects=var_25)
    task_.Task()
    var_29 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_29.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task(projects=False)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_46 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_46)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_50 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_50, team_members=var_46)


def test_152():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(projects=var_15)
    task_.Task()
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_30 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_34 = task_.Task()
    var_35 = var_34.detect_overdue_tasks()
    task_.Task(team_members=var_35)
    var_37 = bool
    task_.Task(tasks=var_30, projects=var_37)
    task_.Task()
    task_.Task(projects=False)
    var_41 = lambda *args, **kwargs: []
    task_.Task(tasks=var_41)
    task_.Task()
    var_44 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_44.detect_overdue_tasks()
    var_44.detect_overdue_tasks()
    task_.Task(tasks=var_44)
    var_48 = lambda *args, **kwargs: []
    task_.Task(tasks=var_48)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()


def test_153():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_2)


def test_154():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    task_.Task()
    task_.Task()
    var_20 = task_.Task(projects=False)
    var_21 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_20)
    task_.Task()
    task_.Task(projects=False)
    var_25 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_25)
    var_27 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27.detect_overdue_tasks()
    task_.Task(team_members=var_27)
    var_21.search_tasks(sort_by=None)


def test_155():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(projects=[])
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_37 = lambda *args, **kwargs: []
    task_.Task(tasks=var_37)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_42 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_42)
    task_.Task(tasks=None, team_members=None)
    var_47 = lambda *args, **kwargs: []
    task_.Task(tasks=var_47)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_53 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_57 = task_.Task()
    var_58 = var_57.detect_overdue_tasks()
    task_.Task(team_members=var_58)
    var_60 = bool
    task_.Task(tasks=var_53, projects=var_60)
    task_.Task()


def test_156():
    var_0 = task_.Task(projects=1749)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == 1749
    var_0.detect_overdue_tasks()


def test_157():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []


def test_158():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=False)
    var_5 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()


def test_159():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(projects=[])
    var_28 = task_.Task()
    var_29 = var_28.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()


def test_160():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=None)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_14)
    var_20 = list
    task_.Task(tasks=var_20)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=1749)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_41 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_41.detect_overdue_tasks()
    task_.Task(projects=var_41)
    task_.Task()


def test_161():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_11 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_11)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task()


def test_162():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_35 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_35.detect_overdue_tasks()
    task_.Task(projects=var_35)
    task_.Task()
    task_.Task(projects=1749)
    task_.Task(team_members=var_0)


def test_163():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = task_.Task()
    var_3 = var_2.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_6)
    task_.Task()
    task_.Task(projects=1444.02)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_26 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_26.detect_overdue_tasks()
    task_.Task(projects=var_26)
    task_.Task()


def test_164():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    var_13 = bool
    task_.Task(tasks=var_6, projects=var_13)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects="S<1}bEYj")
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=1444.02)


def test_165():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"\x81I\xfb/aW;\xa3\xb4\xa1\x8c\xebs", projects=var_11)


def test_166():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=None)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(projects=var_18)
    task_.Task()
    var_22 = task_.Task()
    var_23 = var_22.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_23)
    var_29 = list
    task_.Task(tasks=var_29)
    var_0.detect_overdue_tasks()


def test_167():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4 = var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task()
    task_.Task()
    var_11 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_18 = bool
    task_.Task(tasks=var_11, projects=var_18)
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    task_.Task(tasks=var_2, team_members=var_4, projects=var_0)


def test_168():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    task_.Task()


def test_169():
    var_0 = task_.Task(team_members=complex(1683.0, 1987.52784))
    assert var_0.tasks == []
    assert var_0.team_members == (1683 + 1987.52784j)
    assert var_0.projects == []


def test_170():
    var_0 = task_.Task(team_members=complex(1683.0, 1987.52784))
    assert var_0.tasks == []
    assert var_0.team_members == (1683 + 1987.52784j)
    assert var_0.projects == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task(team_members=var_6, projects=[True, 3])


def test_171():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_7)
    var_10 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_10)
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(team_members=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_13)
    var_19 = list
    task_.Task(tasks=var_19)
    task_.Task()


def test_172():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_43 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_43.detect_overdue_tasks()
    task_.Task(projects=var_43)
    var_46 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_46.detect_overdue_tasks()
    task_.Task(team_members=var_46)
    task_.Task()
    task_.Task(projects=False)
    var_51 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_51)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()


def test_173():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_9 = task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(projects=[])
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=None)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_46 = lambda *args, **kwargs: []
    task_.Task(tasks=var_46)
    task_.Task(tasks=None, projects=var_9)


def test_174():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    var_10 = bool
    task_.Task(tasks=var_3, projects=var_10)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task(projects=1444.02)
    task_.Task(tasks=None, team_members=None)
    task_.Task(team_members=complex(1683.0, 1987.52784))


def test_175():
    var_0 = task_.Task(projects=1749)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == 1749
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects="S<1}bEYj")
    task_.Task(projects=1444.02)
    task_.Task(tasks=complex(1672.013262, -299.5))


def test_176():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_11)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_15 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_15)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_19 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_19, team_members=var_15)
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()


def test_177():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_12)
    task_.Task(tasks=None, team_members=None)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_23 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_23)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_27 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_27, team_members=var_23)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(team_members=complex(1307.9287183, 2985.79))


def test_178():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    var_6 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_6)
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_16 = task_.Task()
    task_.Task(projects=False)
    var_16.detect_overdue_tasks()
    task_.Task(team_members=complex(1683.0, 1987.52784))
    task_.Task()


def test_179():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    task_.Task(projects="S<1}bEYj")
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(projects=1749)
    task_.Task(team_members=[])


def test_180():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_0.detect_overdue_tasks()


def test_181():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_12 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_12)
    task_.Task()


def test_182():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = task_.Task(projects=1444.02)
    var_8 = var_7.detect_overdue_tasks()
    var_9 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=[])
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = task_.Task()
    var_28 = var_27.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_28)
    task_.Task()
    var_35 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_35)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_39 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_39, team_members=var_35)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_46 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_46.detect_overdue_tasks()
    task_.Task(projects=var_46)
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    task_.Task(tasks=var_0, team_members=var_8)


def test_183():
    var_0 = task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    assert var_0.tasks == []
    assert var_0.team_members == [169, True, 1387.04]
    assert var_0.projects == -1241


def test_184():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_21)
    var_27 = list
    task_.Task(tasks=var_27)
    var_29 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_29.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_29.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))


def test_185():
    var_0 = abs
    var_1 = task_.Task(team_members=var_0)
    assert var_1.tasks == []
    assert var_1.projects == []


def test_186():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_2.detect_overdue_tasks()
    task_.Task()


def test_187():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12.detect_overdue_tasks()
    var_12.detect_overdue_tasks()
    task_.Task(tasks=var_12)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_24 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_24)
    task_.Task()


def test_188():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_12)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_18 = abs
    task_.Task(team_members=var_18)
    task_.Task(team_members=complex(1683.0, 1987.52784))
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    task_.Task()
    task_.Task(projects=False)
    var_26 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_26)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()


def test_189():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task(projects=1444.02)
    var_3 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_3.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task()


def test_190():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    task_.Task()


def test_191():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_11 = task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_18 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_18)
    task_.Task(tasks=None, team_members=None)
    var_23 = task_.Task()
    var_24 = var_23.detect_overdue_tasks()
    task_.Task(team_members=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_24)
    var_30 = list
    task_.Task(tasks=var_30)
    task_.Task()
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_39)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_45 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_45)
    var_11.search_tasks()


def test_192():
    var_0 = abs
    var_1 = task_.Task(team_members=var_0)
    assert var_1.tasks == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.team_members == []
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task(projects=1444.02)
    task_.Task()
    var_2.detect_overdue_tasks()


def test_193():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=False)
    var_5 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_14)
    var_16 = abs
    task_.Task(team_members=var_16)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task(projects=1749)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task(projects=1444.02)
    task_.Task()
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_40 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_40)


def test_194():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=1749)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    task_.Task()
    task_.Task(projects=787.78)


def test_195():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    var_3 = task_.Task()
    var_4 = var_3.detect_overdue_tasks()
    task_.Task(team_members=var_4)
    task_.Task()
    task_.Task()
    task_.Task()


def test_196():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_197():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_11 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_11, team_members=var_7)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_25)
    task_.Task()
    var_1.detect_overdue_tasks()


def test_198():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task(team_members=complex(1683.0, 1987.52784))
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task()
    var_20 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_20)
    task_.Task(projects="S<1}bEYj")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=True, projects=None)


def test_199():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(projects=var_11)
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_15)
    var_21 = list
    task_.Task(tasks=var_21)
    task_.Task()
    var_24 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_24)
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    task_.Task(projects=var_11)


def test_200():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    var_15 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_20.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task()
    var_33 = lambda *args, **kwargs: -1
    task_.Task(tasks=var_33, projects=var_15)


def test_201():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2.detect_overdue_tasks()
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    task_.Task()
    var_9 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_9)


def test_202():
    var_0 = task_.Task(team_members=False)
    assert var_0.tasks == []
    assert var_0.team_members is False
    assert var_0.projects == []


def test_203():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    var_5 = task_.Task()
    task_.Task(tasks=None, team_members=None)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=var_5)


def test_204():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_11)
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    var_21 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21.detect_overdue_tasks()
    var_21.detect_overdue_tasks()
    task_.Task(tasks=var_21)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task(projects="S<1}bEYj")


def test_205():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2.detect_overdue_tasks()
    task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = lambda *args, **kwargs: "deadline-priority"
    task_.Task(team_members=var_15)


def test_206():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = abs
    task_.Task(team_members=var_6)
    task_.Task()
    var_9 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task(tasks=[-651], team_members={-2438.27})


def test_207():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=None)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_12 = abs
    task_.Task(team_members=var_12)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()


def test_208():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    var_6 = task_.Task()
    var_7 = var_6.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    var_9 = abs
    task_.Task(team_members=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task(projects=1444.02)
    task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    task_.Task()
    var_22 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_22)
    task_.Task(tasks=None, team_members=None)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_33 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_37 = task_.Task()
    var_38 = var_37.detect_overdue_tasks()
    task_.Task(team_members=var_38)
    var_40 = bool
    task_.Task(tasks=var_33, projects=var_40)
    task_.Task()
    task_.Task(team_members=False)
    var_33.detect_overdue_tasks()


def test_209():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_18)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_210():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_11 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_11, team_members=var_7)
    task_.Task(team_members=[])


def test_211():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(team_members=complex(1683.0, 1987.52784))
    var_2.detect_overdue_tasks()


def test_212():
    var_0 = task_.Task(tasks=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()


def test_213():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_14, team_members=var_10)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_21)
    task_.Task(team_members=complex(1683.0, 1987.52784))
    task_.Task(projects=1444.02)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()


def test_214():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task()
    var_11 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_11)
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_15)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_22)
    task_.Task()
    task_.Task(projects=False)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    var_30 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_30.detect_overdue_tasks()
    var_30.detect_overdue_tasks()
    task_.Task(tasks=var_30)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_38 = lambda *args, **kwargs: []
    task_.Task(tasks=var_38)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(tasks=complex(-51.0, -742.30731))


def test_215():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    var_3 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    var_10 = bool
    task_.Task(tasks=var_3, projects=var_10)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_17)
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_20.detect_overdue_tasks()
    var_29 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_29.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()
    task_.Task(projects=False)
    var_34 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_34)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)


def test_216():
    var_0 = lambda *args, **kwargs: -14
    var_1 = task_.Task(tasks=var_0, team_members=var_0, projects=var_0)
    with pytest.raises(ValueError):
        var_1.update_subtask(
            parent_task_id=var_0,
            subtask_id=4492,
            name=var_0,
            description=var_1,
            status=var_1,
        )


def test_217():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.assign_task(
            task_id=complex(2402.502529, -3659.4533), member_id=(True, True)
        )


def test_218():
    var_0 = lambda *args, **kwargs: 3
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.update_task_status(task_id=complex(-3273.0, 429.0), new_status=None)


def test_219():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.update_task_status(
            task_id=complex(-1839.6062, -3992.4381), new_status="G "
        )


def test_220():
    var_0 = object
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.search_tasks(keyword=3624.13, priority=True, sort_by=())


@pytest.mark.xfail(strict=True)
def test_221():
    var_0 = lambda *args, **kwargs: True
    var_1 = task_.Task(tasks=var_0, projects=var_0)
    assert var_1.team_members == []
    var_1.detect_overdue_tasks()


def test_222():
    var_0 = lambda *args, **kwargs: 1174
    var_1 = task_.Task(
        tasks="the project doesnt exist.Task doesn't exist.this is an invalid format",
        projects=var_0,
    )
    assert (
        var_1.tasks
        == "the project doesnt exist.Task doesn't exist.this is an invalid format"
    )
    assert var_1.team_members == []
    with pytest.raises(ValueError):
        var_1.search_tasks(priority=var_1)


def test_223():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()


def test_224():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = float
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=set(),
            name=var_1,
            description=var_1,
            priority=var_1,
            deadline=var_1,
            estimated_hours="milestone_id,Budget has to be finite",
            required_skills=[0],
            dependencies=var_1,
        )


def test_225():
    var_0 = task_.Task(projects=False)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects is False
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=[1334, 3316.92, "55"], new_status=(-1685,))


def test_226():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_0, member_id=1000000)


def test_227():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_3.create_subtask(parent_task_id=var_6, name=None, description=set())


def test_228():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_4 = task_.Task()
    var_6 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_8 = task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    var_12 = list
    with pytest.raises(ValueError):
        var_6.create_task(
            project_id=b'H\x85"\x92\x85\xa05\x88\x1ai',
            name=var_8,
            description=var_4,
            priority=b"f\x97w#\x8f\xabLZ\xa1y\xbej7",
            deadline=True,
            estimated_hours=var_12,
            required_skills=var_0,
            dependencies=b"\x01\\\n\x1d\x9e\x00\xffE\xdf\xa3\xb3J\xba",
        )


def test_229():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_10 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14 = var_13.detect_overdue_tasks()
    var_15 = task_.Task(projects=var_13)
    with pytest.raises(ValueError):
        var_15.create_subtask(
            parent_task_id=var_10,
            name=var_14,
            description={
                "Budget has to be finite": -1,
                "Project name has to be between 3 to 100 characters": True,
            },
        )


def test_230():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    with pytest.raises(ValueError):
        var_1.create_subtask(
            parent_task_id=set(), name=var_0, description=[243.15, 1, False]
        )


def test_231():
    var_0 = str
    var_1 = task_.Task(tasks=[], projects=var_0)
    assert var_1.team_members == []
    var_1.detect_overdue_tasks()


def test_232():
    var_0 = task_.Task(team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_0, member_id="yt2f;|cm")


def test_233():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = tuple
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_1,
            name=1318,
            description=var_1,
            priority=var_1,
            deadline=var_1,
            estimated_hours=var_0,
            required_skills=var_1,
            dependencies=b"\x86",
        )


def test_234():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task()
    var_2.detect_overdue_tasks()
    var_4 = list
    with pytest.raises(ValueError):
        var_2.update_task_status(task_id=None, new_status=var_4)


def test_235():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    var_3 = var_2.detect_overdue_tasks()
    var_4 = hash
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=var_4,
            name=var_3,
            description=var_2,
            priority=var_3,
            deadline={
                1117,
                "Only active projects can be updated there can only be milestones made for active projects",
                'd<=W{j;:5wH ~M3=4"b',
            },
            estimated_hours=var_2,
            required_skills=var_4,
            dependencies=var_4,
        )


def test_236():
    var_0 = task_.Task(projects=True)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects is True
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id=var_0,
            subtask_id={
                "Task doesn't have an assigned member": "\t1-6+jIKB=",
                "Team member isn't available": True,
                "Task name must contain 3 to 100 characters.": 21.83,
            },
        )


def test_237():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14 = lambda *args, **kwargs: [True, 705.11]
    with pytest.raises(ValueError):
        var_5.update_task_status(
            task_id=var_14,
            new_status={"the end date can't be before the start date": 3, "": True},
        )


def test_238():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2.detect_overdue_tasks()
    var_4 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_2,
            name=var_4,
            description=(),
            priority=var_4,
            deadline="dependencies the date is before the start of the project",
            estimated_hours=var_4,
            required_skills=var_0,
            dependencies=var_2,
        )


def test_239():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    var_3 = dict
    with pytest.raises(ValueError):
        var_0.create_subtask(
            parent_task_id={"the date is after the end of the project"},
            name=var_3,
            description=complex(-2460.0, -3655.82937),
        )


def test_240():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_3.detect_overdue_tasks()
    var_5 = int
    with pytest.raises(ValueError):
        var_2.assign_task(task_id=var_5, member_id=var_5)


def test_241():
    var_0 = lambda *args, **kwargs: False
    var_1 = task_.Task(team_members=var_0)
    assert var_1.tasks == []
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=var_1,
            name=-1023.44,
            description=var_0,
            priority="0",
            deadline=var_1,
            estimated_hours=var_0,
            required_skills=(),
            dependencies=var_0,
        )


def test_242():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_2.create_subtask(
            parent_task_id=var_0,
            name=var_0,
            description=complex(-345.365273, 324.83316),
        )


def test_243():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task()
    var_2.detect_overdue_tasks()
    var_4 = repr
    with pytest.raises(ValueError):
        var_2.create_subtask(parent_task_id=var_4, name=var_4, description=var_4)


def test_244():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_2 = task_.Task()
    var_3 = tuple
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=var_3,
            name=29,
            description=[-1351.29, -261.93],
            priority=var_3,
            deadline=var_3,
            estimated_hours="the project dates have to have a deadline:Budget must be finite.",
            required_skills=b"\xc5\xdcC\xe6(W\xa0\x80\xf7T\x88\xb1%\xe9",
            dependencies=var_2,
        )


def test_245():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_6 = task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    var_10 = list
    with pytest.raises(ValueError):
        var_6.update_subtask(parent_task_id=var_10, subtask_id=())


def test_246():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2 = var_1.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_1.update_task_status(task_id="priority", new_status=var_2)


def test_247():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_8.update_task_status(task_id="task_id", new_status=[])


def test_248():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = bool
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_2, member_id=var_3)


def test_249():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(projects=var_8)
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_0, member_id=None)


def test_250():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=var_5)
    with pytest.raises(ValueError):
        var_3.update_subtask(parent_task_id=var_1, subtask_id=var_7, name=var_5)


def test_251():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=set(), name=var_0, description=False)


def test_252():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)


def test_253():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = lambda *args, **kwargs: []
    var_4 = task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_13 = task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    with pytest.raises(ValueError):
        var_13.update_subtask(parent_task_id=var_3, subtask_id=var_4)


def test_254():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_4 = task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    with pytest.raises(ValueError):
        var_4.assign_task(task_id=var_5, member_id={})


def test_255():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = object
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id=var_1,
            subtask_id={},
            status="the deadline is after the end date-subtask_id-the dates have to be in a dd/mm/yyyy format",
        )


def test_256():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17 = var_16.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=complex(362.8, 52.43646),
            name=var_17,
            description=None,
            priority=var_3,
            deadline=complex(-5079.2277843, -924.2),
            estimated_hours=var_3,
            required_skills=var_3,
            dependencies=(True, True, 2394.08),
        )


def test_257():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    var_4 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_12 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=var_7,
            name=var_12,
            description=True,
            priority=-3724.85,
            deadline=5552.48,
            estimated_hours=var_4,
            required_skills=var_7,
            dependencies={},
        )


def test_258():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    var_10 = task_.Task(projects=var_8)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    with pytest.raises(ValueError):
        var_10.update_task_status(task_id=1, new_status="R#")


def test_259():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=-1028.32, subtask_id=var_0)


def test_260():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_4 = list
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_1, subtask_id=var_4)


def test_261():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_16 = task_.Task()
    with pytest.raises(ValueError):
        var_5.create_task(
            project_id=-3850,
            name=var_16,
            description=var_8,
            priority=var_11,
            deadline=complex(2515.7821, -1659.0),
            estimated_hours=var_0,
            required_skills={},
            dependencies=None,
        )


def test_262():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_0, member_id=complex(-1607.584, 893.0))


def test_263():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2.detect_overdue_tasks()
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_2.create_subtask(
            parent_task_id=var_7, name=var_4, description=complex(-3099.8, 346.613648)
        )


def test_264():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = lambda *args, **kwargs: []
    var_4 = task_.Task(tasks=var_3)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    with pytest.raises(ValueError):
        var_4.assign_task(task_id=var_3, member_id={})


def test_265():
    var_0 = task_.Task(team_members=b"@sT\xae|x\x89")
    assert var_0.tasks == []
    assert var_0.team_members == b"@sT\xae|x\x89"
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: "CJ\\~ZP.E\t\\<X$It\x0c#4"
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=complex(1164.19, -2157.2), member_id=var_1)


def test_266():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_9.search_tasks(deadline=complex(164.82, -2337.133197))


def test_267():
    var_0 = task_.Task(tasks=complex(-1524.6367, 1238.204), projects=-1519)
    assert var_0.tasks == (-1524.6367 + 1238.204j)
    assert var_0.team_members == []
    assert var_0.projects == -1519
    var_1 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_0,
            name=var_0,
            description=2470.75,
            priority=var_0,
            deadline=var_0,
            estimated_hours=var_0,
            required_skills=var_1,
            dependencies=var_1,
        )


def test_268():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=False, member_id=var_1)


def test_269():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_2.update_subtask(parent_task_id=var_0, subtask_id=var_1)


def test_270():
    var_0 = task_.Task(team_members=set())
    assert var_0.tasks == []
    assert var_0.team_members == set()
    assert var_0.projects == []
    var_1 = bytes
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_0,
            name=b"`\x83\rX\xd5\xdcc\xbc\xb8b\x8c",
            description=var_1,
            priority=(926.11,),
            deadline={},
            estimated_hours=var_1,
            required_skills=b"\x83!\x9a1",
            dependencies=-59.38,
        )


def test_271():
    var_0 = task_.Task(
        projects={
            "Invalid deadline format.": 512.06,
            "High": "-j,S",
            "Invalid member ID": "Invalid deadline format.,the description has to be between 1 to 500 characters",
        }
    )
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == {
        "Invalid deadline format.": 512.06,
        "High": "-j,S",
        "Invalid member ID": "Invalid deadline format.,the description has to be between 1 to 500 characters",
    }
    var_1 = lambda *args, **kwargs: 641
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_1,
            name=var_0,
            description=(-3492,),
            priority=set(),
            deadline=var_1,
            estimated_hours={
                "the end date can't be before the start date": "1\rwR-%)g{G",
                "Invalid project ID.": "u?x\x0cDaLi",
                "Required skills must be a list.": 715,
            },
            required_skills=var_1,
            dependencies=":Budget has to be in a numeric format",
        )


def test_272():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_10 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_10.detect_overdue_tasks()
    task_.Task(projects=var_10)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    var_27 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_27.assign_task(
            task_id=[], member_id=b"\xdb\xb3b\xa7z<d\xa3\xb8\x18k\x0e\xac\xd7K\x99+"
        )


def test_273():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(projects=var_11)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    var_20 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_20.assign_task(
            task_id=b"\xb95O\x8b\x1d\x80\xc7M\xe3\x17\x1a",
            member_id=b"**wB\xe7\xd4\xb1*p\xb4\xd4\x92\x06\x8f`",
        )


def test_274():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_6.assign_task(task_id=var_2, member_id=var_3)


def test_275():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    var_21 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_30 = task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_30.update_task_status(
            task_id=var_21, new_status=complex(-2431.76446, 2046.11)
        )


def test_276():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_11 = task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    var_21 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_11.create_task(
            project_id=var_13,
            name={-549, -1049.72, 6206.74},
            description="?\x0blI4SUUD8^tGtM3<H",
            priority=var_18,
            deadline=None,
            estimated_hours=var_5,
            required_skills=var_21,
            dependencies=var_9,
        )


def test_277():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.update_subtask(parent_task_id=None, subtask_id=None, description=var_0)


def test_278():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_1.assign_task(
            task_id=None, member_id=b"\xe5_\x87\xeaR\x8f\xb2\x92\x8bd\xe8N="
        )


def test_279():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    with pytest.raises(ValueError):
        var_3.assign_task(task_id=var_5, member_id={"5m[I", True, -1023})


def test_280():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task()
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    var_10 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_10.search_tasks(
            status=False, sort_by="the date is after the end of the project"
        )


def test_281():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task()
    with pytest.raises(ValueError):
        var_3.assign_task(task_id=var_0, member_id=var_5)


def test_282():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_9 = task_.Task()
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(projects=var_11)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = (
        lambda *args, **kwargs: "Task dependencies aren't finished-Estimated hours must be greater than 0 and no more than 1000.-subtasks-the name has to be in a text format"
    )
    with pytest.raises(ValueError):
        var_11.update_subtask(parent_task_id=var_21, subtask_id=var_9)


def test_283():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_4 = task_.Task(projects=False)
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_4)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_8 = task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_5.update_task_status(task_id=var_8, new_status=None)


def test_284():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    with pytest.raises(ValueError):
        var_2.create_subtask(parent_task_id=None, name=0, description=-2328.63)


def test_285():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    assert var_4.tasks == []
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    var_13 = task_.Task(projects=False)
    var_14 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_8.update_task_status(task_id={}, new_status=var_14)


def test_286():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    var_18 = task_.Task(projects=var_16)
    with pytest.raises(ValueError):
        var_18.update_task_status(
            task_id=var_5, new_status=b"\xc2SOU\xdb\xc3\xdd\x000\xa8\xa6"
        )


def test_287():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_2 = repr
    with pytest.raises(ValueError):
        var_1.create_subtask(parent_task_id=var_1, name=var_0, description=var_2)


def test_288():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_14 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_14)
    with pytest.raises(ValueError):
        var_5.assign_task(task_id=var_7, member_id=complex(2631.6, 595.69034))


def test_289():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    var_19 = task_.Task(projects=False)
    var_20 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_20.update_task_status(
            task_id=complex(2409.20102, -2170.6688156), new_status=-3435.6
        )


def test_290():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    with pytest.raises(ValueError):
        var_2.update_task_status(task_id=var_1, new_status=complex(-36.379513, -469.16))


def test_291():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    var_4 = hash
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id=169,
            subtask_id=var_4,
            name={"Project name already exists": -4703},
            description=var_4,
        )


def test_292():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = bytes
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_0, subtask_id=(), status=var_3)


def test_293():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_3)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_4.search_tasks(keyword=524, status=var_0, deadline=var_3, sort_by=var_4)


def test_294():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_11.create_subtask(parent_task_id=(), name=var_4, description={})


def test_295():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = var_11.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_11.search_tasks(priority=var_5, status=var_8, descending=var_12)


def test_296():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = task_.Task(projects=var_3)
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_5, member_id=complex(-559.0, 1544.9498))


def test_297():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_0, new_status=-1563.85)


def test_298():
    var_0 = task_.Task(
        team_members=complex(-2723.9, -1921.0), projects=complex(1770.254405, 295.228)
    )
    assert var_0.tasks == []
    assert var_0.team_members == (-2723.9 - 1921j)
    assert var_0.projects == (1770.254405 + 295.228j)
    var_1 = lambda *args, **kwargs: "G~Din,}Rz7"
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_1, subtask_id=set(), status=var_1)


def test_299():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = list
    with pytest.raises(ValueError):
        var_0.search_tasks(keyword={}, status=var_0, descending=var_1)


def test_300():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_3 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_3)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_19 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_19.detect_overdue_tasks()
    task_.Task(projects=var_19)
    with pytest.raises(ValueError):
        var_3.search_tasks(priority=var_6, status=b"v\xd1\xa0Y\x81", deadline=var_15)


def test_301():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_0, subtask_id=var_1, name=b"K[|\x82?")


def test_302():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    var_2 = task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    var_15 = task_.Task(projects=var_13)
    task_.Task()
    var_17 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_17)
    with pytest.raises(ValueError):
        var_2.create_subtask(parent_task_id=var_1, name=var_15, description=var_2)


def test_303():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_5 = task_.Task()
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6.detect_overdue_tasks()
    task_.Task(projects=var_6)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_5.update_subtask(parent_task_id=var_14, subtask_id=617)


def test_304():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_9, member_id=var_6)


def test_305():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()


def test_306():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_5 = task_.Task()
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6.detect_overdue_tasks()
    task_.Task(projects=var_6)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_12 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_12)
    task_.Task()
    task_.Task()
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.search_tasks()


def test_307():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task()
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    var_15 = lambda *args, **kwargs: []
    var_16 = task_.Task(tasks=var_15)
    task_.Task()
    var_18 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = var_18.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_10.update_subtask(parent_task_id=var_16, subtask_id=var_8, name=var_19)


def test_308():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)


def test_309():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    var_3 = dict
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=None,
            name=complex(732.0014, -811.942633),
            description=var_3,
            priority=var_3,
            deadline=var_0,
            estimated_hours=complex(-2237.782695, -1484.61),
            required_skills=var_3,
            dependencies=(),
        )


def test_310():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_6 = task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    var_9 = task_.Task(projects=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_6.update_task_status(task_id=var_1, new_status=var_9)


def test_311():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    var_11 = task_.Task(projects=var_9)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_19 = task_.Task()
    task_.Task(projects=False)
    var_21 = task_.Task()
    var_22 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_22)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    with pytest.raises(ValueError):
        var_19.create_subtask(parent_task_id=var_25, name=var_11, description=var_21)


def test_312():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    with pytest.raises(ValueError):
        var_5.create_subtask(parent_task_id=var_5, name=var_3, description=var_0)


def test_313():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = var_2.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_20 = task_.Task(projects=False)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_20.update_subtask(parent_task_id=var_3, subtask_id=var_0)


def test_314():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_0.detect_overdue_tasks()


def test_315():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_12 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(projects=var_15)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_25 = task_.Task(projects=False)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_15.update_subtask(parent_task_id=var_12, subtask_id=var_25, name=var_2)


def test_316():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task()
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_5.assign_task(
            task_id=None,
            member_id="deadline-this is an invalid status-deadline-priority",
        )


def test_317():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    assert var_4.tasks == []
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_2, member_id=var_2)


def test_318():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_2,
            name=var_1,
            description=b"\xae\xdb\x90F\x01Nr\xde\xf8\xfa\xe36",
            priority=None,
            deadline=(3, True, -609),
            estimated_hours=var_2,
            required_skills=var_0,
            dependencies=var_2,
        )


def test_319():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    var_5 = task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_5.assign_task(task_id=200.39, member_id=var_6)


def test_320():
    var_0 = lambda *args, **kwargs: 525
    var_1 = task_.Task(tasks=var_0, team_members=var_0, projects=b"\x1a>h\xf1\x88)P")
    assert var_1.projects == b"\x1a>h\xf1\x88)P"
    with pytest.raises(ValueError):
        var_1.create_subtask(parent_task_id=var_1, name=var_0, description=var_1)


def test_321():
    var_0 = task_.Task(tasks=False, projects=4238)
    assert var_0.tasks is False
    assert var_0.team_members == []
    assert var_0.projects == 4238
    var_1 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_0,
            name=var_0,
            description=[],
            priority={
                "To Do": "PFzt /7E]zb{/-ndW",
                "the project doesnt exist": -1875.38,
                "the deadline is after the end date": "priority-deadline-Budget has to be in a numeric format-deadline",
            },
            deadline=var_1,
            estimated_hours=var_1,
            required_skills=None,
            dependencies=None,
        )


def test_322():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_20 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_31 = lambda *args, **kwargs: []
    var_32 = task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    with pytest.raises(ValueError):
        var_20.search_tasks(keyword=False, status=var_32)


def test_323():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    var_3 = task_.Task()
    var_4 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5 = var_4.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_3.search_tasks(keyword=var_5, status=(335.72,))


def test_324():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_7 = task_.Task(team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_16 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_16)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_26 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_26.detect_overdue_tasks()
    task_.Task(projects=var_26)
    task_.Task()
    var_30 = task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_7.create_task(
            project_id=[1165, -2547.28, 537.58],
            name=set(),
            description=None,
            priority="Invalid required skill.",
            deadline=var_30,
            estimated_hours=var_19,
            required_skills=var_19,
            dependencies=var_2,
        )


def test_325():
    var_0 = task_.Task(team_members=complex(602.0, 2868.0), projects=b"\xe5\x0e")
    assert var_0.tasks == []
    assert var_0.team_members == (602 + 2868j)
    assert var_0.projects == b"\xe5\x0e"
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_0, member_id=var_0)


def test_326():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = var_3.detect_overdue_tasks()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=[])
    var_20 = lambda *args, **kwargs: []
    var_21 = task_.Task(tasks=var_20)
    task_.Task()
    var_23 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23.detect_overdue_tasks()
    var_25 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_25)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_32 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_32)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_25.create_task(
            project_id={"there can only be milestones made for active projects": 2544},
            name=var_5,
            description=var_6,
            priority=2161,
            deadline=var_3,
            estimated_hours=var_23,
            required_skills=var_0,
            dependencies=var_21,
        )


def test_327():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task()
    task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    var_22 = tuple
    with pytest.raises(ValueError):
        var_17.create_task(
            project_id=[],
            name=var_22,
            description=b".1\x0cV\xce\xda\xf4",
            priority=(True,),
            deadline=var_13,
            estimated_hours=complex(-1326.85, -2713.49914),
            required_skills=var_20,
            dependencies=var_3,
        )


def test_328():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_19 = task_.Task()
    with pytest.raises(ValueError):
        var_7.create_subtask(parent_task_id=var_8, name=var_8, description=var_19)


def test_329():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(projects=var_1)
    var_4 = lambda *args, **kwargs: "QgZ"
    var_5 = hash
    with pytest.raises(ValueError):
        var_3.update_subtask(
            parent_task_id=var_4, subtask_id=[], name=var_5, description=None
        )


def test_330():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(projects=[])
    var_23 = task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_15.update_subtask(parent_task_id=var_0, subtask_id=var_23)


def test_331():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    var_5 = task_.Task(tasks=var_4)
    task_.Task()
    var_8 = task_.Task(projects=[])
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_20 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_20)
    var_23 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_38 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_38.detect_overdue_tasks()
    task_.Task(projects=var_38)
    task_.Task()
    with pytest.raises(ValueError):
        var_8.create_task(
            project_id=None,
            name=var_23,
            description=(),
            priority=var_27,
            deadline=var_27,
            estimated_hours=var_5,
            required_skills=var_27,
            dependencies=var_10,
        )


def test_332():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_16)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))


def test_333():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11.detect_overdue_tasks()
    var_11.detect_overdue_tasks()
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21.detect_overdue_tasks()
    task_.Task(projects=var_21)
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    var_36 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_38 = task_.Task(projects=var_36)
    with pytest.raises(ValueError):
        var_38.search_tasks(deadline={"This task is already assigned": "#Pf"})


def test_334():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    var_11 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_14)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_24 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_24)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(projects=False)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    var_34 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34.detect_overdue_tasks()
    var_34.detect_overdue_tasks()
    task_.Task(tasks=var_34)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_40 = dict
    with pytest.raises(ValueError):
        var_11.update_task_status(task_id=var_40, new_status=(0,))


def test_335():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_4 = task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task(projects=False)
    var_10 = task_.Task()
    var_11 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_16 = lambda *args, **kwargs: []
    var_17 = task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_4.create_task(
            project_id=(False, "jb", True),
            name=[-894, -3175, -1388.69],
            description=var_17,
            priority=var_10,
            deadline=var_6,
            estimated_hours=var_16,
            required_skills=var_11,
            dependencies=var_0,
        )


def test_336():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    var_23 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23.detect_overdue_tasks()
    var_23.detect_overdue_tasks()
    task_.Task(tasks=var_23)
    with pytest.raises(ValueError):
        var_5.create_subtask(
            parent_task_id=-2352, name=var_20, description=(2500.89, 482, False)
        )


def test_337():
    var_0 = task_.Task(projects=-2137)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == -2137
    var_1 = complex
    with pytest.raises(ValueError):
        var_0.search_tasks(keyword=var_1, assigned_member=None)


def test_338():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    var_7.detect_overdue_tasks()
    task_.Task(tasks=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_12 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_28 = task_.Task(team_members=var_26)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_31 = task_.Task()
    task_.Task(projects=False)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_28.assign_task(task_id=var_31, member_id=var_12)


def test_339():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    var_13 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    var_19 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20 = var_19.detect_overdue_tasks()
    var_21 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_21)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_29 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_29.detect_overdue_tasks()
    task_.Task(projects=var_29)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_3.update_subtask(
            parent_task_id=-1,
            subtask_id={"the subtask ID is invalid": 0, "skills": False},
            name=var_13,
            description=var_20,
            status=var_4,
        )


def test_340():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task(projects=[])
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_27)
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_9.assign_task(task_id=748.9, member_id=b"O@\xc8\x0c\xdd\x1b\xd0")


def test_341():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    var_9 = task_.Task()
    var_10 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10.detect_overdue_tasks()
    var_10.detect_overdue_tasks()
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_19 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20 = var_19.detect_overdue_tasks()
    task_.Task(projects=var_19)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_25 = task_.Task()
    task_.Task(projects=False)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(projects=[])
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_37 = lambda *args, **kwargs: []
    var_38 = task_.Task(tasks=var_37)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_38.create_task(
            project_id=set(),
            name=var_20,
            description=var_1,
            priority=("deadline", "0{;Iy\\b1/"),
            deadline=var_37,
            estimated_hours=var_9,
            required_skills=b"\x9c\x08\xc9\xd7\xa0\xf1PU\x9a\xd4\xca\x9bv\x06\x88\xd4\xac\xf9\x9b",
            dependencies=var_25,
        )


def test_342():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = task_.Task()
    task_.Task(team_members=var_9)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_16 = task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_21 = lambda *args, **kwargs: []
    var_22 = task_.Task(tasks=var_21)
    with pytest.raises(ValueError):
        var_7.create_task(
            project_id=[-342.71],
            name=var_18,
            description=3938.9,
            priority=var_22,
            deadline={},
            estimated_hours=var_16,
            required_skills=[],
            dependencies=var_10,
        )


def test_343():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task()
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(projects=var_25)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    var_30 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_33 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_33)
    task_.Task()
    var_38 = lambda *args, **kwargs: []
    task_.Task(tasks=var_38)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_11.assign_task(task_id=var_30, member_id=True)


def test_344():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    var_9 = task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_9.update_subtask(
            parent_task_id=b"|\xbfR\xde.N\x80\x1a\x0048\\\x89\xe1\xdd-_\xce",
            subtask_id=var_4,
            description=var_7,
        )


def test_345():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = var_8.detect_overdue_tasks()
    var_8.detect_overdue_tasks()
    var_11 = task_.Task(tasks=var_8)
    var_12 = repr
    with pytest.raises(ValueError):
        var_11.create_task(
            project_id=var_9,
            name=var_11,
            description=var_0,
            priority=None,
            deadline=var_2,
            estimated_hours=var_12,
            required_skills=var_12,
            dependencies=complex(-3961.32787, 1470.9279991),
        )


def test_346():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_3)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(projects=[])
    var_15 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    var_21 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    var_30 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_31 = var_30.detect_overdue_tasks()
    var_32 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_32)
    with pytest.raises(ValueError):
        var_21.create_subtask(parent_task_id=var_31, name=var_27, description=var_15)


def test_347():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_7)
    var_10 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_5.create_task(
            project_id=var_3,
            name=var_2,
            description=var_2,
            priority=var_2,
            deadline=-664,
            estimated_hours=[],
            required_skills=var_10,
            dependencies={},
        )


def test_348():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_14)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(projects=var_22)
    task_.Task()
    var_26 = task_.Task()
    var_27 = var_26.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_31 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_31.detect_overdue_tasks()
    task_.Task(projects=var_31)
    with pytest.raises(ValueError):
        var_26.search_tasks(
            priority=var_9, status=451.07, deadline=None, sort_by=var_27
        )


def test_349():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_11 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(projects=var_22)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_29 = lambda *args, **kwargs: []
    var_30 = task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_35 = lambda *args, **kwargs: [
        "deadlineOnly active projects can be updatedIn Progress"
    ]
    with pytest.raises(ValueError):
        var_11.create_task(
            project_id=True,
            name=var_29,
            description=var_5,
            priority=var_29,
            deadline=False,
            estimated_hours=var_35,
            required_skills=var_30,
            dependencies=var_3,
        )


def test_350():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    var_8 = task_.Task()
    var_8.detect_overdue_tasks()
    task_.Task()
    var_11 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_13 = task_.Task(projects=var_11)
    with pytest.raises(ValueError):
        var_11.create_subtask(parent_task_id={-1010}, name=var_8, description=var_13)


def test_351():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    assert var_4.tasks == []
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_13)
    with pytest.raises(ValueError):
        var_1.update_subtask(parent_task_id=var_0, subtask_id=True, description=var_0)


def test_352():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    with pytest.raises(ValueError):
        var_1.create_subtask(parent_task_id=var_0, name=set(), description=var_0)


def test_353():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_1, member_id={})


def test_354():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task()
    task_.Task(projects=False)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    var_19 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19.detect_overdue_tasks()
    var_19.detect_overdue_tasks()
    task_.Task(tasks=var_19)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_30 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_30)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_36 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_36)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_14.update_subtask(parent_task_id=var_16, subtask_id=var_12)


def test_355():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9.detect_overdue_tasks()
    var_9.detect_overdue_tasks()
    task_.Task(tasks=var_9)
    var_13 = lambda *args, **kwargs: []
    var_14 = task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_23 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_23.detect_overdue_tasks()
    task_.Task(projects=var_23)
    task_.Task()
    var_27 = lambda *args, **kwargs: []
    var_28 = task_.Task(tasks=var_27)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_14.search_tasks(priority=-1048.57, descending=var_28)


def test_356():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_8 = task_.Task()
    task_.Task()
    var_10 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_10.detect_overdue_tasks()
    task_.Task(projects=var_10)
    var_13 = tuple
    with pytest.raises(ValueError):
        var_8.create_subtask(parent_task_id=var_3, name=var_13, description=(-2352,))


def test_357():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=-2919, new_status=var_0)


def test_358():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = task_.Task()
    var_20 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_20)
    with pytest.raises(ValueError):
        var_19.assign_task(task_id="+Daed9v_SU", member_id=var_13)


def test_359():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    with pytest.raises(ValueError):
        var_1.create_subtask(parent_task_id={}, name=var_0, description="V`")


def test_360():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_32 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_32)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    var_39 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39.detect_overdue_tasks()
    var_39.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_32.search_tasks(keyword=var_39, status=var_39)


def test_361():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    var_16 = task_.Task()
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=2418.23,
            name=var_2,
            description=var_2,
            priority={"subtasks": 1419},
            deadline=var_16,
            estimated_hours=var_5,
            required_skills=var_4,
            dependencies=None,
        )


def test_362():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    var_8 = task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    var_17 = task_.Task()
    var_18 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18.detect_overdue_tasks()
    var_18.detect_overdue_tasks()
    task_.Task(tasks=var_18)
    var_22 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_27 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27.detect_overdue_tasks()
    task_.Task(projects=var_27)
    task_.Task()
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_36)
    with pytest.raises(ValueError):
        var_8.update_subtask(
            parent_task_id={},
            subtask_id=var_22,
            name=var_17,
            description=complex(-897.126, 4426.59),
            status=True,
        )


def test_363():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_16)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    var_26 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26.detect_overdue_tasks()
    var_26.detect_overdue_tasks()
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(projects=False)
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_38 = lambda *args, **kwargs: []
    task_.Task(tasks=var_38)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_16.create_subtask(
            parent_task_id=(),
            name=set(),
            description=complex(4837.2402152, -1986.98697),
        )


def test_364():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_1, member_id=var_3)


def test_365():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    with pytest.raises(ValueError):
        var_5.create_subtask(parent_task_id=var_2, name=var_2, description=-1)


def test_366():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_12 = task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_25)
    with pytest.raises(ValueError):
        var_1.update_task_status(task_id=[], new_status=var_12)


def test_367():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_28 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28.detect_overdue_tasks()
    task_.Task(projects=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_43 = lambda *args, **kwargs: []
    task_.Task(tasks=var_43)
    task_.Task()
    task_.Task(projects=[])


def test_368():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6.detect_overdue_tasks()
    task_.Task(projects=var_6)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_23)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    var_32 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_36 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_38 = task_.Task(projects=var_36)
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_38, name=var_32, description=var_18)


def test_369():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_12)
    var_15 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_16 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(projects=[])
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    var_26 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_30 = task_.Task()
    var_31 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_31.detect_overdue_tasks()
    task_.Task(projects=var_31)
    task_.Task()
    var_35 = task_.Task()
    task_.Task(projects=False)
    var_38 = task_.Task()
    task_.Task(projects=False)
    var_40 = lambda *args, **kwargs: []
    task_.Task(tasks=var_40)
    task_.Task()
    var_43 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_43.detect_overdue_tasks()
    var_43.detect_overdue_tasks()
    task_.Task(tasks=var_43)
    with pytest.raises(ValueError):
        var_26.create_task(
            project_id=var_35,
            name=var_0,
            description=var_38,
            priority=var_16,
            deadline=4256.64,
            estimated_hours=var_38,
            required_skills=var_15,
            dependencies=var_30,
        )


def test_370():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=b"<\x12\x97X\xd2\xc2\x00\x96\xd8N\xa9,\xe75\x04\x88",
            name="P\th/K\r$",
            description=var_16,
            priority=var_13,
            deadline=var_13,
            estimated_hours=set(),
            required_skills=var_0,
            dependencies=(-2354, True),
        )


def test_371():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = task_.Task()
    with pytest.raises(ValueError):
        var_1.search_tasks(priority=var_7, descending=var_7)


def test_372():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(projects=var_11)
    task_.Task()
    var_15 = lambda *args, **kwargs: []
    var_16 = task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_16.update_subtask(
            parent_task_id=complex(-1359.894386, -508.2030431),
            subtask_id="",
            status={False, -2744.47, -3850},
        )


def test_373():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_24 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_24.detect_overdue_tasks()
    task_.Task(projects=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_11.search_tasks(keyword=var_36, sort_by=b"b2\x06\xf2\xb1\x85\xc4p8N")


@pytest.mark.xfail(strict=True)
def test_374():
    var_0 = task_.Task(tasks=-791)
    assert var_0.tasks == -791
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()


def test_375():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task(projects=[])
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_0.search_tasks(assigned_member=-826)


def test_376():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    var_8 = task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_1.update_subtask(
            parent_task_id=complex(956.6321, 257.0), subtask_id=var_8, description=var_4
        )


def test_377():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4.detect_overdue_tasks()
    var_6 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_6)
    task_.Task()
    task_.Task(projects=False)
    var_11 = task_.Task()
    var_12 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_12)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    var_22 = float
    with pytest.raises(ValueError):
        var_11.update_subtask(
            parent_task_id=set(), subtask_id=var_22, name={}, description=-2919
        )


def test_378():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)


def test_379():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    task_.Task()
    var_6 = lambda *args, **kwargs: []
    var_7 = task_.Task(tasks=var_6)
    with pytest.raises(ValueError):
        var_7.update_task_status(task_id=var_6, new_status=b"P\x15\xa0--\x88\xcb<")


def test_380():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_8 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_8)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    task_.Task(projects=var_16)
    var_19 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_19.assign_task(task_id=False, member_id=var_1)


def test_381():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(projects=False)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(projects=var_20)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_9.create_task(
            project_id=complex(3903.2204286, 180.0),
            name={"Project doesn't exist": 2694.98},
            description=(1186,),
            priority={},
            deadline=var_20,
            estimated_hours=var_10,
            required_skills=var_10,
            dependencies=var_10,
        )


def test_382():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6.detect_overdue_tasks()
    var_8 = task_.Task(projects=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_8.update_task_status(task_id=[], new_status=complex(117.755397, -4265.3))


def test_383():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = lambda *args, **kwargs: True
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_4, subtask_id=var_1)


def test_384():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    var_5 = task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    var_7.detect_overdue_tasks()
    task_.Task(tasks=var_7)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_16)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(projects=var_25)
    task_.Task()
    task_.Task()
    var_30 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_30)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    var_36 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_5.update_task_status(task_id={}, new_status=var_36)


@pytest.mark.xfail(strict=True)
def test_385():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_1.detect_overdue_tasks()


def test_386():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_8 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    var_14 = task_.Task()
    var_14.detect_overdue_tasks()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_3.create_subtask(parent_task_id=var_12, name=var_11, description=var_8)


def test_387():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_15 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_15)
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    var_23 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23.detect_overdue_tasks()
    var_23.detect_overdue_tasks()
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_32 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_32.detect_overdue_tasks()
    task_.Task(projects=var_32)
    task_.Task()
    var_37 = lambda *args, **kwargs: []
    task_.Task(tasks=var_37)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_43 = task_.Task()
    var_44 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_44.detect_overdue_tasks()
    task_.Task(projects=var_44)
    task_.Task()
    with pytest.raises(ValueError):
        var_43.search_tasks(sort_by=b"3\xf6dh\x0b\xf0o\x0fa")


def test_388():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_13 = task_.Task()
    task_.Task(team_members=var_12)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(projects=[])
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    var_31 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_31)
    task_.Task()
    task_.Task(projects=False)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    var_39 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39.detect_overdue_tasks()
    var_39.detect_overdue_tasks()
    task_.Task(tasks=var_39)
    with pytest.raises(ValueError):
        var_13.create_task(
            project_id=var_19,
            name=-1440,
            description=var_3,
            priority=var_28,
            deadline=var_2,
            estimated_hours="s",
            required_skills=complex(195.91016, 2309.120478),
            dependencies=b"{d\xa9.I\xf3\xb5J\xdd\xef\x9aC\x01",
        )


def test_389():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(projects=False)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6.detect_overdue_tasks()
    var_6.detect_overdue_tasks()
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task()
    var_12 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_12)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_18 = task_.Task()
    task_.Task()
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(projects=var_20)
    with pytest.raises(ValueError):
        var_18.update_subtask(
            parent_task_id=b"\xdaCmrrhh\xb4\xfb", subtask_id="R{2EnP}_&|C4`\x0cF]\t1"
        )


def test_390():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_9)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_17 = task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(projects=var_18)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = task_.Task()
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    var_36 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36.detect_overdue_tasks()
    var_36.detect_overdue_tasks()
    task_.Task(tasks=var_36)
    with pytest.raises(ValueError):
        var_23.create_task(
            project_id=-2666.44,
            name=var_33,
            description=True,
            priority={},
            deadline={},
            estimated_hours=var_17,
            required_skills=None,
            dependencies=(),
        )


def test_391():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_12 = task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    var_22 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22.detect_overdue_tasks()
    var_22.detect_overdue_tasks()
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_12.update_subtask(parent_task_id=-2036, subtask_id=var_22, status=var_4)


def test_392():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4.detect_overdue_tasks()
    var_6 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_6)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(projects=[])
    var_21 = task_.Task()
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_21.assign_task(task_id=b"\xbb\xbeP\xdc\xbc(", member_id=["m tW_}X1Oexr-No"])


def test_393():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = dict
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_2, member_id=var_0)


def test_394():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = abs
    with pytest.raises(ValueError):
        var_3.create_subtask(
            parent_task_id=var_9,
            name=("priority,priority,the deadline is after the end date",),
            description=var_0,
        )


def test_395():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    var_17 = task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(projects=var_25)
    var_28 = task_.Task()
    with pytest.raises(ValueError):
        var_17.update_task_status(task_id=True, new_status=var_28)


def test_396():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_26 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_26.detect_overdue_tasks()
    task_.Task(projects=var_26)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    var_32 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32.detect_overdue_tasks()
    var_34 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_34)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_40 = lambda *args, **kwargs: []
    task_.Task(tasks=var_40)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_50 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_50.detect_overdue_tasks()
    task_.Task(projects=var_50)
    task_.Task()
    with pytest.raises(ValueError):
        var_34.assign_task(task_id=706.71, member_id=var_32)


def test_397():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_1.update_task_status(task_id=var_0, new_status=var_0)


def test_398():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    var_21 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21.detect_overdue_tasks()
    var_21.detect_overdue_tasks()
    var_24 = task_.Task(tasks=var_21)
    with pytest.raises(ValueError):
        var_4.create_subtask(
            parent_task_id=var_1, name=var_24, description='pM"Fw1/ixtC'
        )


def test_399():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = var_12.detect_overdue_tasks()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_13, member_id=[])


def test_400():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_4 = task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=var_5)
    task_.Task()
    with pytest.raises(ValueError):
        var_7.update_task_status(task_id=var_4, new_status=complex(1582.3, 170.9024))


def test_401():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_2 = task_.Task(projects=False)
    var_1.detect_overdue_tasks()
    task_.Task()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    var_18 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_20 = task_.Task(projects=var_18)
    with pytest.raises(ValueError):
        var_13.update_task_status(task_id=var_2, new_status=var_20)


def test_402():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    task_.Task(projects=var_16)
    task_.Task()
    var_20 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    var_38 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_38.detect_overdue_tasks()
    var_38.detect_overdue_tasks()
    task_.Task(tasks=var_38)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_47 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_47.detect_overdue_tasks()
    task_.Task(projects=var_47)
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_20.update_subtask(parent_task_id={}, subtask_id=None)


def test_403():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    var_18 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18.detect_overdue_tasks()
    var_18.detect_overdue_tasks()
    task_.Task(tasks=var_18)
    var_22 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_2.update_task_status(task_id=var_2, new_status=var_22)


def test_404():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_0, new_status="\\fRWUQ\\Qb1rD")


def test_405():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_7)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=False)
    var_32 = lambda *args, **kwargs: -995
    var_33 = lambda *args, **kwargs: "VRe0$gl"
    with pytest.raises(ValueError):
        var_7.create_task(
            project_id=var_32,
            name=None,
            description=(),
            priority=b"\xb8\x9c\x94\xbc\x93\xc2\xd3\t\xe2gQ\x96\xb4c",
            deadline=False,
            estimated_hours=var_0,
            required_skills=var_33,
            dependencies=var_10,
        )


def test_406():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_26 = task_.Task(projects=False)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    var_29 = task_.Task()
    var_30 = var_29.detect_overdue_tasks()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_26.create_task(
            project_id=var_4,
            name=complex(-2709.0, -205.0505),
            description=var_30,
            priority=-129.64,
            deadline=781.25,
            estimated_hours=var_9,
            required_skills=var_0,
            dependencies=[],
        )


def test_407():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    var_33 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_33)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_40 = lambda *args, **kwargs: []
    task_.Task(tasks=var_40)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_45 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_45)
    task_.Task()
    task_.Task(projects=False)
    var_50 = lambda *args, **kwargs: []
    task_.Task(tasks=var_50)
    var_52 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_52.search_tasks(priority=var_7, status=-3508, deadline=var_17)


def test_408():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_6 = task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(projects=[])
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    var_15 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_19 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_27)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_35 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_35.detect_overdue_tasks()
    task_.Task(projects=var_35)
    var_38 = lambda *args, **kwargs: []
    task_.Task(tasks=var_38)
    with pytest.raises(ValueError):
        var_6.assign_task(task_id=-3714, member_id=var_15)


def test_409():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: True
    with pytest.raises(ValueError):
        var_0.create_subtask(
            parent_task_id=("subtask_id",), name=None, description=var_1
        )


def test_410():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=var_5)
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    task_.Task(projects=var_16)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_25 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_25)
    task_.Task()
    task_.Task(projects=False)
    var_30 = str
    with pytest.raises(ValueError):
        var_7.assign_task(task_id=None, member_id=var_30)


def test_411():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_4.detect_overdue_tasks()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_2.search_tasks(keyword=var_6, status=3368, assigned_member=var_6)


def test_412():
    var_0 = task_.Task(projects='QNRt*a~bSED"R\n')
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == 'QNRt*a~bSED"R\n'
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=set(), new_status={})


def test_413():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = bool
    with pytest.raises(ValueError):
        var_1.update_subtask(
            parent_task_id=[False, -1553.31, 4738],
            subtask_id=var_19,
            description=b"\x10\xd0",
        )


def test_414():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_2 = var_1.detect_overdue_tasks()
    task_.Task()
    var_4 = task_.Task()
    with pytest.raises(ValueError):
        var_1.create_subtask(
            parent_task_id=var_4,
            name=b"\xbd\x9a\x0c\xf2\xeb\xd7\x1b\xf7+y\xb2i\xc5\xc1C7",
            description=var_2,
        )


def test_415():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()


def test_416():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_2.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    with pytest.raises(ValueError):
        var_5.update_subtask(parent_task_id=b"\xcd?", subtask_id=b"\x82\x13\x9e")


def test_417():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_3)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(projects=False)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    var_13 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13.detect_overdue_tasks()
    var_13.detect_overdue_tasks()
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(projects=var_22)
    task_.Task()
    var_27 = lambda *args, **kwargs: -364
    with pytest.raises(ValueError):
        var_3.update_subtask(parent_task_id=var_10, subtask_id=var_27)


def test_418():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_19 = task_.Task()
    var_20 = var_19.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_27 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27.detect_overdue_tasks()
    task_.Task(projects=var_27)
    task_.Task()
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_1.create_subtask(
            parent_task_id=None,
            name='> J&!a4"vfp$',
            description="dates have to be in a dd/mm/yyyy format",
        )


def test_419():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = var_3.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    var_16 = task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_24 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_24.detect_overdue_tasks()
    task_.Task(projects=var_24)
    task_.Task()
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_16.assign_task(task_id=1400, member_id=var_5)


def test_420():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_32 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_35 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_35.detect_overdue_tasks()
    task_.Task(projects=var_35)
    task_.Task()
    var_39 = task_.Task(projects=False)
    var_40 = lambda *args, **kwargs: []
    task_.Task(tasks=var_40)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_46 = var_39.detect_overdue_tasks()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_32.update_task_status(task_id=var_46, new_status=2)


def test_421():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=var_5)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_7.update_task_status(task_id=var_2, new_status=[])


def test_422():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: "name"
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=var_3,
            name=var_4,
            description=False,
            priority=var_4,
            deadline=var_3,
            estimated_hours=-801.34,
            required_skills=var_4,
            dependencies=var_1,
        )


def test_423():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_24 = task_.Task()
    task_.Task(projects=False)
    var_26 = var_24.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    var_34 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34.detect_overdue_tasks()
    var_34.detect_overdue_tasks()
    task_.Task(tasks=var_34)
    var_38 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_38.detect_overdue_tasks()
    task_.Task(team_members=var_38)
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=var_26,
            name=None,
            description=var_34,
            priority=[],
            deadline=complex(1318.123, -1812.6080144),
            estimated_hours="1Td{@lt^2\"Y'[>L",
            required_skills={True, -1983, "name"},
            dependencies=b"Gw\x0c\xd4\x8bT\x81j\n\xfa\x82H\xc4\xb6",
        )


def test_424():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    var_3 = task_.Task()
    var_4 = var_3.detect_overdue_tasks()
    task_.Task(team_members=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    var_8 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    var_13 = task_.Task(projects=var_11)
    var_14 = set
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=[],
            name={},
            description=var_8,
            priority=var_14,
            deadline=var_13,
            estimated_hours=3527,
            required_skills=[],
            dependencies=var_6,
        )


def test_425():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    var_8 = bool
    var_9 = task_.Task(tasks=var_1, projects=var_8)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(projects=[])
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    var_21 = task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_21.update_subtask(parent_task_id=False, subtask_id=var_9)


def test_426():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = var_3.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12.detect_overdue_tasks()
    var_12.detect_overdue_tasks()
    task_.Task(tasks=var_12)
    var_16 = lambda *args, **kwargs: []
    var_17 = task_.Task(tasks=var_16)
    var_18 = task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_17.create_subtask(parent_task_id=var_5, name=None, description=var_18)


def test_427():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8.detect_overdue_tasks()
    var_8.detect_overdue_tasks()
    task_.Task(tasks=var_8)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    var_14.detect_overdue_tasks()


def test_428():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = task_.Task()
    var_12 = var_11.detect_overdue_tasks()
    task_.Task(team_members=var_12)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_17 = task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_24 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_26 = task_.Task(projects=var_24)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_17.update_task_status(task_id=var_26, new_status=var_12)


def test_429():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    var_4 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_4)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    var_17 = bytes
    with pytest.raises(ValueError):
        var_4.update_task_status(task_id=var_17, new_status=var_16)


def test_430():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(projects=var_15)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_20 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_24 = task_.Task()
    var_25 = var_24.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    var_27 = bool
    task_.Task(tasks=var_20, projects=var_27)
    task_.Task()
    task_.Task()
    task_.Task()
    var_33 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_33.detect_overdue_tasks()
    task_.Task(team_members=var_33)
    var_36 = task_.Task()
    var_37 = var_36.detect_overdue_tasks()
    task_.Task(team_members=var_37)
    task_.Task()
    var_40 = task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_10.assign_task(
            task_id="available.Invalid required skill..Only active projects can be updated.priority",
            member_id=var_40,
        )


def test_431():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = bool
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=(),
            name=True,
            description=224.25,
            priority=var_0,
            deadline=var_1,
            estimated_hours=var_0,
            required_skills=complex(-779.0, 222.2704),
            dependencies=var_1,
        )


def test_432():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = var_3.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_2.create_subtask(parent_task_id=var_5, name=var_2, description=None)


def test_433():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_23.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    var_36 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36.detect_overdue_tasks()
    var_36.detect_overdue_tasks()
    task_.Task(tasks=var_36)
    var_40 = lambda *args, **kwargs: []
    task_.Task(tasks=var_40)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_45 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_46 = task_.Task()
    task_.Task(team_members=var_45)
    task_.Task()
    var_49 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_49)
    with pytest.raises(ValueError):
        var_46.assign_task(task_id=var_4, member_id=[])


def test_434():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = task_.Task()
    var_5 = abs
    with pytest.raises(ValueError):
        var_3.update_subtask(
            parent_task_id=var_5,
            subtask_id=var_5,
            name={
                "Dependency does not exist in this project.": "=*",
                "the deadline has to be in a dd/mm/yyyy format": 2289,
            },
        )


def test_435():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    var_12 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_16 = task_.Task()
    var_17 = var_16.detect_overdue_tasks()
    task_.Task(team_members=var_17)
    var_19 = bool
    task_.Task(tasks=var_12, projects=var_19)
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_28)
    var_31 = task_.Task()
    var_32 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_32)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_46 = lambda *args, **kwargs: []
    task_.Task(tasks=var_46)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_31.update_task_status(task_id=[], new_status=var_19)


def test_436():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    var_8 = task_.Task(tasks=var_5)
    with pytest.raises(ValueError):
        var_8.create_task(
            project_id=(1, -1458.7, -193),
            name=(),
            description=False,
            priority=var_2,
            deadline=complex(-3287.3800241, -3077.8848),
            estimated_hours=var_2,
            required_skills=var_2,
            dependencies=var_2,
        )


def test_437():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_13 = lambda *args, **kwargs: []
    var_14 = task_.Task(tasks=var_13)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_14.search_tasks(priority=var_7, sort_by=var_7)


def test_438():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_33 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_37 = task_.Task()
    var_38 = var_37.detect_overdue_tasks()
    task_.Task(team_members=var_38)
    var_40 = bool
    var_41 = task_.Task(tasks=var_33, projects=var_40)
    with pytest.raises(ValueError):
        var_41.update_subtask(parent_task_id=var_11, subtask_id=var_1)


def test_439():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    var_13 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = task_.Task(projects=var_13)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_21 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_22 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    with pytest.raises(ValueError):
        var_21.update_subtask(
            parent_task_id={True, -330.2}, subtask_id=var_15, status=var_22
        )


def test_440():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    var_17 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    var_24 = bool
    var_25 = task_.Task(tasks=var_17, projects=var_24)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_32)
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_25.assign_task(task_id=var_24, member_id=var_24)


def test_441():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    var_9 = task_.Task(projects=var_7)
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_23 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_23.detect_overdue_tasks()
    task_.Task(projects=var_23)
    var_26 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_26.detect_overdue_tasks()
    task_.Task(team_members=var_26)
    with pytest.raises(ValueError):
        var_9.update_task_status(task_id=var_5, new_status=complex(186.0, 518.1659))


def test_442():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6.detect_overdue_tasks()
    task_.Task(projects=var_6)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    var_15 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = var_15.detect_overdue_tasks()
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_28 = task_.Task(team_members=var_26)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    task_.Task(projects=[])
    var_38 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_38.detect_overdue_tasks()
    task_.Task(team_members=var_38)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_28.create_subtask(
            parent_task_id=b"\xc9\xac@p\x84l\x9eM\xb2#K\x89f\xffb\x07H",
            name=var_33,
            description=var_16,
        )


def test_443():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(projects=False)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    var_12 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_19 = task_.Task()
    var_20 = var_19.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    task_.Task()
    var_23 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_23)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_37 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_38 = var_37.detect_overdue_tasks()
    task_.Task(projects=var_37)
    with pytest.raises(ValueError):
        var_12.update_task_status(task_id=var_10, new_status=var_38)


def test_444():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    var_14 = task_.Task(team_members=var_13)
    var_15 = bool
    task_.Task(tasks=var_8, projects=var_15)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    var_19 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_19.assign_task(task_id=var_14, member_id=None)


def test_445():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_4 = var_3.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    task_.Task()
    task_.Task()
    var_8 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_8)
    var_11 = task_.Task()
    var_12 = task_.Task()
    task_.Task(projects=False)
    var_14 = var_12.detect_overdue_tasks()
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_20 = task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_20.update_subtask(
            parent_task_id=1,
            subtask_id=var_14,
            name=var_4,
            description="VidjPeI.s1L3d#{'K",
            status=var_11,
        )


def test_446():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task()
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = task_.Task()
    task_.Task(team_members=var_13)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_14.update_subtask(
            parent_task_id=complex(851.8712, 1115.9738),
            subtask_id=b"(Y\x15\xeb$<\xe1~",
            name=var_14,
        )


def test_447():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=False)
    var_6 = task_.Task()
    var_7 = var_6.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(projects=[])
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_37 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_37)
    var_40 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_44 = task_.Task()
    var_45 = var_44.detect_overdue_tasks()
    task_.Task(team_members=var_45)
    var_47 = bool
    task_.Task(tasks=var_40, projects=var_47)
    var_49 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_49.detect_overdue_tasks()
    task_.Task(team_members=var_49)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_57 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_57.detect_overdue_tasks()
    task_.Task(projects=var_57)
    with pytest.raises(ValueError):
        var_3.assign_task(task_id=2202.49, member_id=(2322.77, -2740))


def test_448():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_10 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_10.detect_overdue_tasks()
    task_.Task(projects=var_10)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    var_18 = task_.Task(tasks=var_17)
    task_.Task()
    var_20 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20.detect_overdue_tasks()
    var_20.detect_overdue_tasks()
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34 = lambda *args, **kwargs: []
    var_35 = task_.Task(tasks=var_34)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_39)
    var_42 = lambda *args, **kwargs: []
    task_.Task(tasks=var_42)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_47 = bytes
    with pytest.raises(ValueError):
        var_35.create_task(
            project_id=var_28,
            name=None,
            description=var_6,
            priority=var_18,
            deadline=var_17,
            estimated_hours=b"\xf9\x08\xaf\x0e",
            required_skills=var_28,
            dependencies=var_47,
        )


def test_449():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_0, subtask_id=var_1, status=var_0)


def test_450():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=-65, member_id=var_0)


def test_451():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_11 = task_.Task(projects=False)
    var_12 = hash
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_12, name=var_11, description=var_12)


def test_452():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    var_18 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_18)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_26)
    task_.Task()
    task_.Task()
    task_.Task()
    var_33 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_33.detect_overdue_tasks()
    task_.Task(team_members=var_33)
    var_36 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_40 = task_.Task()
    var_41 = var_40.detect_overdue_tasks()
    task_.Task(team_members=var_41)
    var_43 = bool
    task_.Task(tasks=var_36, projects=var_43)
    task_.Task()
    with pytest.raises(ValueError):
        var_1.create_subtask(
            parent_task_id=complex(-504.3, -1287.0), name=[], description=var_43
        )


def test_453():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    var_20 = task_.Task()
    task_.Task()
    var_22 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_22)
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    task_.Task()
    task_.Task(projects=False)
    var_30 = lambda *args, **kwargs: []
    var_31 = task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_37 = lambda *args, **kwargs: []
    task_.Task(tasks=var_37)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_42 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_46 = task_.Task()
    var_47 = var_46.detect_overdue_tasks()
    task_.Task(team_members=var_47)
    var_49 = bool
    task_.Task(tasks=var_42, projects=var_49)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_20.assign_task(task_id=var_31, member_id=var_20)


def test_454():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    var_16 = bool
    task_.Task(tasks=var_9, projects=var_16)
    with pytest.raises(ValueError):
        var_5.assign_task(task_id=var_16, member_id={})


def test_455():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: "Team member doesn't have the skills needed"
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id=b"\xde", subtask_id=var_1, description=var_1
        )


def test_456():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    var_6 = task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    with pytest.raises(ValueError):
        var_6.update_subtask(parent_task_id=var_7, subtask_id=var_7)


def test_457():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_24 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_26 = task_.Task(team_members=var_24)
    with pytest.raises(ValueError):
        var_26.search_tasks(
            status=[],
            sort_by=b"&\n\xc59=\xc5k\xeb\x8f6j\x10\xe6\x02\xf4",
            descending=complex(378.0, 760.3085),
        )


def test_458():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    var_14.detect_overdue_tasks()
    task_.Task(tasks=var_14)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = task_.Task()
    var_29 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_33 = task_.Task()
    var_34 = var_33.detect_overdue_tasks()
    task_.Task(team_members=var_34)
    var_36 = bool
    task_.Task(tasks=var_29, projects=var_36)
    var_38 = lambda *args, **kwargs: []
    task_.Task(tasks=var_38)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_27.update_subtask(parent_task_id=var_11, subtask_id="K-$$*^|")


def test_459():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    var_4 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_4.detect_overdue_tasks()
    task_.Task(team_members=var_4)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    task_.Task()
    var_11 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_11)
    var_14 = task_.Task()
    task_.Task(projects=False)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    var_18 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_14.search_tasks(descending=var_18)


def test_460():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_1)
    var_3 = list
    with pytest.raises(ValueError):
        var_2.update_subtask(
            parent_task_id={2262}, subtask_id=1065.22, name=var_3, description=set()
        )


def test_461():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_1.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_16 = task_.Task()
    task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(projects=var_18)
    task_.Task()
    var_22 = abs
    with pytest.raises(ValueError):
        var_16.create_subtask(parent_task_id=var_22, name=1596, description=None)


def test_462():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task()
    var_5 = task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_5, subtask_id=b"`i\x8a", status=())


def test_463():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()


def test_464():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    task_.Task()
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_15 = task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_29 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_29)
    with pytest.raises(ValueError):
        var_15.create_task(
            project_id=b"\xfa\xe9\x928-e]\x7f\xb7\xe9\x99\x07*|",
            name=var_4,
            description=var_21,
            priority=None,
            deadline=2,
            estimated_hours=var_21,
            required_skills=False,
            dependencies=[],
        )


def test_465():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_2.update_subtask(
            parent_task_id="o\n#",
            subtask_id={
                "Invalid status": False,
                "Project name must begin with a letter or number.": -1562,
            },
            description=-637,
        )


def test_466():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_3 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    var_10 = bool
    task_.Task(tasks=var_3, projects=var_10)
    task_.Task()
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_21 = lambda *args, **kwargs: []
    var_22 = task_.Task(tasks=var_21)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_31 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_31.detect_overdue_tasks()
    task_.Task(team_members=var_31)
    with pytest.raises(ValueError):
        var_22.update_subtask(parent_task_id=False, subtask_id=var_1, name=set())


def test_467():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11.detect_overdue_tasks()
    var_11.detect_overdue_tasks()
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_19 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_19)
    var_21 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_25 = task_.Task()
    var_26 = var_25.detect_overdue_tasks()
    task_.Task(team_members=var_26)
    var_28 = bool
    var_29 = task_.Task(tasks=var_21, projects=var_28)
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_40 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_40.detect_overdue_tasks()
    task_.Task(projects=var_40)
    task_.Task()
    with pytest.raises(ValueError):
        var_29.assign_task(task_id=-60.91, member_id=set())


def test_468():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    var_11 = task_.Task(team_members=var_9)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_19 = task_.Task(team_members=var_17)
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    var_25 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25.detect_overdue_tasks()
    var_25.detect_overdue_tasks()
    task_.Task(tasks=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_42 = lambda *args, **kwargs: []
    task_.Task(tasks=var_42)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_11.assign_task(task_id=None, member_id=var_19)


def test_469():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    var_10 = task_.Task()
    var_10.detect_overdue_tasks()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_3.search_tasks(keyword=var_2, status="~n6WCsFqZF\t+Z5H{")


def test_470():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    var_18 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18.detect_overdue_tasks()
    var_18.detect_overdue_tasks()
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(projects=False)
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_2.search_tasks(priority=var_24, sort_by=True)


def test_471():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    var_5 = task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = var_5.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(projects=var_20)
    task_.Task()
    task_.Task()
    task_.Task()
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_31 = task_.Task()
    var_32 = task_.Task()
    var_33 = var_32.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_37 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_37.detect_overdue_tasks()
    task_.Task(team_members=var_37)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_45 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_45.detect_overdue_tasks()
    task_.Task(projects=var_45)
    task_.Task()
    with pytest.raises(ValueError):
        var_31.assign_task(task_id=var_12, member_id=var_33)


def test_472():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    var_4 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_4)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_13 = task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=[])
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_13.assign_task(task_id=None, member_id=None)


def test_473():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    var_5 = task_.Task()
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_16 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    var_23 = bool
    task_.Task(tasks=var_16, projects=var_23)
    var_25 = task_.Task()
    var_26 = var_25.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_30 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_30.detect_overdue_tasks()
    task_.Task(projects=var_30)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    var_35 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_13.create_task(
            project_id=var_26,
            name=var_35,
            description=var_33,
            priority=[1866, -2702.13, True],
            deadline=var_5,
            estimated_hours=var_2,
            required_skills=var_7,
            dependencies=True,
        )


def test_474():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    var_12 = task_.Task(tasks=var_11)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    var_16 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = var_16.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_28 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28.detect_overdue_tasks()
    task_.Task(projects=var_28)
    task_.Task()
    var_32 = task_.Task()
    task_.Task()
    var_36 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_37 = task_.Task()
    task_.Task()
    var_39 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_39.detect_overdue_tasks()
    task_.Task(projects=var_39)
    task_.Task()
    var_43 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_43)
    with pytest.raises(ValueError):
        var_37.create_task(
            project_id={},
            name=var_13,
            description=var_0,
            priority=var_12,
            deadline=var_4,
            estimated_hours=var_36,
            required_skills=var_17,
            dependencies=var_32,
        )


def test_475():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8.detect_overdue_tasks()
    var_8.detect_overdue_tasks()
    var_11 = task_.Task(tasks=var_8)
    task_.Task()
    with pytest.raises(ValueError):
        var_11.create_subtask(
            parent_task_id=var_5,
            name=4115.5,
            description=complex(-2663.8465, -2338.936),
        )


def test_476():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    var_8 = task_.Task()
    var_8.detect_overdue_tasks()
    task_.Task(projects=[])
    var_11 = lambda *args, **kwargs: []
    var_12 = task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_16)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_16.update_task_status(task_id=var_2, new_status=var_12)


def test_477():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=[])
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_25)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_34 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_34)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_42 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_42.detect_overdue_tasks()
    task_.Task(projects=var_42)
    task_.Task()
    task_.Task()
    var_47 = task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_47.create_subtask(
            parent_task_id=var_2, name=var_2, description=complex(1734.0, 102.88949)
        )


def test_478():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = var_5.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    var_24 = task_.Task(projects=[])
    var_25 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_29 = task_.Task()
    var_30 = var_29.detect_overdue_tasks()
    task_.Task(team_members=var_30)
    var_32 = bool
    task_.Task(tasks=var_25, projects=var_32)
    with pytest.raises(ValueError):
        var_24.create_subtask(parent_task_id=False, name=var_20, description=var_7)


def test_479():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    task_.Task()
    var_3 = task_.Task()
    var_3.detect_overdue_tasks()
    task_.Task()
    var_6 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_6.update_task_status(task_id="\x0b`Qu|b~I;Ev:o)", new_status=None)


def test_480():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_14)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(projects=var_22)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_40 = task_.Task()
    var_40.detect_overdue_tasks()
    task_.Task()
    with pytest.raises(ValueError):
        var_14.search_tasks(deadline=var_40)


def test_481():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    task_.Task(projects=[])
    var_40 = lambda *args, **kwargs: []
    task_.Task(tasks=var_40)
    task_.Task()
    var_43 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_46 = lambda *args, **kwargs: []
    task_.Task(tasks=var_46)
    with pytest.raises(ValueError):
        var_43.update_task_status(task_id=set(), new_status=[2327.49])


def test_482():
    var_0 = task_.Task(projects=175)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == 175
    var_1 = float
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=[], name=var_1, description=var_0)


def test_483():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = float
    with pytest.raises(ValueError):
        var_0.search_tasks(
            priority=var_0, status=var_1, sort_by=var_0, descending=781.67
        )


def test_484():
    var_0 = task_.Task(
        tasks=True, team_members={"this subtask doesnt exist": "a_z/[nY]d,?"}
    )
    assert var_0.tasks is True
    assert var_0.team_members == {"this subtask doesnt exist": "a_z/[nY]d,?"}
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=b"Zy>hq", subtask_id=True)


def test_485():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    var_20 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id=-902, subtask_id=[False, -2999.97, "{4l2JM"], status=var_20
        )


def test_486():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    var_3 = var_2.detect_overdue_tasks()
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_9)
    with pytest.raises(ValueError):
        var_7.assign_task(task_id=var_3, member_id=set())


def test_487():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    var_3 = var_1.detect_overdue_tasks()
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    var_6 = task_.Task(team_members=var_5)
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_5)
    task_.Task()
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(team_members=var_13)
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    var_19 = task_.Task()
    var_20 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20.detect_overdue_tasks()
    var_20.detect_overdue_tasks()
    task_.Task(tasks=var_20)
    with pytest.raises(ValueError):
        var_9.create_task(
            project_id=(),
            name=var_3,
            description=var_19,
            priority=var_5,
            deadline=var_9,
            estimated_hours=set(),
            required_skills=var_6,
            dependencies=var_17,
        )


def test_488():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    var_4 = task_.Task()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10 = var_8.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_4.search_tasks(assigned_member=var_10, sort_by=var_5)


def test_489():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = task_.Task()
    var_7 = var_6.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    var_9 = bool
    task_.Task(tasks=var_2, projects=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    task_.Task()
    var_18 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_14)
    with pytest.raises(ValueError):
        var_18.update_subtask(parent_task_id=None, subtask_id=var_9)


def test_490():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_12, name=var_11, description=var_0)


def test_491():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_11)
    task_.Task()
    task_.Task(projects=False)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    var_19 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19.detect_overdue_tasks()
    var_21 = var_19.detect_overdue_tasks()
    task_.Task(tasks=var_19)
    with pytest.raises(ValueError):
        var_11.update_subtask(parent_task_id=var_21, subtask_id=var_0)


def test_492():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_22 = task_.Task()
    var_23 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_23.detect_overdue_tasks()
    task_.Task(projects=var_23)
    task_.Task()
    with pytest.raises(ValueError):
        var_22.create_subtask(parent_task_id=[], name=var_4, description=var_13)


def test_493():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_1.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_1.create_subtask(parent_task_id=set(), name=[2078], description=None)


def test_494():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task()
    var_10 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    var_17 = bool
    task_.Task(tasks=var_10, projects=var_17)
    task_.Task()
    var_20 = task_.Task(projects=False)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20.detect_overdue_tasks()
    var_28 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_28)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_21, subtask_id=var_21, name=var_20)


def test_495():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_3, new_status=b"\xaa\xe9\xa6!\x9f\xb2")


def test_496():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_1.detect_overdue_tasks()
    task_.Task()
    with pytest.raises(ValueError):
        var_0.create_subtask(
            parent_task_id=(340.34, -1516),
            name=b'"\xef\xa5-\x1d\x14{\rT\x12|\x17\xe4\xfe',
            description=None,
        )


def test_497():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_3 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6.detect_overdue_tasks()
    task_.Task(projects=var_6)
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    with pytest.raises(ValueError):
        var_3.update_subtask(
            parent_task_id={
                "deadline": -344.36,
                "the description has to be between 1 to 500 characters": "\x0cXAeq?Qf",
            },
            subtask_id=321.22,
            name={"Team member doesn't exist": "priority,Invalid sorting field"},
        )


@pytest.mark.xfail(strict=True)
def test_498():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    var_10 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10.detect_overdue_tasks()
    var_10.detect_overdue_tasks()
    task_.Task(tasks=var_10)
    var_14 = lambda *args, **kwargs: []
    var_15 = task_.Task(tasks=var_14)
    var_15.create_subtask(
        parent_task_id=3, name=(3367, 610, -3410.24), description=False
    )


def test_499():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    task_.Task()
    var_22 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_22)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    var_27 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36 = task_.Task()
    var_37 = var_36.detect_overdue_tasks()
    task_.Task(team_members=var_37)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_37)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_27.assign_task(
            task_id={"the project ID isn't valid": False},
            member_id=[
                "project_id.priority.deadline.Team members workload capacity has been exceeded",
                -375.65,
                "FBT^[Ig_+\n>\rXFG",
            ],
        )


def test_500():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_1)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_6)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    var_23 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_27 = task_.Task()
    var_28 = var_27.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    var_30 = bool
    task_.Task(tasks=var_23, projects=var_30)
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=1829.43, subtask_id=var_12)


def test_501():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_5 = task_.Task()
    var_6 = task_.Task()
    var_7 = var_6.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(projects=[])
    var_25 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_25)
    with pytest.raises(ValueError):
        var_5.update_task_status(task_id=var_7, new_status=182)


def test_502():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_1.detect_overdue_tasks()
    var_3 = task_.Task()
    var_4 = bool
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=var_3,
            name=-2658,
            description=var_3,
            priority=complex(-2132.515804, 165.36),
            deadline=var_4,
            estimated_hours=[],
            required_skills=var_4,
            dependencies=2641.19,
        )


def test_503():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18 = task_.Task()
    var_19 = task_.Task()
    task_.Task(projects=False)
    var_22 = task_.Task()
    var_23 = var_22.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    var_25 = bool
    task_.Task(tasks=var_18, projects=var_25)
    var_27 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_27)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_33 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_33)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_19.create_subtask(
            parent_task_id=(False, True, True), name=var_3, description=var_29
        )


def test_504():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_11)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_30 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_30.detect_overdue_tasks()
    task_.Task(projects=var_30)
    task_.Task()
    with pytest.raises(ValueError):
        var_2.update_task_status(task_id=var_30, new_status=var_23)


def test_505():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_4 = task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_4.update_task_status(task_id=[], new_status=var_5)


def test_506():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    var_5 = task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    var_11 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_13 = task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    var_17 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    var_21 = task_.Task()
    var_22 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_22)
    with pytest.raises(ValueError):
        var_5.create_task(
            project_id=var_15,
            name=var_4,
            description={"the date is in a wrong format"},
            priority=var_13,
            deadline=var_21,
            estimated_hours=var_11,
            required_skills=-2193,
            dependencies=var_17,
        )


def test_507():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(projects=False)
    var_3 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(team_members=var_13)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(projects=var_22)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_11.update_subtask(
            parent_task_id=var_15, subtask_id=(3430.76,), description=var_3
        )


def test_508():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(team_members=var_9)
    task_.Task()
    task_.Task(projects=False)
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    var_19 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_14.create_subtask(parent_task_id={}, name=var_19, description=var_2)


def test_509():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_1)
    task_.Task()
    var_4 = task_.Task()
    task_.Task()
    var_7 = object
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=var_2,
            name=None,
            description=var_0,
            priority=complex(1982.62793, -9.0),
            deadline=-627.38,
            estimated_hours=var_4,
            required_skills=None,
            dependencies=var_7,
        )


def test_510():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()


def test_511():
    var_0 = task_.Task(projects=False)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects is False
    with pytest.raises(ValueError):
        var_0.update_task_status(
            task_id=var_0, new_status=b"\x8f\xcf\xfe;\xa0~\x17g\xe9}:\x00\xba"
        )


def test_512():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    var_15 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = task_.Task()
    var_20 = var_19.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_29 = task_.Task()
    var_30 = var_29.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_15.create_subtask(
            parent_task_id=complex(1597.16242, 3421.7),
            name=("Invalid dependency ID.", False),
            description=var_30,
        )


def test_513():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_10 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_10.detect_overdue_tasks()
    task_.Task(projects=var_10)
    var_13 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    var_19 = task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(projects=[])
    var_23 = task_.Task()
    var_24 = var_23.detect_overdue_tasks()
    task_.Task(team_members=var_24)
    task_.Task()
    var_28 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_24)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_32 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_36 = task_.Task()
    var_37 = var_36.detect_overdue_tasks()
    task_.Task(team_members=var_37)
    var_39 = bool
    task_.Task(tasks=var_32, projects=var_39)
    with pytest.raises(ValueError):
        var_28.update_task_status(task_id=var_13, new_status=var_19)


def test_514():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_4 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_4.search_tasks(priority=var_2, descending=False)


def test_515():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_1.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_4 = task_.Task()
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_4,
            name=b"W\xc8",
            description=var_0,
            priority=var_4,
            deadline=None,
            estimated_hours=var_1,
            required_skills=var_1,
            dependencies=var_4,
        )


def test_516():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task()
    var_3 = task_.Task()
    var_4 = task_.Task(projects=False)
    var_3.detect_overdue_tasks()
    var_6 = abs
    with pytest.raises(ValueError):
        var_1.create_subtask(parent_task_id=var_6, name=var_6, description=var_4)


def test_517():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_3.search_tasks(assigned_member=var_0, descending=var_2)


def test_518():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=None)
    with pytest.raises(ValueError):
        var_9.create_task(
            project_id=280.58,
            name=var_2,
            description=b"\x91\xbd\x8f%\xaf\xef\x0f\x07\xc1",
            priority=None,
            deadline=[],
            estimated_hours=(),
            required_skills=-1082.59,
            dependencies=var_2,
        )


def test_519():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    var_8 = complex
    with pytest.raises(ValueError):
        var_2.update_subtask(
            parent_task_id="the parent task doesn't exist",
            subtask_id=var_8,
            description=var_8,
        )


def test_520():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_8)
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_17 = task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_17.update_task_status(task_id=None, new_status=var_14)


def test_521():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.update_subtask(
            parent_task_id=var_0,
            subtask_id=("t\x0c)pUhI", -2015.27, 1423),
            status=var_0,
        )


def test_522():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    var_2 = dict
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_0,
            name=var_0,
            description=var_1,
            priority=var_1,
            deadline=var_0,
            estimated_hours=var_1,
            required_skills=674,
            dependencies=var_2,
        )


def test_523():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_21 = task_.Task()
    task_.Task(projects=False)
    var_21.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.create_subtask(
            parent_task_id=var_6, name=var_21, description="O<A:v[Y`::ks:;K"
        )


def test_524():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.create_subtask(parent_task_id=var_0, name="T9/<rW", description=var_0)


def test_525():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    var_5 = task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = var_6.detect_overdue_tasks()
    var_6.detect_overdue_tasks()
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    var_21 = task_.Task(projects=[])
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_10.search_tasks(assigned_member=var_5, deadline=var_7, sort_by=var_21)


def test_526():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_2.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    var_15 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_18)
    task_.Task()
    var_22 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_22)
    task_.Task()
    task_.Task(projects=False)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    var_30 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_31 = var_30.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    var_39 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39.detect_overdue_tasks()
    var_39.detect_overdue_tasks()
    task_.Task(tasks=var_39)
    var_43 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_47 = task_.Task()
    var_48 = var_47.detect_overdue_tasks()
    task_.Task(team_members=var_48)
    var_50 = bool
    var_51 = task_.Task(tasks=var_43, projects=var_50)
    with pytest.raises(ValueError):
        var_51.create_subtask(
            parent_task_id={True, 485.22, "~*&"}, name=var_15, description=var_31
        )


def test_527():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_0, name=var_0, description=var_0)


def test_528():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task(projects=[])
    task_.Task()
    task_.Task()
    var_11 = task_.Task(projects=False)
    task_.Task()
    task_.Task()
    var_16 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_16)
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_11.assign_task(task_id=var_4, member_id=True)


def test_529():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3 = abs
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_3, new_status=None)


def test_530():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    var_14.detect_overdue_tasks()
    task_.Task(tasks=var_14)
    with pytest.raises(ValueError):
        var_3.search_tasks(
            priority="priority", assigned_member=-701.44, deadline=[], sort_by=set()
        )


def test_531():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_19 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_19.detect_overdue_tasks()
    task_.Task(projects=var_19)
    var_22 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_26 = task_.Task()
    var_27 = var_26.detect_overdue_tasks()
    task_.Task(team_members=var_27)
    var_29 = bool
    task_.Task(tasks=var_22, projects=var_29)
    var_31 = task_.Task()
    var_32 = var_31.detect_overdue_tasks()
    var_33 = task_.Task(team_members=var_32)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_40 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_40.detect_overdue_tasks()
    task_.Task(projects=var_40)
    task_.Task()
    task_.Task()
    var_45 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_45)
    var_48 = lambda *args, **kwargs: []
    task_.Task(tasks=var_48)
    task_.Task()
    var_51 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_52 = var_51.detect_overdue_tasks()
    var_53 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_53)
    with pytest.raises(ValueError):
        var_33.assign_task(task_id=var_52, member_id=var_0)


def test_532():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(projects="S<1}bEYj")
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=None)
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    var_16 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16.detect_overdue_tasks()
    var_16.detect_overdue_tasks()
    task_.Task(tasks=var_16)
    with pytest.raises(ValueError):
        var_9.assign_task(task_id=var_16, member_id=var_13)


def test_533():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_1)
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_2, new_status=None)


def test_534():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    var_17 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    var_24 = bool
    task_.Task(tasks=var_17, projects=var_24)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_30 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_30.update_subtask(
            parent_task_id=var_6, subtask_id=var_0, name=(-1909.92, 3)
        )


def test_535():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    var_12 = bool
    task_.Task(tasks=var_5, projects=var_12)
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_2.search_tasks(status={False}, assigned_member=(1900.56, -898, 3))


def test_536():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_7 = var_5.detect_overdue_tasks()
    var_8 = task_.Task(tasks=var_5)
    var_9 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_9)
    with pytest.raises(ValueError):
        var_8.create_subtask(parent_task_id=None, name=var_7, description=False)


def test_537():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    task_.Task()
    var_2 = task_.Task()
    var_2.detect_overdue_tasks()
    task_.Task()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)


def test_538():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_4 = task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=var_5)
    with pytest.raises(ValueError):
        var_7.update_subtask(parent_task_id=var_0, subtask_id=var_4)


def test_539():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    var_13 = bool
    var_14 = task_.Task(tasks=var_6, projects=var_13)
    with pytest.raises(ValueError):
        var_14.assign_task(task_id='VrC"@#XL4Ns2', member_id=[])


def test_540():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6.detect_overdue_tasks()
    var_8 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_8)
    task_.Task()
    var_12 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_12)
    with pytest.raises(ValueError):
        var_6.assign_task(task_id=var_3, member_id=var_12)


def test_541():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2.detect_overdue_tasks()


def test_542():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task(projects="S<1}bEYj")
    var_4 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = task_.Task()
    var_9 = var_8.detect_overdue_tasks()
    task_.Task(team_members=var_9)
    var_11 = bool
    task_.Task(tasks=var_4, projects=var_11)
    var_13 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_13)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_16)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_33 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_33.search_tasks(assigned_member=var_13)


def test_543():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_8 = task_.Task()
    var_9 = var_8.detect_overdue_tasks()
    var_10 = task_.Task(team_members=var_9)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_16)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_36 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_36.detect_overdue_tasks()
    task_.Task(projects=var_36)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_42 = lambda *args, **kwargs: []
    task_.Task(tasks=var_42)
    var_44 = task_.Task()
    var_45 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_45.detect_overdue_tasks()
    var_45.detect_overdue_tasks()
    task_.Task(tasks=var_45)
    var_49 = task_.Task()
    var_50 = var_49.detect_overdue_tasks()
    task_.Task(team_members=var_50)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_50)
    with pytest.raises(ValueError):
        var_44.create_subtask(
            parent_task_id=var_10, name=var_42, description=(-1557.88,)
        )


def test_544():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_1.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_4 = bytes
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_4, new_status=var_4)


def test_545():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    task_.Task(projects=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_31 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_31.detect_overdue_tasks()
    task_.Task(projects=var_31)
    task_.Task()
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_31.assign_task(task_id=var_6, member_id=950.33)


def test_546():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_2)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    var_16 = bool
    task_.Task(tasks=var_9, projects=var_16)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_33 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_33.detect_overdue_tasks()
    task_.Task(projects=var_33)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_39 = task_.Task()
    var_40 = var_39.detect_overdue_tasks()
    task_.Task(team_members=var_40)
    with pytest.raises(ValueError):
        var_39.assign_task(task_id=None, member_id=var_2)


def test_547():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=[], new_status=var_0)


def test_548():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    var_2 = var_1.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_2)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    var_20 = bool
    task_.Task(tasks=var_13, projects=var_20)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_25 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_25)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_33 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_33.detect_overdue_tasks()
    task_.Task(projects=var_33)
    task_.Task()
    task_.Task()
    task_.Task()
    var_39 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_39)
    var_43 = lambda *args, **kwargs: []
    task_.Task(tasks=var_43)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_48 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_48)


def test_549():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    assert var_3.team_members == []
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    var_16 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16.detect_overdue_tasks()
    var_16.detect_overdue_tasks()
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    var_25 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = var_25.detect_overdue_tasks()
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    var_32 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34 = var_32.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_9.update_subtask(
            parent_task_id=438.49, subtask_id=var_26, name=var_0, description=var_34
        )


def test_550():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    task_.Task()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    var_28 = task_.Task(projects=[])
    task_.Task()
    var_30 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_30)
    var_34 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_38 = task_.Task()
    var_39 = var_38.detect_overdue_tasks()
    task_.Task(team_members=var_39)
    var_41 = bool
    task_.Task(tasks=var_34, projects=var_41)
    with pytest.raises(ValueError):
        var_28.create_subtask(parent_task_id=None, name=var_41, description=False)


def test_551():
    var_0 = task_.Task(tasks=set())
    assert var_0.tasks == set()
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = hash
    with pytest.raises(ValueError):
        var_0.search_tasks(keyword={False}, status=var_1)


def test_552():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = str
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_1, name=var_0, description=var_1)


def test_553():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    var_16 = task_.Task(projects=var_14)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_31 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = task_.Task()
    var_33 = var_32.detect_overdue_tasks()
    task_.Task(team_members=var_33)
    var_35 = task_.Task()
    var_36 = var_35.detect_overdue_tasks()
    task_.Task(team_members=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_36)
    var_42 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_42)
    with pytest.raises(ValueError):
        var_31.assign_task(task_id=var_16, member_id=var_42)


def test_554():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    var_13 = task_.Task(projects=var_11)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    var_24 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_22)
    var_28 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    var_33 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_33)
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_13.search_tasks(keyword=var_24, priority=set(), status=())


def test_555():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    with pytest.raises(ValueError):
        var_5.create_subtask(parent_task_id=(), name=var_1, description=False)


def test_556():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(projects=var_18)
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_35 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_35)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_39 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_39, team_members=var_35)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_46 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_46.detect_overdue_tasks()
    task_.Task(projects=var_46)
    task_.Task()
    var_50 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_50)
    var_52 = lambda *args, **kwargs: []
    task_.Task(tasks=var_52)
    task_.Task()
    var_55 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_55)
    with pytest.raises(ValueError):
        var_7.assign_task(task_id=set(), member_id="Project is not active.")


def test_557():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    var_1.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    var_12 = task_.Task(projects=[])
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_12.assign_task(task_id=1961.45, member_id=var_0)


def test_558():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    var_3 = task_.Task()
    task_.Task()
    task_.Task()
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=var_1,
            name=var_0,
            description={},
            priority=var_8,
            deadline=var_1,
            estimated_hours=None,
            required_skills=var_1,
            dependencies=var_2,
        )


def test_559():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_9)
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(team_members=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_26 = task_.Task(projects=False)
    var_27 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_26)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_32 = lambda *args, **kwargs: True
    with pytest.raises(ValueError):
        var_27.create_subtask(parent_task_id=var_32, name=0, description=var_2)


def test_560():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_6, team_members=var_2)
    var_8 = task_.Task()
    var_9 = var_8.detect_overdue_tasks()
    task_.Task(team_members=var_9)
    with pytest.raises(ValueError):
        var_5.search_tasks(
            keyword="X>e}?&C*?BX",
            deadline={
                "deadline.Project name has to start witha letter or number.priority.name",
                1765.29,
            },
        )


def test_561():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_2, name={"*"}, description=var_2)


def test_562():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12.detect_overdue_tasks()
    var_12.detect_overdue_tasks()
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_21 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_21)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_25 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_25, team_members=var_21)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    var_30 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_31 = var_30.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_12.update_task_status(task_id=var_31, new_status=var_36)


def test_563():
    var_0 = task_.Task(projects={})
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == {}
    with pytest.raises(ValueError):
        var_0.search_tasks(keyword=False, descending=b"c\xeb=\xbf?Yo\xe3\x0e\xb1\x9da")


def test_564():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21.detect_overdue_tasks()
    task_.Task(projects=var_21)
    task_.Task()
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    var_28 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_32 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_32, team_members=var_28)
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_8.create_subtask(
            parent_task_id=False, name=[], description=(False, "|*p8\x0c")
        )


def test_565():
    var_0 = int
    var_1 = task_.Task(tasks=-3134, projects=var_0)
    assert var_1.tasks == -3134
    assert var_1.team_members == []
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=var_0,
            name=-591.93,
            description=(2, "name"),
            priority=var_0,
            deadline=1102.42,
            estimated_hours=var_1,
            required_skills=var_0,
            dependencies=True,
        )


def test_566():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    assert var_3.team_members == []
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_16 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    with pytest.raises(ValueError):
        var_16.update_subtask(
            parent_task_id=var_3,
            subtask_id=None,
            name=complex(-3030.94077, 2198.746),
            status=var_17,
        )


def test_567():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4 = var_3.detect_overdue_tasks()
    var_3.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_11 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_11)
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_2.create_subtask(parent_task_id=var_11, name=var_4, description=var_15)


def test_568():
    var_0 = task_.Task(tasks=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: "E"
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_1, subtask_id=var_1)


def test_569():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_0)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(projects=False)
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    task_.Task()
    var_15 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_11)
    var_17 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_17)
    task_.Task()
    var_20 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_20)
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id="priority this subtask doesnt exist priority",
            name=var_5,
            description=(),
            priority="m=gFR\r8q`kf7l",
            deadline=var_17,
            estimated_hours=var_15,
            required_skills=var_6,
            dependencies=var_17,
        )


def test_570():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_18 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_18)
    var_21 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_22 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_22, team_members=var_18)
    task_.Task()
    task_.Task(projects=False)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_43 = lambda *args, **kwargs: []
    task_.Task(tasks=var_43)
    task_.Task()
    task_.Task(projects=[])
    var_48 = lambda *args, **kwargs: []
    task_.Task(tasks=var_48)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_52 = task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    with pytest.raises(ValueError):
        var_52.update_subtask(
            parent_task_id=var_26, subtask_id={}, description=var_21, status=var_21
        )


def test_571():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    var_3 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_3)
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_3, member_id=var_1)


def test_572():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_0)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=var_3,
            name=var_3,
            description=var_2,
            priority=None,
            deadline=var_3,
            estimated_hours=427,
            required_skills={},
            dependencies=var_1,
        )


def test_573():
    var_0 = task_.Task(team_members=-543.28, projects=False)
    assert var_0.tasks == []
    assert var_0.team_members == pytest.approx(-543.28, abs=0.01, rel=0.01)
    assert var_0.projects is False
    with pytest.raises(ValueError):
        var_0.search_tasks(status=3683.6)


def test_574():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_0)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    var_13 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task()
    var_19 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_23, team_members=var_19)
    with pytest.raises(ValueError):
        var_13.update_task_status(task_id=var_2, new_status=var_5)


def test_575():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    with pytest.raises(ValueError):
        var_4.assign_task(task_id=0, member_id=set())


def test_576():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_9 = task_.Task()
    task_.Task()
    var_11 = task_.Task(projects=False)
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    var_16 = bool
    task_.Task(tasks=var_9, projects=var_16)
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_24 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_24.detect_overdue_tasks()
    task_.Task(projects=var_24)
    task_.Task()
    task_.Task(projects=False)
    var_29 = task_.Task()
    var_30 = var_29.detect_overdue_tasks()
    task_.Task(team_members=var_30)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_30)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_43 = lambda *args, **kwargs: []
    task_.Task(tasks=var_43)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_11.update_task_status(task_id=var_43, new_status=var_43)


def test_577():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2.detect_overdue_tasks()
    var_7 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_7)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    with pytest.raises(ValueError):
        var_13.search_tasks(
            keyword=var_0, assigned_member=("G-eH\x0b>yL{~0CZ", 891.62, False)
        )


def test_578():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    var_8 = task_.Task(tasks=var_5)
    with pytest.raises(ValueError):
        var_8.create_subtask(
            parent_task_id=b"((l\xc2*\xd8\xbb7Ts\x12\x95", name=var_5, description=[]
        )


def test_579():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    var_5 = tuple
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_5, new_status=-826)


def test_580():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_0, member_id=var_2)


def test_581():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    var_17 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17.detect_overdue_tasks()
    var_17.detect_overdue_tasks()
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task()
    task_.Task()
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    with pytest.raises(ValueError):
        var_25.search_tasks(status=var_7, deadline=set())


def test_582():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: 3
    with pytest.raises(ValueError):
        var_0.search_tasks(
            keyword="X'r'W}F]q\\\nhl*v9y",
            priority=var_0,
            assigned_member=b"^V\xb8\xb2\xf3\xbd\xc9>\xd3\xeb\x14f^,\x9f9",
            sort_by=var_1,
            descending=var_0,
        )


def test_583():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    var_13 = task_.Task()
    var_13.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_22 = task_.Task()
    var_23 = var_22.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_23)
    var_29 = task_.Task()
    var_30 = var_29.detect_overdue_tasks()
    task_.Task(team_members=var_30)
    var_32 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_32.detect_overdue_tasks()
    task_.Task(team_members=var_32)
    with pytest.raises(ValueError):
        var_10.create_task(
            project_id=var_30,
            name=var_16,
            description=var_16,
            priority=var_16,
            deadline="priority-the project doesnt exist-name-deadline",
            estimated_hours=var_13,
            required_skills=var_16,
            dependencies=var_2,
        )


def test_584():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = task_.Task()
    task_.Task(team_members=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_9 = lambda *args, **kwargs: []
    var_10 = task_.Task(tasks=var_9)
    with pytest.raises(ValueError):
        var_2.search_tasks(keyword=var_10, status={"Q", -2658.72, -598}, sort_by=var_6)


def test_585():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21.detect_overdue_tasks()
    task_.Task(projects=var_21)
    task_.Task(tasks=None, team_members=None)
    var_26 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_30 = task_.Task()
    var_31 = var_30.detect_overdue_tasks()
    var_32 = task_.Task(team_members=var_31)
    var_33 = bool
    task_.Task(tasks=var_26, projects=var_33)
    var_35 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_35.detect_overdue_tasks()
    task_.Task(team_members=var_35)
    with pytest.raises(ValueError):
        var_32.create_subtask(parent_task_id=var_16, name=1137.4, description=var_33)


def test_586():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task(projects=[])
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_15)
    task_.Task()
    var_18 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_20 = task_.Task(projects=var_18)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=var_4,
            name=var_15,
            description=var_20,
            priority=1205.58,
            deadline={"High": -1237.41},
            estimated_hours={"priority"},
            required_skills=var_20,
            dependencies=var_15,
        )


def test_587():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    var_14 = lambda *args, **kwargs: []
    var_15 = task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    var_28 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    with pytest.raises(ValueError):
        var_15.update_task_status(task_id=var_14, new_status=None)


def test_588():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    var_7.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=None)
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_7, new_status={})


def test_589():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_2 = var_1.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    var_4 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = task_.Task(projects=var_2)
    with pytest.raises(ValueError):
        var_7.search_tasks(keyword=False, priority=False, descending=var_4)


def test_590():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    var_3 = task_.Task()
    var_4 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_4)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_18 = task_.Task()
    var_19 = var_18.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_19)
    with pytest.raises(ValueError):
        var_3.update_subtask(
            parent_task_id=b"\xd3", subtask_id=complex(196.642776, 942.62)
        )


def test_591():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_26)
    var_29 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_29)
    var_31 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_35 = task_.Task()
    var_36 = var_35.detect_overdue_tasks()
    task_.Task(team_members=var_36)
    var_38 = bool
    task_.Task(tasks=var_31, projects=var_38)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_42 = lambda *args, **kwargs: []
    task_.Task(tasks=var_42)
    with pytest.raises(ValueError):
        var_3.search_tasks(
            sort_by={
                "Team member doesn't exist": 4323,
                "Budget has to be between 0 and 1000000": "b-yq,bE7UD@p\\s#)",
            },
            descending=b'\xde\xb5\xe4\xce\xba\xeeJ-\x83"E',
        )


def test_592():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    var_1.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.create_subtask(
            parent_task_id=set(), name=var_0, description={-677.26, 1063.72}
        )


def test_593():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_4 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_4)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_16)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = lambda *args, **kwargs: []
    var_24 = task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_24.assign_task(task_id=b"R\xe7]v", member_id=())


def test_594():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    var_3 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_3)
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7 = var_6.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    with pytest.raises(ValueError):
        var_2.update_subtask(parent_task_id=-3714, subtask_id=var_7)


def test_595():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    var_4 = task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task()
    var_14 = task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_14.search_tasks(priority=var_17, assigned_member=var_0, sort_by=var_4)


def test_596():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    var_3 = task_.Task()
    task_.Task(projects=False)
    var_3.detect_overdue_tasks()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_7)
    task_.Task()
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_6.assign_task(task_id=var_7, member_id=var_10)


def test_597():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    var_18 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18.detect_overdue_tasks()
    var_18.detect_overdue_tasks()
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    var_35 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36 = var_35.detect_overdue_tasks()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_39 = task_.Task()
    var_40 = var_39.detect_overdue_tasks()
    task_.Task(team_members=var_40)
    with pytest.raises(ValueError):
        var_39.create_subtask(parent_task_id=var_36, name=var_15, description=True)


def test_598():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.team_members == []
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    var_5 = lambda *args, **kwargs: []
    var_6 = task_.Task(tasks=var_5)
    with pytest.raises(ValueError):
        var_2.assign_task(task_id=var_6, member_id=3144)


def test_599():
    var_0 = lambda *args, **kwargs: "|{&Lo"
    var_1 = task_.Task(team_members=var_0, projects=var_0)
    assert var_1.tasks == []
    with pytest.raises(ValueError):
        var_1.update_subtask(
            parent_task_id=(),
            subtask_id=complex(-3275.0, -3261.0218466),
            description=1450.39,
            status=[],
        )


def test_600():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    var_19 = task_.Task(projects=False)
    var_20 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_23, team_members=var_19)
    var_25 = float
    with pytest.raises(ValueError):
        var_20.create_subtask(parent_task_id=var_25, name=var_4, description=var_2)


def test_601():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    var_0.detect_overdue_tasks()


def test_602():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_10 = task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(projects=var_11)
    task_.Task()
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    var_26 = task_.Task(projects=[])
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_31 = task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_31.create_subtask(parent_task_id=var_10, name=-1521, description=var_26)


def test_603():
    var_0 = task_.Task(tasks=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.update_task_status(
            task_id=complex(-109.395685, 4813.3775), new_status=set()
        )


def test_604():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4 = task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_5 = lambda *args, **kwargs: []
    var_6 = task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_14 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = task_.Task()
    var_19 = var_18.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    var_21 = bool
    task_.Task(tasks=var_14, projects=var_21)
    with pytest.raises(ValueError):
        var_4.search_tasks(priority=var_6, descending=var_1)


def test_605():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    var_5 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_5)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18 = task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_22 = task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_22.create_task(
            project_id=set(),
            name=complex(-4764.245, 763.0),
            description=complex(-791.179512, -1872.83),
            priority=var_3,
            deadline=var_18,
            estimated_hours=b"Q$\xb0\xcb\xf3]\xe0\x1fh\x94\x81\x88\x08\xc4\x16Uo)\xa6",
            required_skills=None,
            dependencies=True,
        )


def test_606():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_0)
    var_3 = task_.Task()
    var_4 = var_3.detect_overdue_tasks()
    task_.Task(team_members=var_4)
    var_6 = float
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_3,
            name=var_6,
            description=var_4,
            priority=var_4,
            deadline=-5396,
            estimated_hours={
                "Dependency does not exist in this project.": "C?Hc>B=",
                "Invalid required skill.": "deadline-this is an invalid date format-Project name has to be between 3 to 100 characters-priority",
            },
            required_skills=var_2,
            dependencies="B`$1-\\2",
        )


def test_607():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4 = var_3.detect_overdue_tasks()
    var_3.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=var_3,
            name=var_4,
            description=var_4,
            priority=var_4,
            deadline=-3751.49,
            estimated_hours=var_1,
            required_skills=-1,
            dependencies=b"\xf15",
        )


def test_608():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    task_.Task()
    var_6 = task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    var_9 = task_.Task()
    var_10 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10.detect_overdue_tasks()
    var_10.detect_overdue_tasks()
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(projects=False)
    var_16 = task_.Task()
    var_17 = var_16.detect_overdue_tasks()
    task_.Task(team_members=var_17)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    var_29 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_29.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    with pytest.raises(ValueError):
        var_9.update_task_status(task_id=var_6, new_status=var_7)


def test_609():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = bytes
    var_9 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_8)
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_26 = task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_9.update_subtask(parent_task_id=var_26, subtask_id=[], description=[True])


def test_610():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_1,
            name=var_0,
            description=var_0,
            priority=var_0,
            deadline=var_1,
            estimated_hours=None,
            required_skills=var_0,
            dependencies=var_1,
        )


def test_611():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = task_.Task()
    task_.Task(team_members=var_5)
    with pytest.raises(ValueError):
        var_6.update_task_status(task_id=var_0, new_status={})


def test_612():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    var_16 = lambda *args, **kwargs: []
    var_17 = task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_17.assign_task(task_id=-1040.5, member_id=1169)


def test_613():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_6, team_members=var_2)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    with pytest.raises(ValueError):
        var_2.assign_task(task_id=var_1, member_id=[])


def test_614():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    var_10 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_10.detect_overdue_tasks()
    var_12 = task_.Task(team_members=var_10)
    with pytest.raises(ValueError):
        var_12.update_task_status(task_id=[], new_status=(False,))


def test_615():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    task_.Task(projects=[])
    task_.Task(projects="S<1}bEYj")
    var_10 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    var_17 = bool
    task_.Task(tasks=var_10, projects=var_17)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    with pytest.raises(ValueError):
        var_6.search_tasks(
            priority=1058.3, assigned_member=var_4, deadline=var_2, sort_by=var_4
        )


def test_616():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    var_4 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_4)
    task_.Task()
    task_.Task(projects=False)
    var_10 = lambda *args, **kwargs: []
    var_11 = task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task()
    var_27 = var_26.detect_overdue_tasks()
    task_.Task(team_members=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = task_.Task(projects=var_27)
    var_33 = list
    task_.Task(tasks=var_33)
    task_.Task()
    task_.Task(projects=False)
    var_37 = task_.Task()
    task_.Task(projects=False)
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    task_.Task()
    var_42 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_42.detect_overdue_tasks()
    var_42.detect_overdue_tasks()
    task_.Task(tasks=var_42)
    with pytest.raises(ValueError):
        var_11.update_subtask(parent_task_id=var_37, subtask_id=var_32, name=var_10)


def test_617():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_12 = task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    var_25 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_29 = task_.Task(team_members=var_27)
    task_.Task()
    task_.Task(projects=False)
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    var_35 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_35.detect_overdue_tasks()
    var_35.detect_overdue_tasks()
    task_.Task(tasks=var_35)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_43 = lambda *args, **kwargs: []
    task_.Task(tasks=var_43)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_51 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_51)
    with pytest.raises(ValueError):
        var_25.update_subtask(parent_task_id=var_29, subtask_id=var_12, name=var_22)


def test_618():
    var_0 = task_.Task(team_members=1)
    assert var_0.tasks == []
    assert var_0.team_members == 1
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.create_subtask(
            parent_task_id=var_0, name={"<#r&", "e\x0cuM"}, description=var_0
        )


def test_619():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11.detect_overdue_tasks()
    var_11.detect_overdue_tasks()
    task_.Task(tasks=var_11)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_20)
    var_23 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_27 = task_.Task()
    var_28 = var_27.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    var_30 = bool
    task_.Task(tasks=var_23, projects=var_30)
    task_.Task()
    task_.Task(projects=False)
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_41 = task_.Task()
    var_42 = var_41.detect_overdue_tasks()
    task_.Task(team_members=var_42)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_42)
    var_48 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_48)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_11.update_subtask(
            parent_task_id=var_23,
            subtask_id=(True, "name.name.Low", -668),
            description=["Invalid member ID", "#m3ZqraM:sVA"],
        )


def test_620():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_9)
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    var_14 = task_.Task(team_members=var_12)
    task_.Task(tasks=None, team_members=None)
    with pytest.raises(ValueError):
        var_9.create_subtask(parent_task_id=var_14, name=var_12, description=var_4)


def test_621():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task()
    var_10 = task_.Task(projects=False)
    var_11 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_11.search_tasks(assigned_member=None, descending=var_0)


def test_622():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    var_15 = task_.Task(team_members=var_14)
    var_16 = task_.Task()
    var_17 = var_16.detect_overdue_tasks()
    task_.Task(team_members=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_17)
    var_23 = list
    task_.Task(tasks=var_23)
    with pytest.raises(ValueError):
        var_15.search_tasks(deadline=["JE"], sort_by=var_23)


def test_623():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = object
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=var_7,
            name=(),
            description=1014.85,
            priority=var_7,
            deadline=None,
            estimated_hours=4989,
            required_skills={},
            dependencies=var_7,
        )


def test_624():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=False)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    var_10 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10.detect_overdue_tasks()
    var_10.detect_overdue_tasks()
    task_.Task(tasks=var_10)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_28)
    var_31 = task_.Task()
    var_32 = var_31.detect_overdue_tasks()
    task_.Task(team_members=var_32)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_32)
    var_38 = list
    task_.Task(tasks=var_38)
    task_.Task()


def test_625():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = var_8.detect_overdue_tasks()
    var_10 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_12 = task_.Task(team_members=var_10)
    with pytest.raises(ValueError):
        var_8.assign_task(task_id=var_9, member_id=var_12)


def test_626():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(projects=var_15)
    task_.Task()


def test_627():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    var_11 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_18 = bool
    task_.Task(tasks=var_11, projects=var_18)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_31 = lambda *args, **kwargs: []
    var_32 = task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_38 = lambda *args, **kwargs: []
    task_.Task(tasks=var_38)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_44 = task_.Task()
    var_45 = var_44.detect_overdue_tasks()
    task_.Task(team_members=var_45)
    with pytest.raises(ValueError):
        var_32.assign_task(task_id=var_2, member_id=True)


def test_628():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_1 = var_0.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.search_tasks(keyword=966, assigned_member=var_1)


@pytest.mark.xfail(strict=True)
def test_629():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(projects=[])
    var_1.detect_overdue_tasks()


def test_630():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    var_4 = task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    var_4.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    var_14 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_20 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_20)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(projects=[])
    var_36 = int
    with pytest.raises(ValueError):
        var_14.update_task_status(task_id=var_5, new_status=var_36)


def test_631():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_8 = task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    with pytest.raises(ValueError):
        var_8.assign_task(task_id=[-210, 1571.95], member_id=var_8)


def test_632():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_14)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    var_20 = task_.Task()
    task_.Task(projects=False)
    var_22 = var_20.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_28 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28.detect_overdue_tasks()
    task_.Task(projects=var_28)
    task_.Task()
    task_.Task(projects=False)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_45 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_46 = var_45.detect_overdue_tasks()
    var_47 = task_.Task(projects=var_45)
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_47.create_task(
            project_id=var_17,
            name=var_46,
            description=b"p\xd46",
            priority=var_17,
            deadline=var_0,
            estimated_hours=var_22,
            required_skills=var_17,
            dependencies=var_17,
        )


def test_633():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(projects=var_1)
    var_4 = bytes
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=var_4,
            name=var_0,
            description=var_4,
            priority=[1, -2575.93],
            deadline=var_3,
            estimated_hours=set(),
            required_skills=var_4,
            dependencies=var_3,
        )


def test_634():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = var_5.detect_overdue_tasks()
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_10)
    var_16 = list
    task_.Task(tasks=var_16)
    var_18 = task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = task_.Task()
    task_.Task()
    task_.Task()
    var_27 = task_.Task()
    with pytest.raises(ValueError):
        var_27.search_tasks(
            keyword=var_23,
            priority=var_18,
            status=1000,
            deadline=var_6,
            sort_by={"+gH*wbGY<3jQ\tUL\n["},
        )


def test_635():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(projects=var_15)
    task_.Task()
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_24 = task_.Task()
    var_24.detect_overdue_tasks()
    task_.Task()
    var_28 = list
    with pytest.raises(ValueError):
        var_5.create_task(
            project_id=1470.27,
            name=var_8,
            description=var_3,
            priority=464.08,
            deadline=var_3,
            estimated_hours="C(%81q!Lh*Z`Txnn6)",
            required_skills=var_28,
            dependencies=var_24,
        )


def test_636():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_7 = var_6.detect_overdue_tasks()
    task_.Task(projects=[])
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=var_6,
            name=var_1,
            description=var_14,
            priority=var_12,
            deadline=["$;"],
            estimated_hours=None,
            required_skills=var_7,
            dependencies=var_9,
        )


def test_637():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    var_9 = task_.Task(team_members=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_8)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_28 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28.detect_overdue_tasks()
    var_30 = task_.Task(projects=var_28)
    var_31 = task_.Task()
    with pytest.raises(ValueError):
        var_30.update_subtask(parent_task_id=var_9, subtask_id=var_30, status=var_31)


def test_638():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    var_14.detect_overdue_tasks()
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=None)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_26 = task_.Task()
    var_27 = var_26.detect_overdue_tasks()
    task_.Task(team_members=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_27)
    task_.Task()
    var_34 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_34)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_38 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_38, team_members=var_34)
    task_.Task()
    var_41 = task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_41.search_tasks(
            keyword=b"D$\xe2\x91\x9a\xe9T\xdb\x1d\xea*x",
            priority=True,
            deadline=(1047.39,),
        )


def test_639():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_9)
    task_.Task()
    var_13 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_13)
    task_.Task(projects=complex(-329.8449845, 437.753077))


def test_640():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_13 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    var_22 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22.detect_overdue_tasks()
    var_22.detect_overdue_tasks()
    task_.Task()
    with pytest.raises(ValueError):
        var_13.assign_task(task_id=b"`\x9a\xe6\x1e", member_id=var_22)


def test_641():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_10)
    var_16 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    var_23 = bool
    task_.Task(tasks=var_16, projects=var_23)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    var_27 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_30 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_30)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    var_35 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39 = var_35.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_9.create_subtask(
            parent_task_id=(101, False, 1385), name=var_27, description=var_39
        )


def test_642():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    var_17 = bool
    task_.Task(tasks=var_10, projects=var_17)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_24 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_24)
    var_27 = task_.Task()
    var_28 = var_27.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_28)
    var_34 = task_.Task()
    var_35 = var_34.detect_overdue_tasks()
    task_.Task(team_members=var_35)
    task_.Task()
    var_38 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_38)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_44 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_44)
    var_48 = int
    with pytest.raises(ValueError):
        var_5.create_subtask(
            parent_task_id=("k2)i\t",), name=var_48, description=var_17
        )


def test_643():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_14, team_members=var_10)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    var_26 = lambda *args, **kwargs: []
    var_27 = task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_27.update_task_status(
            task_id=complex(1332.5, 1737.0616451),
            new_status={"8bA \x0cJ(II0|>n/\t<+", -3687, "pVCjd2<}>"},
        )


def test_644():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = int
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_1, member_id=var_0)


def test_645():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    var_20 = bool
    task_.Task(tasks=var_13, projects=var_20)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(tasks=None, team_members=None)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    var_33 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_44 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_44.detect_overdue_tasks()
    task_.Task(projects=var_44)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_52 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_52.detect_overdue_tasks()
    task_.Task(projects=var_52)
    task_.Task()
    with pytest.raises(ValueError):
        var_33.search_tasks(keyword=complex(-521.1, 2784.8250215))


def test_646():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_647():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_4.tasks == []
    task_.Task()
    task_.Task()
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task()
    var_11 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_18 = bool
    task_.Task(tasks=var_11, projects=var_18)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    var_30 = task_.Task(projects=[])
    var_31 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_31.detect_overdue_tasks()
    task_.Task(team_members=var_31)
    var_34 = task_.Task()
    var_35 = var_34.detect_overdue_tasks()
    task_.Task(team_members=var_35)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_35)
    var_41 = list
    task_.Task(tasks=var_41)
    with pytest.raises(ValueError):
        var_30.update_task_status(
            task_id=var_8, new_status={"the descending has to be boolean": False}
        )


def test_648():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_3)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_7, team_members=var_3)
    task_.Task(tasks=None, team_members=None)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    var_13 = task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_21 = task_.Task()
    var_21.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=var_13,
            name=var_4,
            description=-2723.43,
            priority=var_11,
            deadline=570.24,
            estimated_hours=var_14,
            required_skills=",|-",
            dependencies=var_21,
        )


def test_649():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    var_3 = var_1.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_1.update_subtask(parent_task_id=var_0, subtask_id=var_3)


def test_650():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    var_10 = task_.Task()
    var_11 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_15, team_members=var_11)
    var_17 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_17)
    with pytest.raises(ValueError):
        var_2.assign_task(task_id=var_10, member_id=[2691.7, -1912, False])


def test_651():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_26)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    var_32 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_32)
    with pytest.raises(ValueError):
        var_32.update_task_status(task_id=var_0, new_status=-2769)


def test_652():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task()
    var_12 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(projects=var_22)
    task_.Task()
    with pytest.raises(ValueError):
        var_0.update_subtask(parent_task_id=var_12, subtask_id="priority", name=set())


def test_653():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = task_.Task()
    var_9 = var_8.detect_overdue_tasks()
    task_.Task(team_members=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_9)
    var_15 = list
    var_16 = task_.Task(tasks=var_15)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = task_.Task(projects=var_18)
    task_.Task(projects="S<1}bEYj")
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_41 = lambda *args, **kwargs: []
    task_.Task(tasks=var_41)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_23.update_subtask(parent_task_id="b3\n!fj6%!C", subtask_id=var_16)


def test_654():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = lambda *args, **kwargs: []
    var_7 = task_.Task(tasks=var_6)
    task_.Task()
    var_9 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_11 = task_.Task(projects=var_9)
    var_12 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    with pytest.raises(ValueError):
        var_12.update_subtask(
            parent_task_id=var_11,
            subtask_id=var_7,
            name=var_12,
            status={
                "Estimated hours must be numeric.": 358.23,
                "Budget has to be between 0 and 1000000": 5504.58,
            },
        )


def test_655():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    var_5 = task_.Task()
    var_7 = task_.Task()
    var_8 = task_.Task()
    task_.Task(projects=False)
    var_11 = task_.Task()
    var_12 = var_11.detect_overdue_tasks()
    var_13 = task_.Task(team_members=var_12)
    var_14 = bool
    task_.Task(tasks=var_7, projects=var_14)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_5.create_task(
            project_id=False,
            name=(),
            description=var_12,
            priority=var_8,
            deadline=var_2,
            estimated_hours=var_2,
            required_skills=var_14,
            dependencies=var_13,
        )


def test_656():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = task_.Task()
    var_4 = var_3.detect_overdue_tasks()
    task_.Task(team_members=var_4)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    task_.Task()
    task_.Task()
    var_22 = task_.Task(projects=False)
    var_23 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_22)
    with pytest.raises(ValueError):
        var_23.assign_task(task_id={}, member_id=var_13)


def test_657():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    var_3 = task_.Task()
    var_3.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(projects=var_8)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    with pytest.raises(ValueError):
        var_8.search_tasks(deadline=var_3, sort_by=-3148.18)


def test_658():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    with pytest.raises(ValueError):
        var_1.update_subtask(
            parent_task_id=-1849,
            subtask_id=var_5,
            description=b"\x01;Yfg<\xbc\xc7nF\xb3|_.\x06\x8f\xfe\xbd",
        )


def test_659():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9.detect_overdue_tasks()
    var_11 = var_9.detect_overdue_tasks()
    task_.Task()
    var_13 = task_.Task(projects=False)
    task_.Task(projects="S<1}bEYj")
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    var_24 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_27)
    task_.Task(tasks=None, team_members=None)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_27.create_task(
            project_id=None,
            name=1123.32,
            description=var_9,
            priority=var_24,
            deadline=var_13,
            estimated_hours={
                "this is an invalid format": "priority,In Progress",
                "Description must contain 1 to 500 characters.": 1992.15,
                "Active": 825.45,
            },
            required_skills=None,
            dependencies=var_11,
        )


def test_660():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()


def test_661():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_7 = task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task()
    var_15 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_15)
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    var_20 = task_.Task(team_members=var_18)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_20.search_tasks(keyword=var_1, status="name-priority", descending=var_7)


def test_662():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_6, team_members=var_2)
    var_8 = task_.Task()
    var_9 = var_8.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    task_.Task(projects=var_13)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    var_22 = task_.Task()
    var_23 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23.detect_overdue_tasks()
    var_23.detect_overdue_tasks()
    task_.Task(tasks=var_23)
    task_.Task()
    var_28 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_28)
    task_.Task(tasks=None, team_members=None)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_43 = lambda *args, **kwargs: []
    task_.Task(tasks=var_43)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    var_49 = task_.Task()
    var_50 = task_.Task(projects=False)
    var_49.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_53 = lambda *args, **kwargs: []
    task_.Task(tasks=var_53)
    var_55 = list
    with pytest.raises(ValueError):
        var_13.create_task(
            project_id=var_9,
            name=var_49,
            description=var_50,
            priority=var_22,
            deadline=var_0,
            estimated_hours=True,
            required_skills=var_20,
            dependencies=var_55,
        )


def test_663():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    var_3 = var_2.detect_overdue_tasks()
    task_.Task()
    var_5 = task_.Task(projects=False)
    var_6 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_9 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_9, team_members=var_5)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(projects=False)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    with pytest.raises(ValueError):
        var_15.create_task(
            project_id=[True, True],
            name=var_9,
            description=complex(253.84932, 811.83585),
            priority=var_3,
            deadline=var_6,
            estimated_hours=var_2,
            required_skills=None,
            dependencies=set(),
        )


def test_664():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task()
    var_17 = var_16.detect_overdue_tasks()
    task_.Task(team_members=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_17)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_665():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=set(),
            name=var_1,
            description=2,
            priority=var_3,
            deadline=var_1,
            estimated_hours=var_3,
            required_skills="assigned_memberthe dates have to be in a dd/mm/yyyy formatdeadline",
            dependencies=var_1,
        )


def test_666():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    var_20 = task_.Task()
    var_22 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_18)
    task_.Task()
    var_25 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_25)
    with pytest.raises(ValueError):
        var_20.create_task(
            project_id=("M*Tyw\\^Aj.b7LFJB", -473.2, 137),
            name=[],
            description=3090,
            priority=var_22,
            deadline="%",
            estimated_hours=True,
            required_skills={
                "Estimated hours must be finite.": False,
                "this subtask doesnt exist": -178.75,
            },
            dependencies=[-3111.0],
        )


def test_667():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = set
    with pytest.raises(ValueError):
        var_0.create_subtask(
            parent_task_id=var_0, name=var_2, description=[True, -104, True]
        )


def test_668():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    var_19 = task_.Task(tasks=var_18)
    task_.Task()
    var_21 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_21.create_subtask(parent_task_id=var_18, name=False, description=var_19)


def test_669():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    task_.Task()
    var_8 = task_.Task()
    task_.Task(projects=False)
    var_10 = var_8.detect_overdue_tasks()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_8.search_tasks(status=-78, deadline=var_10, sort_by=(), descending={})


def test_670():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = task_.Task()
    var_7 = var_6.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    var_9 = bool
    task_.Task(tasks=var_2, projects=var_9)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(projects=[])
    var_22 = task_.Task()
    var_23 = var_22.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_23)
    var_29 = list
    task_.Task(tasks=var_29)
    task_.Task()
    with pytest.raises(ValueError):
        var_14.update_task_status(task_id=True, new_status=None)


def test_671():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = abs
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_2, member_id=var_0)


def test_672():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = task_.Task()
    task_.Task(team_members=var_5)
    task_.Task()
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    task_.Task()
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_29 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_29)
    var_33 = bytes
    var_34 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_33)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    var_38 = task_.Task()
    var_39 = var_38.detect_overdue_tasks()
    task_.Task(team_members=var_39)
    var_41 = task_.Task()
    var_42 = var_41.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_44 = task_.Task(projects=var_39)
    var_45 = list
    task_.Task(tasks=var_45)
    var_47 = lambda *args, **kwargs: [3, False, "deadline"]
    with pytest.raises(ValueError):
        var_44.create_task(
            project_id=var_47,
            name=True,
            description=complex(-1229.76, -890.106275),
            priority=var_42,
            deadline=var_6,
            estimated_hours=var_34,
            required_skills=var_10,
            dependencies=-29,
        )


def test_673():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4 = var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    with pytest.raises(ValueError):
        var_2.assign_task(task_id=var_4, member_id=complex(-2879.9, -1842.625))


def test_674():
    var_0 = bool
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.search_tasks(
            keyword=-972.42, status=var_0, deadline=var_0, descending=var_0
        )


def test_675():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    var_3 = var_2.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_3)
    var_9 = list
    task_.Task(tasks=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=[])
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_35 = task_.Task()
    task_.Task()
    var_37 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_37.detect_overdue_tasks()
    var_39 = task_.Task(projects=var_37)
    task_.Task()
    var_42 = task_.Task()
    var_43 = var_42.detect_overdue_tasks()
    task_.Task(team_members=var_43)
    var_45 = task_.Task()
    var_46 = var_45.detect_overdue_tasks()
    task_.Task(team_members=var_46)
    task_.Task()
    var_50 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_46)
    with pytest.raises(ValueError):
        var_50.create_task(
            project_id=var_39,
            name=var_15,
            description=var_35,
            priority=set(),
            deadline=set(),
            estimated_hours=("JcH", -982.55, "td[IO[3)9s{Hq[C&[#"),
            required_skills=var_6,
            dependencies=(),
        )


def test_676():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    var_10 = lambda *args, **kwargs: []
    var_11 = task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_11.update_task_status(task_id=var_2, new_status=False)


def test_677():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(team_members=var_13)
    var_15 = task_.Task(tasks=None, team_members=None)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22 = var_15.detect_overdue_tasks()
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = task_.Task()
    var_29 = var_28.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_29)
    var_35 = list
    task_.Task(tasks=var_35)
    with pytest.raises(ValueError):
        var_11.search_tasks(priority=var_22, assigned_member=var_35)


def test_678():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_1 = var_0.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id=var_0, subtask_id=var_0, description=var_1, status=1
        )


def test_679():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_11 = task_.Task()
    task_.Task()
    var_13 = task_.Task(projects=False)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_18 = bool
    task_.Task(tasks=var_11, projects=var_18)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_32 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_32)
    task_.Task()
    task_.Task(projects=False)
    var_37 = lambda *args, **kwargs: []
    task_.Task(tasks=var_37)
    task_.Task()
    var_40 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_40.detect_overdue_tasks()
    var_40.detect_overdue_tasks()
    task_.Task(tasks=var_40)
    var_44 = lambda *args, **kwargs: []
    task_.Task(tasks=var_44)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=1444.02)
    with pytest.raises(ValueError):
        var_13.update_subtask(parent_task_id=-1241, subtask_id=0, description=var_44)


def test_680():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = set
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=-424.24, member_id=var_2)


def test_681():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_13)
    task_.Task(tasks=None, team_members=None)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_22)
    var_28 = list
    task_.Task(tasks=var_28)
    task_.Task()
    var_31 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_31)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_35 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_35, team_members=var_31)
    task_.Task()
    task_.Task(projects=False)
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_46 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_46)
    task_.Task()
    var_50 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_53 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_53.detect_overdue_tasks()
    task_.Task(projects=var_53)
    with pytest.raises(ValueError):
        var_50.update_task_status(task_id=False, new_status={-2096.96})


def test_682():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = tuple
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_0, name=None, description=var_1)


def test_683():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    task_.Task(tasks=var_7)
    with pytest.raises(ValueError):
        var_3.assign_task(task_id=var_7, member_id=var_7)


def test_684():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    var_23 = task_.Task()
    var_24 = var_23.detect_overdue_tasks()
    task_.Task(team_members=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_24)
    task_.Task()
    task_.Task(projects=False)


def test_685():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(team_members=var_9)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=1444.02)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    var_21 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_37 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_37)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_41 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_41, team_members=var_37)
    with pytest.raises(ValueError):
        var_21.search_tasks(assigned_member="deadline", descending=var_12)


def test_686():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_14)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=None)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    var_36 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_36.assign_task(task_id=var_28, member_id=169)


def test_687():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(projects=False)
    var_8 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    var_28 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28.detect_overdue_tasks()
    var_28.detect_overdue_tasks()
    task_.Task(tasks=var_28)
    with pytest.raises(ValueError):
        var_3.update_subtask(parent_task_id=var_0, subtask_id=var_25, description=var_8)


def test_688():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task()
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    var_16 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = task_.Task()
    task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_24 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_24.detect_overdue_tasks()
    task_.Task(team_members=var_24)
    var_27 = task_.Task()
    var_28 = var_27.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_33 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_33)
    var_37 = lambda *args, **kwargs: []
    task_.Task(tasks=var_37)
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_19.assign_task(task_id=var_16, member_id={})


def test_689():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id={}, name=-1, description=var_0)


def test_690():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task(tasks=None, team_members=None)
    var_1.detect_overdue_tasks()
    var_3 = str
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=False, member_id=var_3)


def test_691():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    var_10 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_10.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    var_15 = task_.Task(team_members=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_14)
    var_20 = list
    task_.Task(tasks=var_20)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_15.search_tasks(priority=var_8, sort_by=var_2)


def test_692():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task(tasks=None, team_members=None)
    task_.Task()
    var_11 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_15, team_members=var_11)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_22 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_22.detect_overdue_tasks()
    task_.Task(projects=var_22)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_40 = task_.Task()
    var_41 = var_40.detect_overdue_tasks()
    task_.Task(team_members=var_41)
    var_43 = bool
    task_.Task(tasks=var_36, projects=var_43)
    var_45 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_45)


def test_693():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_2)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_6, team_members=var_2)
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(team_members=var_8)


def test_694():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_0)
    var_3 = task_.Task()
    var_4 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = task_.Task(projects=var_4)
    var_8 = lambda *args, **kwargs: [-193, "nF{8VHmOEtWp a"]
    with pytest.raises(ValueError):
        var_6.create_task(
            project_id=var_2,
            name=var_2,
            description=None,
            priority=var_8,
            deadline=var_3,
            estimated_hours=var_3,
            required_skills=(),
            dependencies=3168.87,
        )


def test_695():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_2 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_2)
    task_.Task(projects="S<1}bEYj")
    task_.Task(tasks=None, team_members=None)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_17 = task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(projects=var_18)
    task_.Task()
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_17.search_tasks(
            keyword="priority",
            assigned_member=b"\x9d\xa4\xc10fj\xf2\x9e\x1b\xd3\x1d\xc7",
            deadline=None,
            sort_by=complex(767.49843, 1509.55),
        )


def test_696():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_6 = task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_6.search_tasks(deadline=-2188)


def test_697():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(projects=var_15)
    task_.Task()
    var_19 = task_.Task()
    var_20 = var_19.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_27.assign_task(task_id={}, member_id=' \\5[l\t^+5"f]Kau\rK@')


def test_698():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_4 = bytes
    var_5 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_4)
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    var_24 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_5.assign_task(task_id=var_4, member_id=var_24)


def test_699():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_10)
    var_16 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(tasks=None, team_members=None)
    with pytest.raises(ValueError):
        var_16.update_task_status(
            task_id=var_16, new_status=complex(-3861.55, -3704.0553)
        )


def test_700():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(tasks=None, team_members=None)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_27)
    task_.Task(projects=1444.02)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_701():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    task_.Task()
    var_16 = task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    var_22 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22.detect_overdue_tasks()
    var_22.detect_overdue_tasks()
    task_.Task(tasks=var_22)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_44 = lambda *args, **kwargs: []
    task_.Task(tasks=var_44)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_53 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_53.detect_overdue_tasks()
    var_55 = task_.Task(team_members=var_53)
    with pytest.raises(ValueError):
        var_16.search_tasks(priority=var_55, status=b"D\xb6e\x86=x8\xed=c\xa1")


def test_702():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    var_19 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    var_26 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_26)
    with pytest.raises(ValueError):
        var_19.assign_task(task_id=complex(902.0, -2166.7079), member_id=var_3)


def test_703():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    var_27 = task_.Task(projects=var_25)
    with pytest.raises(ValueError):
        var_20.create_task(
            project_id=var_7,
            name=var_10,
            description=var_10,
            priority=(),
            deadline=var_20,
            estimated_hours=var_10,
            required_skills="-\x0c1E4Aa",
            dependencies=var_27,
        )


def test_704():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    task_.Task(tasks=var_7)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = task_.Task()
    task_.Task(team_members=var_14)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task(tasks=None, team_members=None)
    var_23 = lambda *args, **kwargs: []
    var_24 = task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    var_32 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_33 = var_32.detect_overdue_tasks()
    var_34 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_34)
    with pytest.raises(ValueError):
        var_24.update_subtask(parent_task_id=var_33, subtask_id=var_7, name=var_15)


def test_705():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task()
    task_.Task()
    var_12 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_12)
    task_.Task(tasks=None, team_members=None)
    var_18 = lambda *args, **kwargs: []
    var_19 = task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    task_.Task(tasks=None, team_members=None)
    var_38 = lambda *args, **kwargs: []
    task_.Task(tasks=var_38)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_19.update_subtask(parent_task_id=var_38, subtask_id=var_34)


def test_706():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = var_5.detect_overdue_tasks()
    var_7 = var_5.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=var_2,
            name=var_4,
            description=var_2,
            priority=var_0,
            deadline=var_2,
            estimated_hours=var_6,
            required_skills=var_5,
            dependencies=var_7,
        )


def test_707():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_2 = task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    var_7.detect_overdue_tasks()
    var_10 = task_.Task(tasks=var_7)
    with pytest.raises(ValueError):
        var_10.assign_task(task_id=var_2, member_id=var_4)


def test_708():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_21 = task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_25 = task_.Task()
    task_.Task()
    var_27 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27.detect_overdue_tasks()
    task_.Task(projects=var_27)
    with pytest.raises(ValueError):
        var_21.update_task_status(task_id=(), new_status=var_25)


def test_709():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    var_2 = task_.Task(tasks=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_5 = task_.Task()
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task()
    with pytest.raises(ValueError):
        var_5.assign_task(task_id=var_2, member_id=b"\xd73\x97\xcc<G\x06")


def test_710():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task(tasks=None, team_members=None)
    with pytest.raises(ValueError):
        var_5.create_subtask(parent_task_id=-566.37, name=None, description=None)


def test_711():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    assert var_4.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    var_23 = task_.Task(projects=[])
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_30 = task_.Task()
    task_.Task(projects=False)
    var_33 = task_.Task()
    var_34 = var_33.detect_overdue_tasks()
    task_.Task(team_members=var_34)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_34)
    var_40 = list
    task_.Task(tasks=var_40)
    task_.Task(projects="S<1}bEYj")
    var_43 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_43.detect_overdue_tasks()
    task_.Task(team_members=var_43)
    with pytest.raises(ValueError):
        var_30.update_task_status(task_id=var_8, new_status=var_23)


def test_712():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=None)
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_9.update_subtask(parent_task_id=var_9, subtask_id=-3714)


def test_713():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task()
    task_.Task()
    var_14 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = task_.Task()
    var_19 = var_18.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    var_21 = bool
    task_.Task(tasks=var_14, projects=var_21)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_43 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_46 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_46.detect_overdue_tasks()
    task_.Task(projects=var_46)
    with pytest.raises(ValueError):
        var_43.search_tasks(assigned_member=(-1,))


def test_714():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = task_.Task()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    var_7 = task_.Task(tasks=None, team_members=None)
    var_7.detect_overdue_tasks()
    var_9 = abs
    with pytest.raises(ValueError):
        var_2.create_subtask(parent_task_id=var_4, name=2, description=var_9)


def test_715():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=None,
            name=var_2,
            description=var_2,
            priority=["deadline:the deadline is after the end date:priority:name"],
            deadline=-940.1,
            estimated_hours=var_14,
            required_skills=var_9,
            dependencies=var_9,
        )


def test_716():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=var_21)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(tasks=None, team_members=None)
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    var_37 = lambda *args, **kwargs: []
    var_38 = task_.Task(tasks=var_37)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_26.assign_task(task_id=set(), member_id=var_38)


def test_717():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_13 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13.detect_overdue_tasks()
    var_15 = task_.Task(projects=var_13)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=var_24,
            name=[-1073.0, True],
            description=var_15,
            priority=var_24,
            deadline=True,
            estimated_hours=None,
            required_skills=-677.93,
            dependencies=var_0,
        )


def test_718():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    var_7 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_7)
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(team_members=var_9)
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(team_members=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_13)
    task_.Task()
    task_.Task(projects=False)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    var_24 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_24.detect_overdue_tasks()
    var_24.detect_overdue_tasks()
    task_.Task(tasks=var_24)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    var_31 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_33 = var_31.detect_overdue_tasks()
    var_34 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_38 = task_.Task()
    var_39 = var_38.detect_overdue_tasks()
    task_.Task(team_members=var_39)
    var_41 = bool
    task_.Task(tasks=var_34, projects=var_41)
    var_43 = task_.Task()
    var_44 = task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_43.create_subtask(parent_task_id=var_33, name=var_33, description=var_44)


def test_719():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_2.tasks == []
    var_2.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_9 = task_.Task()
    var_10 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_10.detect_overdue_tasks()
    task_.Task(projects=var_10)
    with pytest.raises(ValueError):
        var_10.create_task(
            project_id=["'M8cH8u1+sH%M,UT", False],
            name=None,
            description={},
            priority=var_9,
            deadline=var_0,
            estimated_hours=var_0,
            required_skills=var_5,
            dependencies=b"\xd6\x82",
        )


def test_720():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_2.assign_task(task_id=var_3, member_id=var_0)


def test_721():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = tuple
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_1, name=var_1, description=var_1)


def test_722():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=(), new_status=True)


def test_723():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=[338.6, True],
            name=var_0,
            description=b"'\x9d{\xce\x85\xabpi\x03\x02\x98\xee\xca\xda\xa0\x0f\x8e\xd8\xd4",
            priority="O+|}L5",
            deadline=(),
            estimated_hours=b'Rt%\xec"\xc3\x1aD\x8c;\xd3:\xb6e\x8e\xce',
            required_skills=var_0,
            dependencies=True,
        )


def test_724():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_2.tasks == []
    var_2.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_6 = lambda *args, **kwargs: []
    var_7 = task_.Task(tasks=var_6)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_23 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_23)
    task_.Task(projects=1444.02)
    with pytest.raises(ValueError):
        var_7.assign_task(
            task_id={"the project dates have to have a deadline": "u=$0|9MJLO^"},
            member_id=var_0,
        )


def test_725():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    var_8 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_8.update_task_status(
            task_id=832, new_status="name:To Do:the subtask ID is invalid:name"
        )


def test_726():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = task_.Task()
    var_2 = task_.Task()
    var_2.detect_overdue_tasks()
    task_.Task()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_1.search_tasks(priority=var_16, assigned_member=var_16)


def test_727():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = task_.Task(projects=1444.02)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_7.create_subtask(parent_task_id=None, name=(), description=var_5)


def test_728():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_19 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_19.detect_overdue_tasks()
    task_.Task(projects=var_19)
    task_.Task(tasks=None, team_members=None)
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(projects=False)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    var_31 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_31.detect_overdue_tasks()
    var_31.detect_overdue_tasks()
    task_.Task(tasks=var_31)
    var_35 = task_.Task()
    var_36 = var_35.detect_overdue_tasks()
    task_.Task(team_members=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_41 = task_.Task(projects=var_36)
    var_42 = list
    task_.Task(tasks=var_42)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_41.assign_task(task_id=var_24, member_id=255.55)


def test_729():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4 = var_3.detect_overdue_tasks()
    task_.Task(projects="S<1}bEYj")
    var_6 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_6)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_9 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=None,
            name=var_12,
            description=var_9,
            priority=True,
            deadline=var_4,
            estimated_hours=var_1,
            required_skills=-1129.98,
            dependencies=1,
        )


def test_730():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task()
    var_3 = var_2.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    task_.Task(projects=1444.02)
    task_.Task()
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(projects=[])
    task_.Task()
    var_25 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_25)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_9.create_task(
            project_id=var_13,
            name=set(),
            description=var_22,
            priority=-1,
            deadline=False,
            estimated_hours=var_22,
            required_skills=-2036,
            dependencies=var_3,
        )


def test_731():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_2, member_id=var_0)


def test_732():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=1749)
    var_1.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_14)
    with pytest.raises(ValueError):
        var_8.update_task_status(task_id=var_1, new_status=var_5)


def test_733():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_22 = task_.Task(projects=False)
    var_24 = task_.Task()
    var_25 = var_24.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_25)
    var_31 = list
    task_.Task(tasks=var_31)
    with pytest.raises(ValueError):
        var_22.assign_task(task_id=var_24, member_id=var_31)


def test_734():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_6 = task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    var_10 = abs
    with pytest.raises(ValueError):
        var_1.update_subtask(parent_task_id=var_6, subtask_id=var_10)


def test_735():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()
    var_8 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    var_14 = task_.Task(team_members=var_13)
    var_15 = bool
    task_.Task(tasks=var_8, projects=var_15)
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(team_members=var_17)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(projects=[])
    var_33 = task_.Task()
    var_34 = var_33.detect_overdue_tasks()
    task_.Task(team_members=var_34)
    task_.Task()
    var_38 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_34)
    var_40 = list
    task_.Task(tasks=var_40)
    task_.Task()
    task_.Task()
    var_44 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_44)
    var_47 = lambda *args, **kwargs: []
    task_.Task(tasks=var_47)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_52 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_52)
    with pytest.raises(ValueError):
        var_38.search_tasks(priority=(), assigned_member="$3$5", descending=var_14)


def test_736():
    var_0 = task_.Task(projects=complex(369.0, -2839.4))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (369 - 2839.4j)
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=False, member_id=2842.39)


def test_737():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    var_16 = task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_16.create_subtask(parent_task_id=None, name=var_2, description=var_3)


def test_738():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = set
    with pytest.raises(ValueError):
        var_3.assign_task(task_id=var_0, member_id=var_11)


def test_739():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = lambda *args, **kwargs: []
    var_4 = task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = task_.Task(tasks=None, team_members=None)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    var_13 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_13.search_tasks(status=var_8, sort_by=var_4, descending=var_10)


def test_740():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    task_.Task(projects=False)
    var_10 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    var_5.detect_overdue_tasks()


def test_741():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    var_6 = task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    task_.Task(projects="S<1}bEYj")
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_6.update_task_status(task_id=var_7, new_status=1000)


def test_742():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=var_0,
            name=complex(3146.463, -250.086),
            description=True,
            priority=b"0?\xdc",
            deadline=complex(1262.82639, -3353.535),
            estimated_hours=var_2,
            required_skills=var_2,
            dependencies={},
        )


def test_743():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_13 = task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    var_18 = task_.Task(projects=False)
    var_19 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_18)
    var_22 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_26 = task_.Task()
    var_27 = var_26.detect_overdue_tasks()
    task_.Task(team_members=var_27)
    var_29 = bool
    task_.Task(tasks=var_22, projects=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=1444.02)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_38 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_38.detect_overdue_tasks()
    task_.Task(team_members=var_38)
    with pytest.raises(ValueError):
        var_19.create_task(
            project_id=var_13,
            name=(False, -3114.63, -3644.94),
            description=485,
            priority=var_38,
            deadline=[],
            estimated_hours=var_0,
            required_skills=b"\xb9\x8e\x1d\x8e\x95z\xf4\x834S1c\x8e\xa1'S\x8f\xec",
            dependencies=var_29,
        )


def test_744():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    var_12 = task_.Task(team_members=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_11)
    var_17 = list
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_24 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_24.detect_overdue_tasks()
    task_.Task(projects=var_24)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_33 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_33.detect_overdue_tasks()
    task_.Task(projects=var_33)
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_43 = task_.Task()
    var_44 = var_43.detect_overdue_tasks()
    task_.Task(team_members=var_44)
    with pytest.raises(ValueError):
        var_12.update_subtask(parent_task_id=var_10, subtask_id=var_17)


def test_745():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    var_7 = task_.Task()
    var_8 = object
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_7, new_status=var_8)


def test_746():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    task_.Task()
    task_.Task(projects=False)
    var_12 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_12)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    var_19 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_27 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_27)
    task_.Task()
    task_.Task(projects=False)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    var_34 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34.detect_overdue_tasks()
    var_34.detect_overdue_tasks()
    task_.Task(tasks=var_34)
    with pytest.raises(ValueError):
        var_19.search_tasks(sort_by=var_31)


def test_747():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_18 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_18)
    with pytest.raises(ValueError):
        var_5.update_task_status(task_id=1316.34, new_status="~")


def test_748():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.team_members == []
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    var_8 = task_.Task()
    var_8.detect_overdue_tasks()
    task_.Task(projects=[])
    var_11 = task_.Task(projects="S<1}bEYj")
    with pytest.raises(ValueError):
        var_8.search_tasks(
            keyword=True,
            status=var_11,
            assigned_member=1123.36,
            deadline=b"!=P\xb1\x02x\xec\xf8\x1d8\xbe\xdc\xbe-<\xfa",
            sort_by=var_0,
        )


def test_749():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    var_8 = bool
    task_.Task(tasks=var_1, projects=var_8)
    task_.Task(projects=1444.02)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    var_22 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_22)
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_22, name=var_22, description=var_22)


def test_750():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_1)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_22 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_22)
    var_24 = task_.Task()
    var_25 = var_24.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_25)
    var_31 = list
    task_.Task(tasks=var_31)
    task_.Task()
    var_34 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_34)
    with pytest.raises(ValueError):
        var_2.search_tasks(deadline=complex(1972.68515, 2450.3))


def test_751():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task()
    var_12.detect_overdue_tasks()
    var_14 = task_.Task()
    var_16 = repr
    with pytest.raises(ValueError):
        var_14.create_subtask(
            parent_task_id=-2741.9, name=var_16, description="3;5%IM>>[<Z3"
        )


def test_752():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_1)
    task_.Task()
    var_4 = task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8.detect_overdue_tasks()
    var_8.detect_overdue_tasks()
    task_.Task(tasks=var_8)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_4.assign_task(task_id="Z9Y", member_id=var_5)


def test_753():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    task_.Task()
    var_6 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_8 = task_.Task(projects=var_6)
    task_.Task()
    with pytest.raises(ValueError):
        var_8.update_task_status(task_id=-635.8, new_status=var_8)


def test_754():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.team_members == []
    var_3 = task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    var_7.detect_overdue_tasks()
    var_10 = task_.Task(tasks=var_7)
    with pytest.raises(ValueError):
        var_3.update_task_status(task_id=var_10, new_status=-149.25)


def test_755():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    task_.Task()
    task_.Task(projects=1444.02)
    var_13 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    var_20 = bool
    task_.Task(tasks=var_13, projects=var_20)
    var_22 = task_.Task(tasks=None, team_members=None)
    var_24 = lambda *args, **kwargs: []
    task_.Task(tasks=var_24)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_31 = task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(projects=1749)
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    var_41 = lambda *args, **kwargs: []
    task_.Task(tasks=var_41)
    task_.Task()
    with pytest.raises(ValueError):
        var_31.update_task_status(task_id=var_22, new_status=var_41)


def test_756():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    with pytest.raises(ValueError):
        var_2.update_task_status(task_id=var_1, new_status=var_0)


def test_757():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = task_.Task()
    var_7 = task_.Task(projects=False)
    var_8 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    var_6.detect_overdue_tasks()
    var_11 = task_.Task(tasks=None, team_members=None)
    var_11.detect_overdue_tasks()
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18 = var_11.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_26)
    with pytest.raises(ValueError):
        var_2.create_task(
            project_id=var_18,
            name=b"\xddb:\x13\x0e7\x06&\xf3\x84\x04-JMhm\x88\xd0",
            description=b"IxI\xbcBnC0z\x11\xef",
            priority=['h\tjc)>3wEC;2"', "9[Z5En9q:N0G!O$"],
            deadline=var_8,
            estimated_hours=None,
            required_skills=var_6,
            dependencies=var_21,
        )


def test_758():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=var_1)
    with pytest.raises(ValueError):
        var_0.search_tasks(keyword=var_2, sort_by=907.31)


def test_759():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=var_5)
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_23)
    task_.Task()
    var_27 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_27)
    with pytest.raises(ValueError):
        var_7.create_subtask(parent_task_id=var_0, name=var_9, description="name")


def test_760():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task()
    var_11 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_18 = bool
    task_.Task(tasks=var_11, projects=var_18)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_0.search_tasks(descending=var_6)


def test_761():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    var_4 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_4)
    var_7 = task_.Task()
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_8)
    var_14 = bytes
    with pytest.raises(ValueError):
        var_7.update_subtask(parent_task_id=var_4, subtask_id=var_14)


def test_762():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    task_.Task()
    var_6 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_6)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    var_14 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_14)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=1444.02)
    with pytest.raises(ValueError):
        var_6.search_tasks(status=None, descending=complex(-3055.4396001, 110.8))


def test_763():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    var_9 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    var_16 = bool
    task_.Task(tasks=var_9, projects=var_16)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    var_21 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_26 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27 = var_26.detect_overdue_tasks()
    task_.Task(team_members=var_26)
    task_.Task()
    task_.Task(projects=False)
    var_31 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_31)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_21.update_subtask(
            parent_task_id=4143.64, subtask_id=var_27, description=var_4, status=None
        )


def test_764():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    var_7 = task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_7.update_task_status(task_id=var_2, new_status=var_2)


def test_765():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task(projects=[])
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    with pytest.raises(ValueError):
        var_1.search_tasks(keyword=var_1, assigned_member=[], descending=None)


def test_766():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(team_members=var_5)
    task_.Task()
    var_9 = task_.Task(projects=False)
    var_10 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_10)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    var_15 = task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_23)
    task_.Task()
    var_27 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_27)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    var_34 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_35 = var_34.detect_overdue_tasks()
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_15.create_subtask(parent_task_id=var_35, name=var_9, description=var_7)


def test_767():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task(projects="S<1}bEYj")
    assert var_2.team_members == []
    var_3 = task_.Task(projects=1444.02)
    var_4 = var_3.detect_overdue_tasks()
    task_.Task()
    var_6 = task_.Task(projects=False)
    var_7 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_6)
    task_.Task()
    var_11 = task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_12)
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_15)
    var_21 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_25 = task_.Task()
    var_26 = var_25.detect_overdue_tasks()
    task_.Task(team_members=var_26)
    var_28 = bool
    task_.Task(tasks=var_21, projects=var_28)
    with pytest.raises(ValueError):
        var_11.create_task(
            project_id=var_4,
            name=-1988.35,
            description=var_12,
            priority=var_7,
            deadline=-1672,
            estimated_hours=set(),
            required_skills=var_6,
            dependencies=var_14,
        )


def test_768():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    var_5 = task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    var_11 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    with pytest.raises(ValueError):
        var_11.create_task(
            project_id=var_3,
            name=var_5,
            description=var_2,
            priority=var_15,
            deadline=var_9,
            estimated_hours=var_5,
            required_skills=var_4,
            dependencies=1311,
        )


def test_769():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_19 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_23, team_members=var_19)
    var_25 = task_.Task(projects="S<1}bEYj")
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    with pytest.raises(ValueError):
        var_25.update_task_status(task_id=var_23, new_status=["{"])


def test_770():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=1444.02)
    var_11 = task_.Task()
    var_12 = var_11.detect_overdue_tasks()
    task_.Task(team_members=var_12)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_19 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_19.detect_overdue_tasks()
    task_.Task(projects=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_27 = task_.Task()
    var_28 = var_27.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_36 = lambda *args, **kwargs: []
    task_.Task(tasks=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))


def test_771():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = bool
    with pytest.raises(ValueError):
        var_1.update_subtask(
            parent_task_id=b"n\xbf",
            subtask_id={"\x0bEih8)%|Ic<f:3", False, -255},
            name=var_2,
            status=var_2,
        )


def test_772():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_15 = task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_16 = task_.Task()
    var_17 = var_16.detect_overdue_tasks()
    task_.Task(team_members=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_17)
    var_23 = list
    task_.Task(tasks=var_23)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    var_27 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_31 = task_.Task()
    var_32 = var_31.detect_overdue_tasks()
    task_.Task(team_members=var_32)
    var_34 = bool
    task_.Task(tasks=var_27, projects=var_34)
    var_36 = task_.Task()
    var_37 = var_36.detect_overdue_tasks()
    task_.Task(team_members=var_37)
    with pytest.raises(ValueError):
        var_15.create_subtask(
            parent_task_id={327, "name", ""},
            name=var_25,
            description="priority,deadline",
        )


def test_773():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_8)
    var_10 = lambda *args, **kwargs: []
    var_11 = task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects="S<1}bEYj")
    task_.Task(tasks=None, team_members=None)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_35 = task_.Task()
    var_36 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_36.detect_overdue_tasks()
    task_.Task(projects=var_36)
    with pytest.raises(ValueError):
        var_35.update_task_status(
            task_id=var_11,
            new_status="Project name must contain 3 to 100 characters. name",
        )


def test_774():
    var_0 = task_.Task(team_members=5379.93)
    assert var_0.tasks == []
    assert var_0.team_members == pytest.approx(5379.93, abs=0.01, rel=0.01)
    assert var_0.projects == []
    var_1 = dict
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id=var_0, subtask_id=var_0, name=None, description=var_1
        )


def test_775():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.assign_task(
            task_id={
                "Project has associated tasks": True,
                "priority": -3200,
                "The end date can't be before the start date": 1230.94,
            },
            member_id=var_0,
        )


def test_776():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_11)
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    var_19 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_19.search_tasks(keyword=(), priority=True)


def test_777():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    var_7 = task_.Task(projects=var_5)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_18)
    task_.Task()
    task_.Task(projects=False)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    var_38 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_38.detect_overdue_tasks()
    var_38.detect_overdue_tasks()
    task_.Task(tasks=var_38)
    var_42 = lambda *args, **kwargs: []
    task_.Task(tasks=var_42)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    var_49 = lambda *args, **kwargs: []
    task_.Task(tasks=var_49)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_54 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_54)
    var_57 = lambda *args, **kwargs: []
    task_.Task(tasks=var_57)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_64 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_64)
    with pytest.raises(ValueError):
        var_7.search_tasks(
            keyword=[False, "1X"], priority=var_38, assigned_member=None, deadline=var_2
        )


def test_778():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    var_12 = task_.Task(projects=1749)
    var_13 = var_12.detect_overdue_tasks()
    var_14 = task_.Task()
    var_15 = task_.Task()
    task_.Task(projects=False)
    var_18 = task_.Task()
    var_19 = var_18.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    var_21 = bool
    task_.Task(tasks=var_14, projects=var_21)
    var_23 = task_.Task()
    task_.Task(projects=False)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    task_.Task()
    var_28 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28.detect_overdue_tasks()
    var_28.detect_overdue_tasks()
    task_.Task(tasks=var_28)
    task_.Task(tasks=None, team_members=None)
    var_34 = lambda *args, **kwargs: []
    task_.Task(tasks=var_34)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_15.assign_task(task_id=var_13, member_id=var_23)


def test_779():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(team_members=var_8)
    task_.Task()
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_39 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_39.detect_overdue_tasks()
    task_.Task(projects=var_39)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_47 = task_.Task()
    var_48 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_48.detect_overdue_tasks()
    task_.Task(projects=var_48)
    var_51 = task_.Task()
    var_52 = var_51.detect_overdue_tasks()
    task_.Task(team_members=var_52)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_52)
    var_58 = list
    task_.Task(tasks=var_58)
    with pytest.raises(ValueError):
        var_47.create_subtask(
            parent_task_id={}, name={"e+qI'Df<S", -3079, "'"}, description=False
        )


def test_780():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2.detect_overdue_tasks()
    task_.Task(projects="S<1}bEYj")
    task_.Task(projects=1444.02)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    task_.Task(tasks=None, team_members=None)
    var_22 = lambda *args, **kwargs: []
    var_23 = task_.Task(tasks=var_22)
    task_.Task()
    var_25 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_23.update_task_status(
            task_id=complex(-140.030559, 1257.6231), new_status=var_25
        )


def test_781():
    var_0 = task_.Task(team_members={})
    assert var_0.tasks == []
    assert var_0.team_members == {}
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: True
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_1, member_id=-1248.96)


def test_782():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_9 = lambda *args, **kwargs: []
    var_10 = task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12.detect_overdue_tasks()
    var_12.detect_overdue_tasks()
    var_15 = task_.Task(tasks=var_12)
    with pytest.raises(ValueError):
        var_10.update_subtask(parent_task_id="f;", subtask_id=var_15)


@pytest.mark.xfail(strict=True)
def test_783():
    var_0 = task_.Task(
        tasks=b"\x1b\xf9nH", team_members=["Project name has to be in a text format"]
    )
    assert var_0.tasks == b"\x1b\xf9nH"
    assert var_0.team_members == ["Project name has to be in a text format"]
    assert var_0.projects == []
    var_0.detect_overdue_tasks()


def test_784():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_8 = task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task()
    var_14 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_14)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    var_21 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_21.update_subtask(
            parent_task_id=var_4, subtask_id=var_8, name=(True,), status=None
        )


def test_785():
    var_0 = task_.Task(projects=1749)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == 1749
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    var_5 = task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    var_7.detect_overdue_tasks()
    task_.Task(tasks=var_7)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_13 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    var_20 = bool
    task_.Task(tasks=var_13, projects=var_20)
    var_22 = task_.Task()
    var_23 = var_22.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    task_.Task()
    var_27 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_23)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_27.search_tasks(keyword=var_20, assigned_member=var_5, deadline=var_5)


def test_786():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_14, team_members=var_10)
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    var_23 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_26)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_34 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_34)
    var_38 = lambda *args, **kwargs: []
    task_.Task(tasks=var_38)
    task_.Task()
    var_41 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_41.detect_overdue_tasks()
    task_.Task(team_members=var_41)
    task_.Task()
    task_.Task(projects=False)
    var_46 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_46)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_23.update_task_status(task_id=[], new_status=None)


def test_787():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    var_4 = task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    var_23 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23.detect_overdue_tasks()
    var_23.detect_overdue_tasks()
    task_.Task(tasks=var_23)
    with pytest.raises(ValueError):
        var_4.update_task_status(task_id=var_13, new_status={False, True, False})


def test_788():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=1444.02)
    var_1.detect_overdue_tasks()
    task_.Task()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_1.search_tasks(priority="'.", sort_by=-1761.22)


def test_789():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_15 = task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_15.search_tasks(priority=var_5)


def test_790():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_2)
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_0, member_id=[])


def test_791():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    task_.Task()
    var_2 = task_.Task(projects=False)
    var_3 = lambda *args, **kwargs: []
    var_4 = task_.Task(tasks=var_3)
    task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_2.update_subtask(parent_task_id=var_4, subtask_id="5dD3lqFt")


def test_792():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_19 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    var_23 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_23)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_30 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_30.detect_overdue_tasks()
    task_.Task(projects=var_30)
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=1749)
    task_.Task(projects=1444.02)
    task_.Task()
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_0, member_id=var_11)


def test_793():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = task_.Task(tasks=None, team_members=None)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    var_21 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25 = var_21.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_7.update_subtask(
            parent_task_id=var_25, subtask_id=complex(-3202.2649, 3112.146), name=var_19
        )


def test_794():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()
    task_.Task()
    var_9 = task_.Task(projects=False)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    var_13 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13.detect_overdue_tasks()
    var_13.detect_overdue_tasks()
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_19)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    var_24 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    var_32 = task_.Task()
    var_33 = var_32.detect_overdue_tasks()
    task_.Task(team_members=var_33)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_33)
    with pytest.raises(ValueError):
        var_9.create_subtask(
            parent_task_id=None,
            name=var_24,
            description={
                "the date must be in this format: dd/mm/yyyy": 2504.19,
                "Project name has to be in a text format": -786,
                "the description has to be between 1 to 500 characters": -309,
            },
        )


def test_795():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task(projects="S<1}bEYj")
    assert var_2.team_members == []
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    var_10 = task_.Task()
    var_10.detect_overdue_tasks()
    task_.Task(projects=[])
    task_.Task()
    var_14 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_14)
    var_18 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_22 = task_.Task()
    var_23 = var_22.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    var_25 = bool
    task_.Task(tasks=var_18, projects=var_25)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=complex(1683.0, 1987.52784))
    task_.Task(projects=1749)
    var_35 = task_.Task()
    var_36 = var_35.detect_overdue_tasks()
    task_.Task(team_members=var_36)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_36)
    var_42 = list
    task_.Task(tasks=var_42)
    with pytest.raises(ValueError):
        var_14.create_task(
            project_id={},
            name=var_10,
            description=set(),
            priority=var_0,
            deadline=var_35,
            estimated_hours=var_5,
            required_skills=b'\xadX_c\xca"\x9fW#\x15\x96O',
            dependencies=619.97,
        )


def test_796():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(projects=False)
    var_8 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_11 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    var_12 = task_.Task(tasks=var_11, team_members=var_7)
    var_13 = task_.Task(projects=1749)
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    task_.Task()
    task_.Task(projects=False)
    var_20 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_20)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_30 = task_.Task()
    var_31 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_31.detect_overdue_tasks()
    task_.Task(projects=var_31)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_36 = task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_30.create_task(
            project_id=-486.79,
            name=var_13,
            description=complex(3241.0, -3541.7934),
            priority=var_36,
            deadline=var_15,
            estimated_hours=var_8,
            required_skills=complex(1776.44, -3734.607443),
            dependencies=var_12,
        )


def test_797():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_3.search_tasks(keyword=var_0, status=var_0)


def test_798():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_7 = task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9 = var_8.detect_overdue_tasks()
    task_.Task(projects=var_8)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_7.update_task_status(task_id=var_9, new_status=b"EH")


def test_799():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=1444.02)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_9)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_28.update_task_status(task_id=var_14, new_status=complex(2689.0, 3097.353))


def test_800():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    var_3 = lambda *args, **kwargs: []
    var_4 = task_.Task(tasks=var_3)
    task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = var_6.detect_overdue_tasks()
    var_9 = task_.Task()
    task_.Task(projects=False)
    var_11 = var_9.detect_overdue_tasks()
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    task_.Task(team_members=var_13)
    task_.Task(projects="S<1}bEYj")
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_4.assign_task(task_id=var_8, member_id=var_11)


def test_801():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_2 = var_1.detect_overdue_tasks()
    var_3 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_6 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = float
    with pytest.raises(ValueError):
        var_5.create_task(
            project_id=var_6,
            name=var_7,
            description=var_5,
            priority=False,
            deadline=0,
            estimated_hours=var_2,
            required_skills=var_7,
            dependencies=var_3,
        )


def test_802():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_15 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_15)
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_21.update_subtask(
            parent_task_id=var_4,
            subtask_id=[
                "priority Project name must be text. Project has associated tasks name"
            ],
            name=var_5,
            status=(
                False,
                "deadline.name.name",
                "dates have to be in a dd/mm/yyyy format",
            ),
        )


def test_803():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_2 = var_1.detect_overdue_tasks()
    task_.Task()
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(projects=var_15)
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    task_.Task()
    task_.Task(projects=False)
    var_23 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_23)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_26 = task_.Task()
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34 = task_.Task()
    var_35 = var_34.detect_overdue_tasks()
    task_.Task(team_members=var_35)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_35)
    var_41 = list
    var_42 = task_.Task(tasks=var_41)
    with pytest.raises(ValueError):
        var_42.search_tasks(deadline=var_7, sort_by=var_2, descending=var_26)


def test_804():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.search_tasks(status=var_0)


@pytest.mark.xfail(strict=True)
def test_805():
    var_0 = task_.Task(team_members=complex(1683.0, 1987.52784))
    assert var_0.tasks == []
    assert var_0.team_members == (1683 + 1987.52784j)
    assert var_0.projects == []
    var_1 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_1.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_4 = bytes
    var_5 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_4)
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_7)
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_13)
    var_15 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_19 = task_.Task()
    var_20 = var_19.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    var_22 = bool
    task_.Task(tasks=var_15, projects=var_22)
    var_24 = task_.Task()
    var_25 = var_24.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    task_.Task(tasks=None, team_members=None)
    var_5.search_tasks()


def test_806():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_9 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_12)
    task_.Task(projects=1749)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_21)
    var_24 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_26 = task_.Task()
    task_.Task(projects=False)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(projects=[])
    var_33 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_37 = task_.Task()
    var_38 = var_37.detect_overdue_tasks()
    task_.Task(team_members=var_38)
    var_40 = bool
    task_.Task(tasks=var_33, projects=var_40)
    with pytest.raises(ValueError):
        var_9.create_task(
            project_id=var_2,
            name=-1013,
            description=var_40,
            priority=var_24,
            deadline=True,
            estimated_hours=var_26,
            required_skills=b"\xaa\xc8\xc0i\xd5\x8c`\xcch",
            dependencies=var_16,
        )


def test_807():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    var_8 = task_.Task(tasks=var_0, projects=var_7)
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_12 = task_.Task(projects=var_10)
    task_.Task(team_members=complex(1683.0, 1987.52784))
    with pytest.raises(ValueError):
        var_4.create_task(
            project_id=var_7,
            name=var_8,
            description=set(),
            priority=var_8,
            deadline=set(),
            estimated_hours=set(),
            required_skills=var_12,
            dependencies=-579.07,
        )


def test_808():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_4)
    var_7 = task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    var_14 = task_.Task(projects=var_12)
    var_15 = task_.Task()
    with pytest.raises(ValueError):
        var_14.create_task(
            project_id=var_7,
            name=var_12,
            description=var_0,
            priority=var_15,
            deadline=None,
            estimated_hours=var_1,
            required_skills=-2559.28,
            dependencies=var_7,
        )


def test_809():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    var_14 = task_.Task(team_members=var_12)
    task_.Task()
    task_.Task(projects=False)
    var_17 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_17)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_24 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_24)
    with pytest.raises(ValueError):
        var_14.update_task_status(
            task_id=complex(3086.5208, -350.6085347), new_status=[]
        )


def test_810():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects="S<1}bEYj")


def test_811():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2 = task_.Task(projects=1444.02)
    var_3 = var_2.detect_overdue_tasks()
    task_.Task()
    with pytest.raises(ValueError):
        var_0.create_task(
            project_id=(),
            name=[],
            description="priority,priority",
            priority=var_3,
            deadline=var_3,
            estimated_hours=b"=X\xe8sQ\xadZ",
            required_skills=False,
            dependencies=None,
        )


def test_812():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.team_members == []
    var_3 = var_2.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_3)
    var_9 = task_.Task(projects="S<1}bEYj")
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    var_16 = task_.Task(team_members=var_15)
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_9.create_task(
            project_id={
                "description": 84,
                "the deadline has to be in a dd/mm/yyyy format": False,
                "available_hours": 3,
            },
            name=False,
            description=-1347.56,
            priority=var_16,
            deadline=var_2,
            estimated_hours=var_2,
            required_skills=(),
            dependencies=var_19,
        )


def test_813():
    var_0 = task_.Task(team_members=complex(1683.0, 1987.52784))
    assert var_0.tasks == []
    assert var_0.team_members == (1683 + 1987.52784j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = task_.Task()
    task_.Task(team_members=var_9)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_10.create_subtask(
            parent_task_id=var_23, name=b"A\x07\x05HA\xa0", description=-1
        )


def test_814():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_6)
    var_8 = task_.Task()
    var_9 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_9)
    var_12 = var_8.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_21)
    task_.Task()
    task_.Task()
    task_.Task()
    var_28 = task_.Task()
    var_29 = var_28.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()
    var_33 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_29)
    var_35 = list
    task_.Task(tasks=var_35)
    var_37 = lambda *args, **kwargs: []
    task_.Task(tasks=var_37)
    task_.Task()
    with pytest.raises(ValueError):
        var_33.create_subtask(
            parent_task_id=var_6, name=var_12, description={-332.21, -4596, False}
        )


def test_815():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    with pytest.raises(ValueError):
        var_0.update_task_status(
            task_id="Project name already exists-deadline", new_status=None
        )


def test_816():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    var_8 = bool
    task_.Task(tasks=var_1, projects=var_8)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_15 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_15)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_25 = task_.Task(projects=False)
    var_26 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_25)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_29 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    var_30 = task_.Task(tasks=var_29, team_members=var_25)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_30.update_task_status(task_id=None, new_status=var_26)


def test_817():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_10)
    task_.Task(team_members=complex(1683.0, 1987.52784))
    task_.Task()
    task_.Task(projects=False)
    var_19 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_26 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_26.detect_overdue_tasks()
    task_.Task(projects=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    task_.Task(projects=1444.02)
    with pytest.raises(ValueError):
        var_14.update_subtask(
            parent_task_id=b"\xaa@\x9b\xdao\xc4\xc7\xa0B",
            subtask_id=var_9,
            name=var_19,
            description=-1,
        )


def test_818():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_0, member_id=var_1)


def test_819():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    task_.Task()
    var_3 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_3)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_7, team_members=var_3)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(projects=[])
    var_18 = task_.Task()
    var_19 = task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_27 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27.detect_overdue_tasks()
    task_.Task(projects=var_27)
    task_.Task()
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_42 = lambda *args, **kwargs: []
    task_.Task(tasks=var_42)
    task_.Task()
    var_45 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_45.detect_overdue_tasks()
    var_45.detect_overdue_tasks()
    task_.Task(tasks=var_45)
    var_49 = lambda *args, **kwargs: []
    task_.Task(tasks=var_49)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_19.update_subtask(parent_task_id=var_18, subtask_id=var_7, description=[])


def test_820():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects="S<1}bEYj")
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    var_7 = task_.Task(tasks=None, team_members=None)
    var_8 = var_7.detect_overdue_tasks()
    var_9 = lambda *args, **kwargs: []
    var_10 = task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_10.create_subtask(
            parent_task_id=-1, name=var_8, description=complex(2137.715, 1056.3)
        )


def test_821():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    var_8 = task_.Task()
    task_.Task(projects=[])
    var_11 = task_.Task()
    task_.Task(projects=1749)
    var_14 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_18 = task_.Task()
    var_19 = var_18.detect_overdue_tasks()
    var_20 = task_.Task(team_members=var_19)
    var_21 = bool
    task_.Task(tasks=var_14, projects=var_21)
    with pytest.raises(ValueError):
        var_8.create_task(
            project_id=var_11,
            name=(),
            description=complex(1446.8591, 471.9113411),
            priority=2810,
            deadline=-966.57,
            estimated_hours=complex(-1542.449455, -1236.738),
            required_skills=-2290.14,
            dependencies=var_20,
        )


def test_822():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(projects=[])
    with pytest.raises(ValueError):
        var_12.assign_task(
            task_id={
                "the project dates have to have a deadline": 133,
                "Invalid project ID": "priority",
                "the date is in a wrong format": 1859,
            },
            member_id=var_7,
        )


def test_823():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_2)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = task_.Task()
    var_6 = var_5.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_6)
    var_12 = list
    task_.Task(tasks=var_12)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    task_.Task()
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    var_32 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32.detect_overdue_tasks()
    var_32.detect_overdue_tasks()
    task_.Task(tasks=var_32)
    task_.Task()
    var_37 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_37)
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id="$@~sxB", new_status="Archivedpriority")


def test_824():
    var_0 = list
    var_1 = task_.Task(tasks=var_0, projects=var_0)
    assert var_1.team_members == []
    var_2 = lambda *args, **kwargs: 1171
    var_3 = bytes
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=var_0,
            name=(':mj;x_}\\"-0', "_]7\thR8}]f\x0bC|:M"),
            description=var_2,
            priority=var_0,
            deadline=set(),
            estimated_hours=var_3,
            required_skills=272.87,
            dependencies=var_3,
        )


def test_825():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = task_.Task(tasks=None, team_members=None)
    var_2 = var_1.detect_overdue_tasks()
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = var_1.detect_overdue_tasks()
    var_9 = task_.Task(projects=1444.02)
    task_.Task()
    task_.Task(team_members=complex(1683.0, 1987.52784))
    task_.Task(projects=1444.02)
    var_15 = task_.Task(projects=1749)
    var_16 = var_15.detect_overdue_tasks()
    task_.Task()
    var_18 = task_.Task(projects=False)
    var_19 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_18)
    with pytest.raises(ValueError):
        var_19.create_task(
            project_id=var_8,
            name=var_3,
            description=var_16,
            priority=var_8,
            deadline="Project name has to be in a text format-name",
            estimated_hours=set(),
            required_skills=var_9,
            dependencies=var_2,
        )


def test_826():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(projects=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    var_18 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_18)
    with pytest.raises(ValueError):
        var_1.update_task_status(task_id=var_2, new_status=var_2)


def test_827():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=False)
    var_5 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_19 = task_.Task(team_members=var_17)
    task_.Task()
    var_21 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_21)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_25 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_25, team_members=var_21)
    task_.Task()
    var_28 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_28)
    var_32 = lambda *args, **kwargs: []
    task_.Task(tasks=var_32)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_43 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_46 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_46.detect_overdue_tasks()
    task_.Task(projects=var_46)
    var_49 = lambda *args, **kwargs: []
    task_.Task(tasks=var_49)
    with pytest.raises(ValueError):
        var_17.update_task_status(task_id=var_43, new_status=var_19)


def test_828():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_5)
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(team_members=var_9)
    task_.Task()
    var_13 = task_.Task(projects=False)
    var_14 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_14)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    var_28 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    with pytest.raises(ValueError):
        var_13.search_tasks(status=var_4, deadline=var_2)


def test_829():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    var_3 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_3.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    var_6 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = task_.Task()
    var_8 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_8)
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    var_15 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_15.detect_overdue_tasks()
    var_15.detect_overdue_tasks()
    task_.Task(tasks=var_15)
    var_19 = task_.Task()
    var_20 = var_19.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_20)
    var_26 = list
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(projects=False)
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_6.assign_task(task_id=b"'\x1f\x01\xe4\x92+\x9d", member_id=var_7)


def test_830():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(tasks=None, team_members=None)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_23 = task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=False)
    var_29 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_29)
    var_31 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_31)
    with pytest.raises(ValueError):
        var_23.create_subtask(
            parent_task_id=var_31, name={False, True, True}, description=var_31
        )


def test_831():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    var_2 = var_1.detect_overdue_tasks()
    var_3 = task_.Task(team_members=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_2)
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    var_10 = task_.Task(team_members=var_8)
    task_.Task()
    task_.Task(projects=False)
    var_13 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_13)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_17 = repr
    with pytest.raises(ValueError):
        var_10.create_task(
            project_id=var_13,
            name=var_17,
            description=complex(1471.09208, 2623.1),
            priority=b"\x84\xe2\xaa\xcb\x08\xbd\xfa\xb0\xbf\xcd\xd3&",
            deadline=var_3,
            estimated_hours={687.84, "^;Ce~#pd&V_rrJz&avt", "skills"},
            required_skills="priority",
            dependencies=None,
        )


def test_832():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.team_members == []
    var_3 = task_.Task()
    var_4 = var_3.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11.detect_overdue_tasks()
    var_11.detect_overdue_tasks()
    task_.Task(tasks=var_11)
    task_.Task()
    var_16 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_16)
    with pytest.raises(ValueError):
        var_1.search_tasks(status=False, deadline=var_4)


def test_833():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_11.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    task_.Task()
    task_.Task(projects=False)
    var_16 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_16)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    var_21 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_21)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_25 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_25, team_members=var_21)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_6.update_subtask(
            parent_task_id=complex(-554.0868, -1104.269609),
            subtask_id=var_4,
            name={"deadline priority deadline name"},
            description=1,
        )


def test_834():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    var_18 = task_.Task()
    var_19 = var_18.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    task_.Task()
    var_23 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_24 = task_.Task(projects=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    var_28 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    var_31 = dict
    with pytest.raises(ValueError):
        var_24.create_task(
            project_id=var_28,
            name=var_31,
            description=var_14,
            priority=True,
            deadline=var_3,
            estimated_hours=False,
            required_skills=var_23,
            dependencies="available_hours",
        )


def test_835():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_2)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    var_10 = task_.Task()
    var_11 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_13)
    task_.Task()
    var_17 = lambda *args, **kwargs: []
    task_.Task(tasks=var_17)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    var_31 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_31.detect_overdue_tasks()
    var_31.detect_overdue_tasks()
    var_34 = task_.Task(tasks=var_31)
    task_.Task(projects="S<1}bEYj")
    with pytest.raises(ValueError):
        var_11.update_subtask(parent_task_id=var_8, subtask_id=var_10, status=var_34)


def test_836():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task()
    var_5 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    var_17 = task_.Task()
    var_18 = var_17.detect_overdue_tasks()
    task_.Task(team_members=var_18)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    var_22 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_34)
    task_.Task()
    task_.Task(projects=False)
    var_39 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_39)
    with pytest.raises(ValueError):
        var_22.search_tasks(status=var_5, deadline=var_22)


def test_837():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_5.create_subtask(
            parent_task_id=complex(659.56588, 1062.0), name=-826, description=var_2
        )


def test_838():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    var_3 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_3)
    var_7 = lambda *args, **kwargs: []
    task_.Task(tasks=var_7)
    task_.Task()
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    var_22 = task_.Task(team_members=var_21)
    var_23 = bool
    task_.Task(tasks=var_16, projects=var_23)
    with pytest.raises(ValueError):
        var_22.update_subtask(
            parent_task_id=var_10,
            subtask_id=("namethe deadline is after the end date",),
            status=var_23,
        )


def test_839():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = var_0.detect_overdue_tasks()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_4, new_status=var_5)


def test_840():
    var_0 = task_.Task(team_members=1085.61)
    assert var_0.tasks == []
    assert var_0.team_members == pytest.approx(1085.61, abs=0.01, rel=0.01)
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.create_subtask(
            parent_task_id=var_0, name={" AF{", 654, 2181.19}, description=var_0
        )


def test_841():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_16)
    var_22 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_26 = task_.Task()
    var_27 = var_26.detect_overdue_tasks()
    var_28 = task_.Task(team_members=var_27)
    var_29 = bool
    task_.Task(tasks=var_22, projects=var_29)
    task_.Task()
    var_33 = lambda *args, **kwargs: []
    task_.Task(tasks=var_33)
    task_.Task()
    with pytest.raises(ValueError):
        var_28.create_subtask(
            parent_task_id=var_27,
            name={-1, -601.19, True},
            description=[-1602, -339.25, -393],
        )


def test_842():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    var_8 = task_.Task(tasks=var_7)
    task_.Task()
    task_.Task()
    task_.Task()
    var_13 = task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_13.create_subtask(parent_task_id=True, name=True, description=var_8)


def test_843():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = task_.Task()
    var_4.detect_overdue_tasks()
    task_.Task()
    var_7 = lambda *args, **kwargs: []
    var_8 = task_.Task(tasks=var_7)
    var_9 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    var_18 = task_.Task()
    with pytest.raises(ValueError):
        var_9.update_subtask(parent_task_id=var_8, subtask_id=var_18, description=var_8)


def test_844():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    var_5 = task_.Task()
    task_.Task()
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_12 = task_.Task(projects=var_10)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    var_23 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25 = var_23.detect_overdue_tasks()
    var_27 = task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_5.create_subtask(parent_task_id=var_12, name=var_27, description=var_25)


def test_845():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    with pytest.raises(ValueError):
        var_2.update_subtask(
            parent_task_id=-2871,
            subtask_id=var_0,
            description=b'Ng\x95\xa3\x0b\xd9:+g\xd0t"\xbd\xff\xeb\x10\xee\xbe\xe6',
        )


def test_846():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_6 = task_.Task()
    task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(projects=var_8)
    var_11 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_16 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_16)
    var_19 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_19)
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_22)
    var_28 = list
    task_.Task(tasks=var_28)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_38 = task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_38.create_subtask(
            parent_task_id={"dependencies": True, "Invalid task priority.": -1579},
            name=var_11,
            description=var_6,
        )


def test_847():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = task_.Task()
    var_14 = var_13.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    var_16 = bool
    task_.Task(tasks=var_9, projects=var_16)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=1749)


def test_848():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    var_1.detect_overdue_tasks()
    var_4 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_4)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_8 = task_.Task(projects=1749)
    var_10 = task_.Task()
    with pytest.raises(ValueError):
        var_10.assign_task(task_id=set(), member_id=var_8)


def test_849():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.search_tasks(keyword=b"U\x16\x80C", priority=var_0)


def test_850():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=False)
    var_5 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    var_11 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_12 = task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    var_17 = task_.Task()
    var_18 = task_.Task()
    task_.Task(projects=False)
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    var_23 = task_.Task(team_members=var_22)
    var_24 = bool
    task_.Task(tasks=var_17, projects=var_24)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    with pytest.raises(ValueError):
        var_18.create_task(
            project_id=var_29,
            name=var_22,
            description=var_23,
            priority=var_12,
            deadline=var_24,
            estimated_hours=var_29,
            required_skills=complex(-1267.971, 1597.7804),
            dependencies=var_11,
        )


def test_851():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_18 = task_.Task(projects=False)
    var_19 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_18)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_22 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_22, team_members=var_18)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_27 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_27)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    with pytest.raises(ValueError):
        var_19.assign_task(task_id=var_30, member_id=var_30)


def test_852():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_1.update_task_status(task_id=3, new_status=var_1)


def test_853():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_5)
    var_8 = lambda *args, **kwargs: []
    var_9 = task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    with pytest.raises(ValueError):
        var_9.update_subtask(parent_task_id=var_0, subtask_id=set())


def test_854():
    var_0 = task_.Task(projects=1749)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == 1749
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    var_4 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9 = abs
    with pytest.raises(ValueError):
        var_4.search_tasks(keyword=var_3, assigned_member=var_2, sort_by=var_9)


def test_855():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=False)
    var_5 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: [">]4TBdXEOG"]
    var_12 = task_.Task(tasks=var_11)
    task_.Task(tasks=None, team_members=None)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=complex(1683.0, 1987.52784))
    var_22 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id={"Completed": -426.69, "Task name must be text.": True},
            subtask_id=var_12,
            name=var_22,
        )


def test_856():
    var_0 = task_.Task(projects=1749)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == 1749
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task()
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_13 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_13)
    task_.Task()
    var_17 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(projects=var_20)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(tasks=None, team_members=None)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = task_.Task()
    var_33 = var_32.detect_overdue_tasks()
    task_.Task(team_members=var_33)
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_40 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_40)
    with pytest.raises(ValueError):
        var_17.assign_task(task_id=var_6, member_id=False)


def test_857():
    var_0 = task_.Task(projects=1749)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == 1749
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=1444.02)
    task_.Task()
    var_10 = task_.Task(team_members=complex(1683.0, 1987.52784))
    task_.Task(tasks=None, team_members=None)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(team_members=var_17)
    task_.Task()
    task_.Task(projects=False)
    var_22 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_22)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_10.search_tasks(
            status=b"\x7f7\xe1#\xf4\xfcZ$\xba\x80Y\xe2\xbc\xe6\x9c\xb3\x83\xe3\xfa"
        )


def test_858():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8 = var_7.detect_overdue_tasks()
    task_.Task(team_members=var_7)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_7.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21.detect_overdue_tasks()
    task_.Task(projects=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    var_30 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=1749)
    task_.Task(tasks=None, team_members=None)
    var_37 = lambda *args, **kwargs: []
    task_.Task(tasks=var_37)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(team_members=complex(1683.0, 1987.52784))
    with pytest.raises(ValueError):
        var_30.assign_task(task_id={}, member_id=var_8)


def test_859():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6.detect_overdue_tasks()
    task_.Task(projects=var_6)
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(team_members=complex(1683.0, 1987.52784))
    task_.Task(projects=1444.02)
    var_16 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    var_23 = bool
    task_.Task(tasks=var_16, projects=var_23)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_29 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_29)
    task_.Task()
    with pytest.raises(ValueError):
        var_6.assign_task(task_id=var_23, member_id={})


def test_860():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_10 = task_.Task()
    var_11 = task_.Task(projects=False)
    var_12 = var_10.detect_overdue_tasks()
    var_13 = lambda *args, **kwargs: []
    var_14 = task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    var_21 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    task_.Task(team_members=complex(1683.0, 1987.52784))
    var_25 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_25.detect_overdue_tasks()
    task_.Task(team_members=var_25)
    task_.Task()
    task_.Task(projects=False)
    var_30 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_30)
    var_32 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_36 = task_.Task()
    var_37 = var_36.detect_overdue_tasks()
    task_.Task(team_members=var_37)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_37)
    var_43 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_47 = task_.Task()
    var_48 = var_47.detect_overdue_tasks()
    task_.Task(team_members=var_48)
    var_50 = bool
    task_.Task(tasks=var_43, projects=var_50)
    with pytest.raises(ValueError):
        var_11.create_task(
            project_id=[],
            name=var_14,
            description=var_32,
            priority=var_12,
            deadline=set(),
            estimated_hours=var_0,
            required_skills=var_37,
            dependencies=-948,
        )


def test_861():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task()
    var_4 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    with pytest.raises(ValueError):
        var_7.assign_task(task_id=-2117.32, member_id=var_4)


def test_862():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    task_.Task()
    var_19 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_23, team_members=var_19)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    var_28 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_28.detect_overdue_tasks()
    task_.Task(team_members=var_28)
    task_.Task()
    task_.Task(projects=False)
    var_33 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_33)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_37 = lambda *args, **kwargs: []
    task_.Task(tasks=var_37)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_43 = lambda *args, **kwargs: []
    task_.Task(tasks=var_43)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_2.search_tasks(status=True, assigned_member=None)


def test_863():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    task_.Task(tasks=var_7)
    with pytest.raises(ValueError):
        var_5.search_tasks(keyword=-897)


def test_864():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task()
    var_7 = task_.Task(projects=False)
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_16 = lambda *args, **kwargs: []
    var_17 = task_.Task(tasks=var_16)
    task_.Task()
    with pytest.raises(ValueError):
        var_7.create_subtask(parent_task_id=(), name=var_17, description=var_10)


def test_865():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    task_.Task(projects=False)
    var_1.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=[], new_status=b"\xa7e4\x82")


def test_866():
    var_0 = task_.Task(projects=set())
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == set()
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=(), name=[-57.34], description=var_0)


def test_867():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    var_3 = task_.Task()
    task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_3.update_task_status(
            task_id=True, new_status=[") %A|pcN<25s>x", "=Tl6BVg4Ox\x0cAD[N", 714]
        )


def test_868():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = task_.Task()
    var_1.detect_overdue_tasks()
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_9 = task_.Task()
    task_.Task(team_members=var_8)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task(tasks=None, team_members=None)
    with pytest.raises(ValueError):
        var_9.search_tasks(status=var_6, sort_by=complex(-1629.849926, -1552.0))


def test_869():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_0.detect_overdue_tasks()
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    var_12 = abs
    task_.Task(team_members=var_12)
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(team_members=var_14)
    task_.Task()
    task_.Task(projects=False)
    var_19 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_19)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_23 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_23)
    task_.Task(projects=1444.02)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_33 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_33)
    with pytest.raises(ValueError):
        var_0.update_task_status(
            task_id=-127,
            new_status={
                "the parent task doesn't exist": 812.07,
                "Invalid task ID": False,
            },
        )


def test_870():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task()
    var_15 = var_14.detect_overdue_tasks()
    var_16 = task_.Task()
    var_16.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_2.update_task_status(task_id=var_15, new_status=var_16)


def test_871():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = task_.Task(projects=1749)
    var_1.detect_overdue_tasks()
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    var_10 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_10.update_task_status(task_id=set(), new_status=var_10)


def test_872():
    var_0 = task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    assert var_0.tasks == []
    assert var_0.team_members == [169, True, 1387.04]
    assert var_0.projects == -1241
    var_1 = task_.Task()
    var_2 = var_1.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    task_.Task()
    var_6 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_2)
    var_8 = list
    task_.Task(tasks=var_8)
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    task_.Task(team_members=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_11)
    var_17 = abs
    task_.Task(team_members=var_17)
    var_19 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_19.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_19.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_33 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_33.detect_overdue_tasks()
    task_.Task(projects=var_33)
    task_.Task()
    with pytest.raises(ValueError):
        var_6.update_task_status(task_id={}, new_status=var_8)


def test_873():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.team_members == []
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_7 = task_.Task()
    var_8 = task_.Task()
    var_9 = var_8.detect_overdue_tasks()
    task_.Task(team_members=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_9)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_19 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_19.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    task_.Task()
    task_.Task(projects=False)
    var_24 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_24)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_28 = lambda *args, **kwargs: []
    var_29 = task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_33 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_33)
    with pytest.raises(ValueError):
        var_33.update_subtask(parent_task_id=var_29, subtask_id=var_7, name=var_9)


def test_874():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_15 = task_.Task(projects=var_10)
    var_16 = list
    task_.Task(tasks=var_16)
    var_18 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_15.update_subtask(parent_task_id=var_16, subtask_id=var_18, status=var_5)


def test_875():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    var_2.detect_overdue_tasks()


def test_876():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    task_.Task(tasks=var_7)
    task_.Task()
    var_10 = task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_22 = task_.Task()
    var_23 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_23.detect_overdue_tasks()
    task_.Task(projects=var_23)
    task_.Task(projects=1444.02)
    task_.Task()
    var_29 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_29.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()
    task_.Task(projects=False)
    var_34 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_34)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_38 = task_.Task()
    var_39 = var_38.detect_overdue_tasks()
    task_.Task(team_members=var_39)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_39)
    var_45 = lambda *args, **kwargs: []
    task_.Task(tasks=var_45)
    task_.Task()
    with pytest.raises(ValueError):
        var_22.search_tasks(
            keyword=var_11, priority=(), assigned_member=var_10, sort_by=var_7
        )


def test_877():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = str
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_3, member_id=1509)


def test_878():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    var_3 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_3)
    task_.Task()
    task_.Task(projects=False)
    var_8 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_8)
    var_10 = abs
    task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_17 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_17.detect_overdue_tasks()
    task_.Task(projects=var_17)
    task_.Task()
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_28 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_30 = task_.Task(team_members=var_28)
    with pytest.raises(ValueError):
        var_30.update_task_status(task_id=var_8, new_status={})


def test_879():
    var_0 = task_.Task(team_members=complex(1683.0, 1987.52784))
    assert var_0.tasks == []
    assert var_0.team_members == (1683 + 1987.52784j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    var_4 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_4.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_8.update_subtask(parent_task_id=False, subtask_id=var_9)


def test_880():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    var_11 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_15 = var_11.detect_overdue_tasks()
    var_16 = task_.Task()
    var_17 = var_16.detect_overdue_tasks()
    task_.Task(team_members=var_17)
    task_.Task()
    task_.Task()
    task_.Task()
    var_23 = lambda *args, **kwargs: []
    var_24 = task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_32 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_36 = task_.Task()
    var_37 = var_36.detect_overdue_tasks()
    task_.Task(team_members=var_37)
    var_39 = bool
    task_.Task(tasks=var_32, projects=var_39)
    with pytest.raises(ValueError):
        var_0.update_task_status(task_id=var_24, new_status=var_15)


def test_881():
    var_0 = task_.Task(tasks={})
    assert var_0.tasks == {}
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.update_task_status(
            task_id=var_0,
            new_status={
                "estimated_hours": True,
                "name": False,
                "Team member isn't available": -2871,
            },
        )


def test_882():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_0.detect_overdue_tasks()
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_16 = task_.Task()
    var_17 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_17)
    with pytest.raises(ValueError):
        var_2.create_subtask(parent_task_id="=\t#doj", name=var_5, description=var_16)


def test_883():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_0.detect_overdue_tasks()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task()
    task_.Task()
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_37 = lambda *args, **kwargs: []
    var_38 = task_.Task(tasks=var_37)
    task_.Task()
    var_40 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_40.detect_overdue_tasks()
    var_40.detect_overdue_tasks()
    task_.Task(tasks=var_40)
    task_.Task(projects="S<1}bEYj")
    var_45 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_45)
    var_47 = lambda *args, **kwargs: []
    task_.Task(tasks=var_47)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_38.update_subtask(
            parent_task_id=-826,
            subtask_id=var_45,
            name=var_47,
            description=var_22,
            status=b"1\x15\x925\xa7\xbfp/\n\xbf\xfc\xb6~\x93",
        )


def test_884():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task()
    task_.Task()
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    task_.Task()
    task_.Task(projects=False)
    var_11 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_11)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_17 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_17)
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_24 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_24)
    var_27 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_27)
    var_29 = task_.Task()
    var_30 = task_.Task()
    task_.Task(projects=False)
    var_33 = task_.Task()
    var_34 = var_33.detect_overdue_tasks()
    task_.Task(team_members=var_34)
    var_36 = bool
    task_.Task(tasks=var_29, projects=var_36)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_39 = task_.Task()
    var_40 = var_39.detect_overdue_tasks()
    task_.Task(team_members=var_40)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_40)
    var_46 = list
    task_.Task(tasks=var_46)
    var_48 = lambda *args, **kwargs: []
    task_.Task(tasks=var_48)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_30.create_task(
            project_id=complex(55.5333262, -3745.74),
            name=var_48,
            description=var_11,
            priority=var_19,
            deadline=-443,
            estimated_hours="priority-Archived-the date must be in this format: dd/mm/yyyy-Budget has to be between 0 and 1000000",
            required_skills={
                -1173.38,
                2632.78,
                "this name already existsavailable_hours",
            },
            dependencies=[],
        )


def test_885():
    var_0 = abs
    var_1 = task_.Task(team_members=var_0)
    assert var_1.tasks == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=1444.02)
    assert var_2.team_members == []
    var_2.detect_overdue_tasks()
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)


def test_886():
    var_0 = task_.Task(
        tasks="Budget must be between 0 and 1000000.", team_members=1, projects=()
    )
    assert var_0.tasks == "Budget must be between 0 and 1000000."
    assert var_0.team_members == 1
    assert var_0.projects == ()
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_0, member_id=var_0)


def test_887():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(projects=[])
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    var_25 = task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=1749)
    var_37 = task_.Task()
    var_38 = var_37.detect_overdue_tasks()
    task_.Task(team_members=var_38)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_38)
    var_44 = list
    task_.Task(tasks=var_44)
    var_46 = abs
    task_.Task(team_members=var_46)
    with pytest.raises(ValueError):
        var_10.search_tasks(status=None, deadline=var_25, sort_by=var_2)


def test_888():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = abs
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id=False, subtask_id=3212.73, name=var_1, description=None
        )


def test_889():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = task_.Task(projects=1444.02)
    var_2.detect_overdue_tasks()
    var_4 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_4)
    task_.Task(tasks=None, team_members=None)
    var_8 = lambda *args, **kwargs: []
    var_9 = task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=var_9,
            name=complex(4946.8014, 1468.0),
            description=False,
            priority=var_8,
            deadline={"dependencies": False, "Active": "Invalid sorting field"},
            estimated_hours=var_8,
            required_skills=var_14,
            dependencies=1400,
        )


def test_890():
    var_0 = task_.Task(team_members=complex(1683.0, 1987.52784))
    assert var_0.tasks == []
    assert var_0.team_members == (1683 + 1987.52784j)
    assert var_0.projects == []
    task_.Task()
    var_2 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_4 = task_.Task(projects=var_2)
    task_.Task()
    var_7 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = task_.Task()
    var_12 = var_11.detect_overdue_tasks()
    task_.Task(team_members=var_12)
    var_14 = bool
    task_.Task(tasks=var_7, projects=var_14)
    task_.Task(projects=1749)
    var_18 = abs
    task_.Task(team_members=var_18)
    with pytest.raises(ValueError):
        var_4.search_tasks(deadline=b'{\x84\xea\xd3\xa3d="')


def test_891():
    var_0 = task_.Task(projects=1749)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == 1749
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    var_3 = var_2.detect_overdue_tasks()
    var_4 = task_.Task(team_members=var_3)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_3)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15 = var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    with pytest.raises(ValueError):
        var_4.update_subtask(
            parent_task_id=var_15,
            subtask_id=var_4,
            description=var_7,
            status={
                "In Progress": -1827.43,
                "Project name has to start witha letter or number": False,
            },
        )


def test_892():
    var_0 = task_.Task(team_members=[])
    assert var_0.tasks == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id="priority:priority",
            subtask_id=var_0,
            name=var_0,
            description=var_0,
            status=var_0,
        )


def test_893():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    var_7 = task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=1444.02)
    var_26 = task_.Task()
    var_27 = var_26.detect_overdue_tasks()
    task_.Task(team_members=var_27)
    with pytest.raises(ValueError):
        var_7.search_tasks(assigned_member=var_2, descending=b"$")


def test_894():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    var_21 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_23 = task_.Task(projects=var_21)
    var_24 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_25 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_25, team_members=var_21)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_31 = task_.Task()
    var_32 = var_31.detect_overdue_tasks()
    task_.Task(team_members=var_32)
    task_.Task()
    var_35 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_35)
    task_.Task()
    var_40 = abs
    task_.Task(team_members=var_40)
    task_.Task(projects=1444.02)
    with pytest.raises(ValueError):
        var_24.create_subtask(parent_task_id=var_23, name=var_11, description="Z`j")


def test_895():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    with pytest.raises(ValueError):
        var_0.create_subtask(
            parent_task_id={}, name={4200, True, False}, description=var_0
        )


def test_896():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7.detect_overdue_tasks()
    var_7.detect_overdue_tasks()
    task_.Task(tasks=var_7)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_25 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_25)
    task_.Task()
    var_29 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_31 = task_.Task(projects=var_29)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_33 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_33, team_members=var_29)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_40 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_40.detect_overdue_tasks()
    var_42 = task_.Task(projects=var_40)
    task_.Task()
    with pytest.raises(ValueError):
        var_42.update_subtask(parent_task_id=var_11, subtask_id=var_31, name=-1447.49)


def test_897():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_5)
    var_11 = list
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_18 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_18.detect_overdue_tasks()
    task_.Task(projects=var_18)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    var_32 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32.detect_overdue_tasks()
    var_32.detect_overdue_tasks()
    task_.Task(tasks=var_32)
    task_.Task()
    var_37 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_37)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_41 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_41, team_members=var_37)
    task_.Task()
    with pytest.raises(ValueError):
        var_3.create_subtask(parent_task_id=var_18, name=988, description=set())


def test_898():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    var_5 = task_.Task(projects=1444.02)
    task_.Task()
    var_8 = var_0.detect_overdue_tasks()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    with pytest.raises(ValueError):
        var_5.create_subtask(
            parent_task_id=set(),
            name=var_8,
            description=complex(-4041.9643, 1377.779064),
        )


def test_899():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    var_3 = task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    task_.Task()
    task_.Task(projects=[])
    var_9 = task_.Task()
    var_10 = var_9.detect_overdue_tasks()
    var_11 = task_.Task(team_members=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_10)
    var_16 = list
    task_.Task(tasks=var_16)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    with pytest.raises(ValueError):
        var_9.create_task(
            project_id=var_3,
            name=-1973.12,
            description=(),
            priority=var_18,
            deadline=var_10,
            estimated_hours=var_11,
            required_skills=var_4,
            dependencies=var_4,
        )


def test_900():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_20 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20.detect_overdue_tasks()
    task_.Task(team_members=var_20)
    task_.Task()
    task_.Task(projects=False)
    var_25 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_25)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    var_31 = lambda *args, **kwargs: []
    task_.Task(tasks=var_31)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_38 = task_.Task(projects=False)
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    task_.Task()
    var_42 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_42.detect_overdue_tasks()
    var_42.detect_overdue_tasks()
    task_.Task(tasks=var_42)
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    with pytest.raises(ValueError):
        var_38.assign_task(task_id=var_42, member_id=())


def test_901():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    var_14.detect_overdue_tasks()
    var_17 = task_.Task(tasks=var_14)
    task_.Task(projects=1749)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_17.search_tasks(keyword=var_0, status=set())


def test_902():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_2.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    task_.Task(tasks=None, team_members=None)
    var_7 = object
    var_8 = lambda *args, **kwargs: [False]
    with pytest.raises(ValueError):
        var_2.update_subtask(parent_task_id=var_7, subtask_id=[], name=var_8)


def test_903():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    var_5 = task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    task_.Task(tasks=None, team_members=None)
    var_8 = lambda *args, **kwargs: []
    task_.Task(tasks=var_8)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_5.update_subtask(
            parent_task_id="dependencies.name", subtask_id=var_0, name={True}, status=0
        )


def test_904():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    var_9 = task_.Task()
    task_.Task(projects="S<1}bEYj")
    task_.Task()
    with pytest.raises(ValueError):
        var_9.search_tasks(
            priority=b"\xaa\xc31\xbe\x8e\xb8\xb9A\xda\xe9\xa1p\xa1.\xf4'\x1c"
        )


def test_905():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    task_.Task(projects=var_7)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=1749)
    task_.Task(projects=1444.02)
    task_.Task(tasks=None, team_members=None)
    var_34 = task_.Task()
    var_35 = var_34.detect_overdue_tasks()
    task_.Task(team_members=var_35)
    task_.Task()
    var_38 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_38)
    task_.Task()
    with pytest.raises(ValueError):
        var_7.update_subtask(
            parent_task_id=var_10, subtask_id=set(), description=(1508.11,)
        )


def test_906():
    var_0 = abs
    var_1 = task_.Task(team_members=var_0)
    assert var_1.tasks == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.team_members == []
    var_3 = var_2.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    var_5 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_3)
    var_9 = list
    task_.Task(tasks=var_9)
    task_.Task(projects="S<1}bEYj")
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    task_.Task()
    var_14 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_14)
    with pytest.raises(ValueError):
        var_5.update_task_status(task_id={}, new_status=-971)


def test_907():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    task_.Task()
    task_.Task(projects=False)
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    var_8 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8.detect_overdue_tasks()
    task_.Task(projects=1749)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_20 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_20)
    task_.Task()
    task_.Task()
    var_26 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_26)
    var_30 = lambda *args, **kwargs: -1754
    with pytest.raises(ValueError):
        var_26.search_tasks(
            keyword={}, status="8h\\v|uA", deadline=var_30, sort_by=var_30
        )


def test_908():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    var_4 = task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_8 = var_4.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_7.create_task(
            project_id=var_5,
            name=var_3,
            description={
                "Project name has to start witha letter or number": -842,
                "the subtask has to be between 3 to 100 characters": "S\x0c%X+7u\\p\tmF",
                "the date is after the end of the project": "!?",
            },
            priority=var_2,
            deadline=var_2,
            estimated_hours=var_2,
            required_skills=var_3,
            dependencies=var_8,
        )


def test_909():
    var_0 = task_.Task(projects=1444.02)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == pytest.approx(1444.02, abs=0.01, rel=0.01)
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_5 = lambda *args, **kwargs: []
    task_.Task(tasks=var_5)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_10 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_10)
    task_.Task(projects="S<1}bEYj")
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_21 = task_.Task()
    var_22 = var_21.detect_overdue_tasks()
    task_.Task(team_members=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = task_.Task(projects=var_22)
    var_28 = task_.Task()
    var_29 = var_28.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()
    var_33 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_29)
    var_35 = list
    task_.Task(tasks=var_35)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_42 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_42.detect_overdue_tasks()
    task_.Task(projects=var_42)
    task_.Task()
    var_46 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_46)
    task_.Task()
    with pytest.raises(ValueError):
        var_33.create_task(
            project_id=var_14,
            name=var_14,
            description=var_14,
            priority=set(),
            deadline={
                "the milestone doesn't exist": True,
                "the date is after the end of the project": -2417,
            },
            estimated_hours=var_27,
            required_skills=None,
            dependencies=var_14,
        )


def test_910():
    var_0 = abs
    var_1 = task_.Task(team_members=var_0)
    assert var_1.tasks == []
    assert var_1.projects == []
    var_2 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_2.team_members == [-1736.91]
    var_2.detect_overdue_tasks()
    task_.Task(team_members=var_2)
    task_.Task()
    task_.Task(projects=False)
    var_7 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_7)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_27 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27.detect_overdue_tasks()
    task_.Task(projects=var_27)
    task_.Task()
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_37 = lambda *args, **kwargs: []
    var_38 = task_.Task(tasks=var_37)
    task_.Task()
    task_.Task(projects=[])
    var_42 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_46 = task_.Task()
    var_47 = var_46.detect_overdue_tasks()
    task_.Task(team_members=var_47)
    var_49 = bool
    task_.Task(tasks=var_42, projects=var_49)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_38.assign_task(task_id=var_7, member_id=())


def test_911():
    var_0 = task_.Task(projects="S<1}bEYj")
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == "S<1}bEYj"
    var_1 = task_.Task(projects=1444.02)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_6 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_6.detect_overdue_tasks()
    task_.Task(team_members=var_6)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_6.detect_overdue_tasks()
    var_15 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_15.detect_overdue_tasks()
    task_.Task(team_members=var_15)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    task_.Task(team_members=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_21)
    var_27 = list
    task_.Task(tasks=var_27)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(projects=False)
    task_.Task(projects=1444.02)
    with pytest.raises(ValueError):
        var_1.search_tasks(keyword=649.86)


def test_912():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task(projects=False)
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    var_4 = task_.Task()
    var_5 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5.detect_overdue_tasks()
    var_7 = var_5.detect_overdue_tasks()
    task_.Task(tasks=var_5)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    task_.Task(tasks=var_13)
    task_.Task()
    task_.Task(projects=[])
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_4.update_subtask(parent_task_id=var_2, subtask_id=var_13, name=var_7)


def test_913():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    task_.Task(projects=[])
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_11 = task_.Task()
    task_.Task()
    var_13 = task_.Task(projects=False)
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_18 = bool
    task_.Task(tasks=var_11, projects=var_18)
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    var_25 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_25.detect_overdue_tasks()
    var_25.detect_overdue_tasks()
    task_.Task(tasks=var_25)
    with pytest.raises(ValueError):
        var_13.assign_task(task_id="~l&-", member_id=var_6)


def test_914():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_0, member_id=None)


def test_915():
    var_0 = task_.Task(tasks={}, projects=-1)
    assert var_0.tasks == {}
    assert var_0.team_members == []
    assert var_0.projects == -1
    var_1 = bool
    with pytest.raises(ValueError):
        var_0.update_subtask(
            parent_task_id=var_0,
            subtask_id=var_0,
            name=var_1,
            description={},
            status=-3635,
        )


def test_916():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    var_3 = task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_13 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_13)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_17 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_17, team_members=var_13)
    task_.Task()
    task_.Task(projects=False)
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    var_23 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    var_29 = lambda *args, **kwargs: []
    task_.Task(tasks=var_29)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_34 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_34)
    var_37 = task_.Task()
    var_38 = var_37.detect_overdue_tasks()
    task_.Task(team_members=var_38)
    task_.Task()
    task_.Task(projects=False)
    var_42 = lambda *args, **kwargs: []
    task_.Task(tasks=var_42)
    task_.Task()
    var_45 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_45.detect_overdue_tasks()
    var_45.detect_overdue_tasks()
    task_.Task(tasks=var_45)
    task_.Task()
    with pytest.raises(ValueError):
        var_23.update_task_status(task_id=var_3, new_status=var_17)


def test_917():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    var_14 = lambda *args, **kwargs: []
    task_.Task(tasks=var_14)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_19 = lambda *args, **kwargs: []
    task_.Task(tasks=var_19)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_24 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_26 = task_.Task(team_members=var_24)
    task_.Task(projects="S<1}bEYj")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_30 = lambda *args, **kwargs: []
    task_.Task(tasks=var_30)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_37 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_37.detect_overdue_tasks()
    task_.Task(projects=var_37)
    task_.Task()
    var_41 = lambda *args, **kwargs: []
    task_.Task(tasks=var_41)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_1.search_tasks(
            status=var_30, deadline=var_26, sort_by=None, descending=set()
        )


def test_918():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_5)
    task_.Task(team_members=False)
    var_8 = lambda *args, **kwargs: []
    var_9 = task_.Task(tasks=var_8)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_16 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_18 = task_.Task(projects=var_16)
    var_20 = task_.Task()
    with pytest.raises(ValueError):
        var_18.create_task(
            project_id=var_5,
            name=var_5,
            description=var_9,
            priority=var_20,
            deadline=[-116],
            estimated_hours=var_8,
            required_skills=None,
            dependencies=var_18,
        )


def test_919():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    var_8 = task_.Task(projects=[])
    task_.Task()
    var_10 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_10)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_14, team_members=var_10)
    task_.Task(tasks=None, team_members=None)
    task_.Task(projects="S<1}bEYj")
    var_19 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_19)
    task_.Task(team_members=False)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_8.search_tasks(status=-3714)


def test_920():
    var_0 = abs
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.create_task(
            project_id=var_0,
            name=var_0,
            description=False,
            priority=")/ZptE+{9\x0cl|vk>@K\x0c6",
            deadline=var_0,
            estimated_hours={},
            required_skills=[True, 3130.52, False],
            dependencies=var_0,
        )


def test_921():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    task_.Task()
    task_.Task(projects=False)
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    var_12 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_12.detect_overdue_tasks()
    var_12.detect_overdue_tasks()
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(projects=False)
    var_18 = lambda *args, **kwargs: [">]4TBdXEOG"]
    var_19 = task_.Task(tasks=var_18)
    task_.Task(tasks=None, team_members=None)
    var_22 = task_.Task()
    var_23 = var_22.detect_overdue_tasks()
    task_.Task(team_members=var_23)
    var_25 = task_.Task()
    var_26 = var_25.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_23)
    var_29 = list
    task_.Task(tasks=var_29)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_19.update_task_status(task_id=-339, new_status=var_26)


def test_922():
    var_0 = task_.Task
    var_1 = task_.Task(team_members=var_0)
    assert var_1.tasks == []
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.update_subtask(
            parent_task_id=b"\x8a\x8b\x80\x1f\xc9\x9c\xcc\xba",
            subtask_id=("T<PU", 401.53, 1478),
        )


def test_923():
    var_0 = task_.Task(tasks=None, team_members=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_0.detect_overdue_tasks()
    task_.Task(tasks=None, team_members=None)
    var_10 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_10)
    task_.Task()
    task_.Task(projects=False)
    var_14 = lambda *args, **kwargs: [">]4TBdXEOG"]
    var_15 = task_.Task(tasks=var_14)
    var_16 = abs
    task_.Task(team_members=var_16)
    task_.Task(projects="S<1}bEYj")
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_21 = task_.Task()
    with pytest.raises(ValueError):
        var_15.update_task_status(
            task_id=b"\x97\xf6\x06\xf4I\xa2\xaa\xfb~\xc0", new_status=var_21
        )


def test_924():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    task_.Task(projects=1749)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_13 = lambda *args, **kwargs: []
    var_14 = task_.Task(tasks=var_13)
    task_.Task()
    var_16 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16.detect_overdue_tasks()
    var_16.detect_overdue_tasks()
    task_.Task(tasks=var_16)
    var_20 = task_.Task()
    var_21 = var_20.detect_overdue_tasks()
    var_22 = task_.Task(team_members=var_21)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_21)
    var_27 = list
    task_.Task(tasks=var_27)
    with pytest.raises(ValueError):
        var_22.create_subtask(parent_task_id=var_14, name=var_5, description=-7371.34)


def test_925():
    var_0 = abs
    var_1 = task_.Task(team_members=var_0)
    assert var_1.tasks == []
    assert var_1.projects == []
    var_2 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_2.team_members == (-1056 - 656.7558258j)
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task(projects=False)
    var_6 = lambda *args, **kwargs: []
    task_.Task(tasks=var_6)
    task_.Task()
    var_9 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_9.detect_overdue_tasks()
    var_13 = abs
    task_.Task(team_members=var_13)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task(projects=1444.02)
    var_20 = task_.Task()
    with pytest.raises(ValueError):
        var_20.update_task_status(task_id=("9tiSizu_iC5G<zGOro",), new_status=1996.35)


def test_926():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task()
    task_.Task(projects="S<1}bEYj")
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_16 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_16)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_29 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_29.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    task_.Task()
    task_.Task(projects=False)
    var_34 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_34)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    var_39 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_39)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_43 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_43, team_members=var_39)
    with pytest.raises(ValueError):
        var_39.create_subtask(
            parent_task_id={"this subtask doesnt exist": "=HDXbFbL;1[z.gY4"},
            name=[1400, True, -1296],
            description=False,
        )


def test_927():
    var_0 = bytes
    var_1 = task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_0)
    assert var_1.tasks == (-2888.555 + 222.4454j)
    assert var_1.projects == []
    var_2 = abs
    task_.Task(team_members=var_2)
    var_4 = lambda *args, **kwargs: []
    var_5 = task_.Task(tasks=var_4)
    assert var_5.team_members == []
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_8 = task_.Task()
    var_9 = task_.Task()
    var_9.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_22)
    task_.Task(tasks=None, team_members=None)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    with pytest.raises(ValueError):
        var_8.create_subtask(
            parent_task_id=False, name=var_26, description=complex(1734.5042, -456.8874)
        )


def test_928():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    var_4 = var_0.detect_overdue_tasks()
    task_.Task()
    with pytest.raises(ValueError):
        var_0.create_subtask(parent_task_id=var_4, name=var_4, description=var_4)


def test_929():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    task_.Task()
    var_2 = lambda *args, **kwargs: []
    task_.Task(tasks=var_2)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_7 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_7)
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task(projects="S<1}bEYj")
    var_13 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_15 = task_.Task()
    var_16 = var_15.detect_overdue_tasks()
    task_.Task(team_members=var_16)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_13.search_tasks(
            keyword='O*T"-c',
            assigned_member={
                "Invalid member ID": False,
                "Project doesn't exist": "L}\x0c4f9OC",
                "this is an invalid format": 96,
            },
        )


def test_930():
    var_0 = task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    assert var_0.tasks == []
    assert var_0.team_members == [169, True, 1387.04]
    assert var_0.projects == -1241
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    var_8 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_8)
    var_11 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12 = var_11.detect_overdue_tasks()
    var_13 = lambda *args, **kwargs: []
    var_14 = task_.Task(tasks=var_13)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(team_members=complex(1683.0, 1987.52784))
    var_23 = task_.Task()
    with pytest.raises(ValueError):
        var_14.update_task_status(task_id=var_23, new_status=var_12)


def test_931():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=False)
    var_5 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    var_9 = abs
    task_.Task(team_members=var_9)
    task_.Task()
    var_12 = task_.Task(projects=False)
    var_13 = task_.Task(projects=complex(-329.8449845, 437.753077))
    var_14 = task_.Task(projects=var_12)
    task_.Task()
    with pytest.raises(ValueError):
        var_14.create_subtask(parent_task_id=var_9, name=")>~A", description=var_13)


def test_932():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(projects=1444.02)
    var_4 = var_3.detect_overdue_tasks()
    task_.Task()
    var_6 = task_.Task(projects=1749)
    var_7 = var_6.detect_overdue_tasks()
    task_.Task()
    with pytest.raises(ValueError):
        var_3.create_task(
            project_id=b"\xff(\xd5\xde\xe2\x16",
            name=var_0,
            description=var_6,
            priority=var_4,
            deadline="the subtask ID is invalid",
            estimated_hours=var_7,
            required_skills=1000000,
            dependencies=var_3,
        )


def test_933():
    var_0 = bool
    var_1 = task_.Task(tasks=var_0, team_members=[])
    assert var_1.projects == []
    with pytest.raises(ValueError):
        var_1.create_subtask(parent_task_id=None, name=-3233, description=var_1)


def test_934():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_3.detect_overdue_tasks()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_9 = abs
    task_.Task(team_members=var_9)
    task_.Task()
    var_12 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_12)
    task_.Task(tasks=None, team_members=None)
    task_.Task(projects="S<1}bEYj")
    task_.Task(projects=1444.02)
    var_21 = task_.Task()
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_21.update_task_status(task_id=var_0, new_status="HD\x0b{e#2lF\tXjy\r_/")


def test_935():
    var_0 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    assert var_0.tasks == []
    assert var_0.team_members == (-1056 - 656.7558258j)
    assert var_0.projects == []
    var_1 = lambda *args, **kwargs: []
    task_.Task(tasks=var_1)
    var_3 = task_.Task()
    var_4 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_5 = var_4.detect_overdue_tasks()
    with pytest.raises(ValueError):
        var_3.create_subtask(parent_task_id=var_3, name=var_5, description=var_1)


def test_936():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    task_.Task()
    task_.Task(projects=False)
    var_4 = task_.Task()
    var_5 = var_4.detect_overdue_tasks()
    task_.Task(team_members=var_5)
    var_7 = bool
    task_.Task(tasks=var_0, projects=var_7)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_18 = task_.Task()
    var_19 = var_18.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    task_.Task()
    var_22 = task_.Task(projects=False)
    var_23 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_22)
    with pytest.raises(ValueError):
        var_22.create_subtask(
            parent_task_id=complex(1786.143, -4094.38989),
            name=var_23,
            description=var_23,
        )


def test_937():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task()
    var_9 = task_.Task(projects=1749)
    var_9.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_15 = lambda *args, **kwargs: []
    task_.Task(tasks=var_15)
    task_.Task()
    task_.Task(projects=[])
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_24 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_28 = task_.Task()
    var_29 = var_28.detect_overdue_tasks()
    task_.Task(team_members=var_29)
    var_31 = bool
    task_.Task(tasks=var_24, projects=var_31)
    var_33 = task_.Task()
    var_34 = var_33.detect_overdue_tasks()
    task_.Task(team_members=var_34)
    var_36 = abs
    task_.Task(team_members=var_36)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_39 = lambda *args, **kwargs: []
    task_.Task(tasks=var_39)
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_9, member_id=var_39)


def test_938():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=1444.02)
    task_.Task()
    var_0.detect_overdue_tasks()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_13 = task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_28 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(projects=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_37 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_37.detect_overdue_tasks()
    task_.Task(projects=var_37)
    task_.Task()
    var_41 = task_.Task()
    var_42 = var_41.detect_overdue_tasks()
    task_.Task(team_members=var_42)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_49 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_49.detect_overdue_tasks()
    task_.Task(projects=var_49)
    with pytest.raises(ValueError):
        var_13.search_tasks(assigned_member=var_20)


def test_939():
    var_0 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    assert var_0.tasks == []
    assert var_0.team_members == [-1736.91]
    assert var_0.projects == b"[\xb1\x07X"
    var_0.detect_overdue_tasks()
    task_.Task(team_members=var_0)
    task_.Task()
    task_.Task(projects=False)
    var_5 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_5)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    var_18 = lambda *args, **kwargs: []
    task_.Task(tasks=var_18)
    task_.Task()
    var_21 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=None)
    var_25 = lambda *args, **kwargs: []
    task_.Task(tasks=var_25)
    var_27 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_33 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_33)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task()
    var_39 = task_.Task()
    task_.Task(projects="S<1}bEYj")
    with pytest.raises(ValueError):
        var_21.create_subtask(
            parent_task_id=var_27,
            name=var_39,
            description=(1646.15, "5<ko8usGb..=ln|]2", -2396.44),
        )


def test_940():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_6 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_10 = task_.Task()
    var_11 = var_10.detect_overdue_tasks()
    var_12 = task_.Task(team_members=var_11)
    var_13 = bool
    task_.Task(tasks=var_6, projects=var_13)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    var_18 = lambda *args, **kwargs: 857
    with pytest.raises(ValueError):
        var_12.create_subtask(parent_task_id=var_18, name=var_11, description=var_0)


def test_941():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_1)
    var_7 = list
    task_.Task(tasks=var_7)
    task_.Task()
    task_.Task(projects=False)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    var_14 = task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_14.detect_overdue_tasks()
    var_14.detect_overdue_tasks()
    task_.Task(tasks=var_14)
    task_.Task()
    var_19 = task_.Task(projects=False)
    var_20 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_19)
    var_23 = task_.Task()
    var_24 = var_23.detect_overdue_tasks()
    task_.Task(team_members=var_24)
    var_26 = lambda *args, **kwargs: []
    task_.Task(tasks=var_26)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = lambda *args, **kwargs: False
    var_33 = lambda *args, **kwargs: True
    with pytest.raises(ValueError):
        var_20.assign_task(task_id=var_32, member_id=var_33)


def test_942():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = complex
    with pytest.raises(ValueError):
        var_0.assign_task(task_id=var_0, member_id=var_1)


def test_943():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    var_11 = lambda *args, **kwargs: []
    task_.Task(tasks=var_11)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    with pytest.raises(ValueError):
        var_5.update_subtask(parent_task_id=var_11, subtask_id=var_17)


def test_944():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_1)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_5 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_5, team_members=var_1)
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    task_.Task()
    var_9 = task_.Task()
    task_.Task(projects=False)
    var_9.detect_overdue_tasks()


def test_945():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_5 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_5.detect_overdue_tasks()
    task_.Task(projects=var_5)
    task_.Task(team_members=False)
    var_9 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_9.detect_overdue_tasks()
    task_.Task(team_members=var_9)
    var_12 = task_.Task()
    var_13 = var_12.detect_overdue_tasks()
    var_14 = task_.Task(projects=1444.02)
    task_.Task()
    var_9.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=False)
    var_20 = lambda *args, **kwargs: []
    task_.Task(tasks=var_20)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_27 = lambda *args, **kwargs: []
    task_.Task(tasks=var_27)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_32 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_32)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_36 = task_.Task(tasks=b"E\xbe\x82\x04\x0070\x8dU\x08\xd3Qx")
    var_37 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_37)
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    with pytest.raises(ValueError):
        var_36.search_tasks(
            keyword="?b;bZ",
            priority="euoV",
            status=False,
            assigned_member=var_13,
            sort_by=var_14,
        )


def test_946():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_2.tasks == []
    task_.Task()
    task_.Task()
    var_5 = task_.Task()
    var_5.detect_overdue_tasks()
    task_.Task()
    var_9 = lambda *args, **kwargs: []
    task_.Task(tasks=var_9)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects="S<1}bEYj")
    with pytest.raises(ValueError):
        var_1.create_subtask(
            parent_task_id=':? "\nc',
            name={"%d/%m/%Y": 175, "": 346.83, "%d/%m/%Y": True},
            description=(),
        )


def test_947():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task()
    var_1.detect_overdue_tasks()
    task_.Task()
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task(projects="S<1}bEYj")
    with pytest.raises(ValueError):
        var_6.update_subtask(parent_task_id=None, subtask_id="name-name")


def test_948():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_3 = task_.Task(projects=var_1)
    var_4 = task_.Task(projects="S<1}bEYj")
    task_.Task()
    var_6 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_6)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_10 = lambda *args, **kwargs: ["WR|mR\n/\nOpbb'<m^3Nw", "1FGr2", 2612.08]
    task_.Task(tasks=var_10, team_members=var_6)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    task_.Task(team_members=False)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_27 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_27.detect_overdue_tasks()
    task_.Task(projects=var_27)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_31 = task_.Task()
    var_32 = var_31.detect_overdue_tasks()
    task_.Task(team_members=var_32)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_32)
    var_38 = list
    task_.Task(tasks=var_38)
    with pytest.raises(ValueError):
        var_4.create_subtask(parent_task_id=var_3, name=var_38, description=var_12)


def test_949():
    var_0 = task_.Task(tasks=None)
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_0.detect_overdue_tasks()
    var_2 = task_.Task()
    var_3 = var_2.detect_overdue_tasks()
    task_.Task(team_members=var_3)
    var_5 = task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(projects=var_3)
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_13 = task_.Task()
    var_14 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_14.detect_overdue_tasks()
    task_.Task(projects=var_14)
    task_.Task()
    var_18 = task_.Task()
    var_19 = var_18.detect_overdue_tasks()
    task_.Task(team_members=var_19)
    task_.Task()
    var_22 = task_.Task(projects=False)
    var_23 = lambda *args, **kwargs: []
    task_.Task(tasks=var_23)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_29 = var_22.detect_overdue_tasks()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    with pytest.raises(ValueError):
        var_5.assign_task(task_id=var_13, member_id=var_29)


def test_950():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    task_.Task()
    task_.Task(projects=False)
    var_10 = lambda *args, **kwargs: []
    task_.Task(tasks=var_10)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[169, True, 1387.04], projects=-1241)
    task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_22 = lambda *args, **kwargs: []
    task_.Task(tasks=var_22)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_31 = task_.Task()
    var_32 = task_.Task()
    task_.Task(projects=False)
    var_35 = task_.Task()
    var_36 = var_35.detect_overdue_tasks()
    task_.Task(team_members=var_36)
    var_38 = bool
    task_.Task(tasks=var_31, projects=var_38)
    task_.Task()
    var_41 = task_.Task(projects=False)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task(projects=var_41)
    with pytest.raises(ValueError):
        var_32.update_task_status(task_id=var_1, new_status="Task name must be text.")


def test_951():
    var_0 = task_.Task(projects=complex(-329.8449845, 437.753077))
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == (-329.8449845 + 437.753077j)
    var_1 = task_.Task()
    task_.Task()
    task_.Task(projects=False)
    var_4 = lambda *args, **kwargs: []
    task_.Task(tasks=var_4)
    var_6 = task_.Task()
    var_6.detect_overdue_tasks()
    task_.Task(projects=[])
    var_9 = abs
    var_10 = task_.Task(team_members=var_9)
    with pytest.raises(ValueError):
        var_1.assign_task(task_id=var_10, member_id=False)


def test_952():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2.detect_overdue_tasks()
    task_.Task()
    task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task()
    var_12 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_12.detect_overdue_tasks()
    task_.Task(projects=var_12)
    task_.Task()
    var_16 = lambda *args, **kwargs: []
    task_.Task(tasks=var_16)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_24 = lambda *args, **kwargs: [">]4TBdXEOG"]
    task_.Task(tasks=var_24)
    task_.Task(tasks=None, team_members=None)
    var_28 = lambda *args, **kwargs: []
    task_.Task(tasks=var_28)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    with pytest.raises(ValueError):
        var_12.search_tasks(priority=var_0, deadline=var_16)


def test_953():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_2.detect_overdue_tasks()
    var_7 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_7.detect_overdue_tasks()
    var_9 = task_.Task(team_members=var_7)
    task_.Task()
    task_.Task(projects=False)
    var_12 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_12)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    with pytest.raises(ValueError):
        var_9.assign_task(task_id=-250.48, member_id=var_0)


def test_954():
    var_0 = lambda *args, **kwargs: []
    var_1 = task_.Task(tasks=var_0)
    assert var_1.team_members == []
    assert var_1.projects == []
    var_2 = task_.Task()
    assert var_2.tasks == []
    var_3 = lambda *args, **kwargs: []
    task_.Task(tasks=var_3)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(projects=False)
    var_12 = lambda *args, **kwargs: []
    task_.Task(tasks=var_12)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    var_17 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    task_.Task(team_members=var_17)
    task_.Task(projects=complex(-329.8449845, 437.753077))
    var_21 = lambda *args, **kwargs: []
    task_.Task(tasks=var_21)
    task_.Task(projects="S<1}bEYj")
    var_24 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_24.detect_overdue_tasks()
    task_.Task(team_members=var_24)
    task_.Task()
    task_.Task(projects=False)
    var_29 = bytes
    task_.Task(tasks=complex(-2888.555, 222.4454), team_members=var_29)
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task()
    task_.Task(tasks=None, team_members=None)
    var_35 = lambda *args, **kwargs: []
    task_.Task(tasks=var_35)
    task_.Task()
    task_.Task(tasks=None, team_members=complex(-1056.0, -656.7558258))
    task_.Task(tasks=None)


def test_955():
    var_0 = task_.Task()
    assert var_0.tasks == []
    assert var_0.team_members == []
    assert var_0.projects == []
    var_1 = var_0.detect_overdue_tasks()
    task_.Task(team_members=var_1)
    var_3 = task_.Task()
    var_5 = task_.Task(projects=complex(-329.8449845, 437.753077))
    task_.Task()
    var_7 = task_.Task()
    var_8 = task_.Task(team_members=[-1736.91], projects=b"[\xb1\x07X")
    var_8.detect_overdue_tasks()
    task_.Task(projects=var_8)
    task_.Task()
    with pytest.raises(ValueError):
        var_3.update_subtask(
            parent_task_id=var_5, subtask_id=832, description=var_7, status=var_7
        )
