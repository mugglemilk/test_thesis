```text
รหัสโครงงาน: BSIT68T2-06-IT04D
โครงงาน: เว็บแอปพลิเคชันคำพ้องความหมายและตรวจกลอนแปด

โครงสร้างโฟลเดอร์
test_thesis/
├── README.md
├── app.py               ไฟล์หลักสำหรับรันเว็บ
├── database_setup.py    สร้างฐานข้อมูล
├── data.csv             ข้อมูลคำ ชนิดคำ และคำพ้อง
├── synonym.py           ข้อมูลกลุ่มคำพ้องเพิ่มเติม
├── blacklist.txt        คำที่ตัดออกจากฐานข้อมูล
├── synonyms.db          ฐานข้อมูล SQLite
├── api/
│   ├── __init__.py
│   ├── synonym/         ส่วนค้นหาคำพ้อง
│   │   ├── __init__.py
│   │   ├── repository.py    อ่านข้อมูลจากฐานข้อมูล
│   │   ├── service.py       ค้นหาคำพ้องและคำแนะนำ
│   │   └── routes.py        API คำพ้องและตารางคำศัพท์
│   └── poem/            ส่วนตรวจกลอนแปด
│       ├── __init__.py
│       ├── service.py       ตัดพยางค์และตรวจสัมผัส
│       └── routes.py        API ตรวจกลอน
├── frontend/            หน้าเว็บ
│   ├── base.html            โครงหน้าหลักและเมนู
│   ├── synonym.html         หน้าค้นหาคำพ้อง
│   ├── dictionary.html      หน้าตารางคำศัพท์
│   └── poem.html            หน้าแต่งกลอนแปด
└── static/
    └── synonym.css          ตกแต่งหน้าเว็บ

วิธีติดตั้งและรัน
1. pip3 install flask pythainlp
2. python3 app.py
3. เปิด http://127.0.0.1:5001
```
