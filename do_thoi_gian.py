from timeit import Timer
from phong_thi import ExamRoom
import ai_phong_thi_before as before
import ai_phong_thi as after

def measure(module, name, n):
    def setup():
        nonlocal room
        room = ExamRoom(1)
        room.waiting.extend(range(n))
    room = None
    def run():
        if name == 'move_all_to_backup':
            module.move_all_to_backup(room)
        else:
            module.waiting_position(room, -1)
    return min(Timer(run, setup).repeat(repeat=3, number=1))*1000

if __name__ == '__main__':
    print('| Hàm | n | Trước (ms) | Sau (ms) |')
    print('|---|---:|---:|---:|')
    for name in ['move_all_to_backup','waiting_position']:
        for n in [25000,50000,100000]:
            print(f'| {name} | {n} | {measure(before,name,n):.3f} | {measure(after,name,n):.3f} |')
