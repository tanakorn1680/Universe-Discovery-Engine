# Practical Discovery & Innovation Engine

ระบบค้นหาปัญหาและโอกาสจากข้อมูลจริง ประเมินหลักฐาน คัดเลือกแนวทางแก้ไข และพัฒนาต้นแบบที่สร้างประโยชน์ได้จริง โดยเก็บประวัติการทดลองให้ตรวจสอบย้อนหลังได้

> Repository name ที่แนะนำ: `Practical-Discovery-Innovation-Engine`

## ขอบเขตระบบ

### Practical Discovery Layer — งานหลักในปัจจุบัน

- ค้นหาปัญหาจาก GitHub Issues และ Ask HN
- สแกนเรื่องเล่าสาธารณะบน Hacker News ที่มีสัญญาณการจ่ายเงิน การค้นหาซอฟต์แวร์ทดแทน และการเปรียบเทียบราคา โดยแยกเป็น market leads ไม่ปะปนกับหลักฐานการซื้อจริง
- กรองข้อมูลรบกวน ตรวจสถานะ GitHub และเก็บ provenance ของแต่ละแหล่ง
- ประเมินช่องว่าง ความเป็นไปได้ และผลกระทบ โดยไม่ใช้จำนวนคอมเมนต์เป็นคะแนนความต้องการซื้อ
- สกัดสัญญาณปัญหาและจัดกลุ่มรายการที่อาจซ้ำกัน เพื่อให้มนุษย์ตรวจสอบ
- บันทึกผลรอบการค้นหา รายงาน และ hash-chained event history

เริ่มดูผลล่าสุดที่ [`practical/knowledge/latest.md`](practical/knowledge/latest.md) และสัญญาณตลาดเบื้องต้นที่ [`practical/knowledge/market_signals_latest.md`](practical/knowledge/market_signals_latest.md) เกณฑ์ตรวจสอบโอกาสที่ [`practical/knowledge/OPPORTUNITY_VALIDATION.md`](practical/knowledge/OPPORTUNITY_VALIDATION.md) และแบบบันทึกหลักฐานตลาดที่ [`practical/knowledge/MARKET_VALIDATION.md`](practical/knowledge/MARKET_VALIDATION.md)

### Scientific Discovery Core — งานวิจัย/การทดลองเดิม

- Ising 2D, Potts q=3 และ noisy cellular-automata experiments
- event-sourced state, resumable runs และรายงานผลการทดลอง
- ดูรายละเอียดได้ใน [`VISION.md`](VISION.md), [`ROADMAP.md`](ROADMAP.md) และรายงาน `report*.md`

## วงจรการทำงานเป้าหมาย

`Discover → Verify → Evaluate → Validate → Prototype → Test → Measure → Learn`

ปัจจุบันระบบทำงานอัตโนมัติในขั้นค้นหาและประเมินเบื้องต้น ส่วนการยืนยันตลาด การเลือกสร้าง การติดต่อบุคคลภายนอก การซื้อ และการ deploy ต้องผ่านการตรวจสอบ/อนุมัติจากมนุษย์

## การรัน Practical Layer

GitHub Actions workflow: **practical-discovery** (ทำงานตามกำหนดเวลาและสั่งรันเองได้)

ทดสอบในเครื่อง:

```bash
python -m py_compile practical/discover/*.py practical/evaluate/*.py practical/run_cycle.py
python practical/evaluate/selftest_market_validation.py
python practical/discover/selftest_verify.py
python practical/discover/selftest_hackernews.py
python practical/evaluate/selftest_score.py
python practical/evaluate/selftest_problem_evidence.py
python practical/evaluate/selftest_problem_clusters.py
python practical/evaluate/selftest_cycle.py
```

## หลักการสำคัญ

- คะแนนเป็น heuristic สำหรับจัดลำดับตรวจสอบ ไม่ใช่หลักฐานความต้องการของตลาด
- การพบข้อความคล้ายกันไม่ใช่การยืนยันปัญหาอย่างอิสระ
- GitHub และ Ask HN ไม่ใช่ตัวแทนผู้ใช้หรือตลาดทั้งหมด
- ไม่สร้างประมาณการรายได้โดยไม่มีสมมติฐานผู้ซื้อ ราคา และ conversion ที่ระบุชัด
- ไม่มี auto-merge, auto-deploy, auto-purchase หรือการติดต่อภายนอกโดยอัตโนมัติ
