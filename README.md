# เว็บแอปพลิเคชันคำพ้องความหมายและตรวจกลอนแปด

รหัสโครงงาน: BSIT68T2-06-IT04D

โครงสร้างโฟลเดอร์
- `api/synonym/` ส่วนค้นหาคำพ้อง
  - `repository.py` อ่านข้อมูลจากฐานข้อมูล
  - `service.py` ค้นหาคำพ้องและคำแนะนำ
  - `routes.py` API ของคำพ้องและตารางคำศัพท์
- `api/poem/` ส่วนตรวจกลอนแปด
  - `service.py` ตัดพยางค์และตรวจสัมผัส
  - `routes.py` API ตรวจกลอน
- `frontend/` หน้าเว็บ
  - `base.html` โครงหน้าหลักและเมนู
  - `synonym.html` หน้าค้นหาคำพ้อง
  - `dictionary.html` หน้าตารางคำศัพท์
  - `poem.html` หน้าแต่งกลอนแปด
- `static/synonym.css` ตกแต่งหน้าเว็บ

ไฟล์หลัก
- `app.py` รันเว็บแอปพลิเคชัน
- `database_setup.py` สร้างฐานข้อมูล
- `data.csv` และ `synonym.py` ข้อมูลคำพ้อง
- `blacklist.txt` คำที่ตัดออกจากฐานข้อมูล
- `synonyms.db` ฐานข้อมูล SQLite

วิธีรัน
1. ติดตั้งไลบรารี `pip3 install flask pythainlp`
2. รัน `python3 app.py`
3. เปิด http://127.0.0.1:5001
