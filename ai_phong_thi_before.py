# Mã lỗi mô phỏng, không phải starter gốc.
def note(room, text):
    room.log.appendleft(text)

def peek_next(room):
    return room.waiting[0]

def move_all_to_backup(room):
    result = []
    while room.waiting:
        result.insert(0, room.waiting.pop())
    return result

def waiting_position(room, code):
    for i in range(len(room.waiting)):
        if room.waiting[i] == code:
            return i + 1
    return None
