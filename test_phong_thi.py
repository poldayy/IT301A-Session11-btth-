from phong_thi import *

def test_arrive():
    r=ExamRoom(2); assert arrive(r,'HV0001') is None; assert list(r.waiting)==['HV0001']; assert list(r.log)==['DEN HV0001']
def test_admit():
    r=ExamRoom(1); r.waiting.extend(['A','B']); assert admit(r)==['A']; assert admit(r)==[]; assert list(r.waiting)==['B']; assert r.in_room==['A']
def test_rejoin():
    r=ExamRoom(2); r.in_room=['A','B']; r.waiting.append('C'); assert rejoin(r,'B'); assert list(r.waiting)==['B','C']; assert r.in_room==['A']; assert list(r.log)==['LAI B']
def test_finish():
    r=ExamRoom(2); r.in_room=['A']; assert finish(r,'A'); assert not r.in_room; assert list(r.log)==['NOP A']
def test_invalid():
    r=ExamRoom(2); r.waiting.append('A'); assert not rejoin(r,'A'); assert not finish(r,'A'); assert list(r.waiting)==['A']; assert not r.log
def test_recent():
    r=ExamRoom(2,2); r.log.extend(['A','B','C']); assert recent_log(r,0)==[]; assert recent_log(r,10)==['C','B']; assert list(r.log)==['B','C']
def test_empty():
    r=ExamRoom(0,0); arrive(r,'A'); assert admit(r)==[]; assert recent_log(r,5)==[]
def test_answers():
    assert list(ANSWERS.values())==['O(1)','O(n)','O(n²)']
