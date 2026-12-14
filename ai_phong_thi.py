def note(room, text):
    room.log.append(text)

def peek_next(room):
    return room.waiting[0] if room.waiting else None

def move_all_to_backup(room):
    result = list(room.waiting)
    room.waiting.clear()
    return result

def waiting_position(room, code):
    for i, item in enumerate(room.waiting, 1):
        if item == code:
            return i
    return None
