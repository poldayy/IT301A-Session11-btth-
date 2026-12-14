# Phòng thi thử trực tuyến
Python 3.10+. Bản tham khảo dựng lại từ đề, không phải starter gốc.

Chạy trong thư mục starter:

    python -m pip install -r requirements.txt
    python phong_thi.py
    python -m pytest -q test_phong_thi.py
    python -m pytest -q test_ai_phong_thi.py
    python do_thoi_gian.py

Kiểm thử bản lỗi trên PowerShell:

    $env:TEST_BEFORE='1'
    python -m pytest -q test_ai_phong_thi.py
    Remove-Item Env:TEST_BEFORE

Phần A/B được AI viết nên không phù hợp quy định AI-0. Cần đối chiếu starter thật và tự hoàn thiện trước khi nộp.
