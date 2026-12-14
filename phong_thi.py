from collections import deque

class ExamRoom:
    def __init__(self, capacity, log_size=5):
        self.capacity = capacity
        self.waiting = deque()
        self.in_room = []
        self.log = deque(maxlen=log_size)

def arrive(room, code):
    room.waiting.append(code)
    room.log.append(f'DEN {code}')

def admit(room):
    admitted = []
    while room.waiting and len(room.in_room) < room.capacity:
        code = room.waiting.popleft()
        room.in_room.append(code)
        admitted.append(code)
        room.log.append(f'VAO {code}')
    return admitted

def rejoin(room, code):
    if code not in room.in_room:
        return False
    room.in_room.remove(code)
    room.waiting.appendleft(code)
    room.log.append(f'LAI {code}')
    return True

def finish(room, code):
    if code not in room.in_room:
        return False
    room.in_room.remove(code)
    room.log.append(f'NOP {code}')
    return True

def recent_log(room, k):
    from itertools import islice
    return list(islice(reversed(room.log), k))

ANSWERS = {'appendleft': 'O(1)', 'insert(0, code)': 'O(n)', 'pop(0) n times': 'O(n²)'}

if __name__ == '__main__':
    room = ExamRoom(2, 4)
    for code in ['HV2001', 'HV2002', 'HV2003']:
        arrive(room, code)
    print('vào phòng:', admit(room), '| chờ:', list(room.waiting))
    print('HV2002 rớt mạng:', rejoin(room, 'HV2002'), '| chờ:', list(room.waiting), '| đang thi:', room.in_room)
    print('vào phòng:', admit(room), '| nộp HV2001:', finish(room, 'HV2001'), '| nộp HV9999:', finish(room, 'HV9999'))
    print('HV2003 rớt mạng:', rejoin(room, 'HV2003'), '| vào phòng:', admit(room), '| đang thi:', room.in_room)
    print('nhật ký mới nhất:', recent_log(room, 2))
    print('cả nhật ký:', recent_log(room, 4))
