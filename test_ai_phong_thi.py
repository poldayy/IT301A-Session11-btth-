import os
import importlib
from phong_thi import ExamRoom
ai = importlib.import_module('ai_phong_thi_before' if os.getenv('TEST_BEFORE') else 'ai_phong_thi')

def test_note():
    r = ExamRoom(2); ai.note(r, 'A'); assert list(r.log) == ['A']
def test_peek():
    r = ExamRoom(2); r.waiting.extend(['A','B']); assert ai.peek_next(r) == 'A'; assert list(r.waiting) == ['A','B']
def test_move():
    r = ExamRoom(2); r.waiting.extend(['A','B']); assert ai.move_all_to_backup(r) == ['A','B']; assert not r.waiting
def test_position():
    r = ExamRoom(2); r.waiting.extend(['A','B']); assert ai.waiting_position(r,'B') == 2

def test_em_note_full():
    r = ExamRoom(2, 2); r.log.extend(['A','B']); ai.note(r,'C'); assert list(r.log) == ['B','C']
def test_em_peek_empty():
    assert ai.peek_next(ExamRoom(2)) is None
def test_em_move_empty():
    assert ai.move_all_to_backup(ExamRoom(2)) == []
def test_em_position_missing():
    r = ExamRoom(2); assert ai.waiting_position(r,'A') is None; r.waiting.append('B'); assert ai.waiting_position(r,'A') is None
