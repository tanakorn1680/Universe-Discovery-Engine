# Roadmap: จาก Scientific Discovery Engine สู่ Practical Autonomous Discovery & Innovation Engine

## สถานะปัจจุบัน (V1.2 → V1.3 in progress)

- Event-sourced discovery engine ที่ค้นหา phase transition ใน Ising 2D, Potts q=3 และ noisy cellular automata
- ไม่มี LLM ในวงจรหลัก (ใช้ simulation เป็นผู้ตัดสิน)
- Hash-chained log + content-addressed artifacts → resume ได้แม้ process ถูก kill
- ผ่าน self-test: null battery, planted law, known-answer, crash-resume, second-engine consistency
- รายงานผลพร้อม CI และ assumption ledger ที่ชัดเจน

### ความคืบหน้า V1.3 (เริ่มแล้ว 2026-12-02)

- [x] ออกแบบ mission ใหม่: **2D Site Percolation** (held-out)
- [x] Implement sim_perc / sim_perc_ref (Union-Find)
- [x] เพิ่ม null_short (surrogate ที่รักษา short-range correlation)
- [x] ขยาย selftest ข้อ 11-12
- [x] อัปเดต worker.yml ให้รวม perc
- [ ] Push engine.py เวอร์ชันสมบูรณ์ (ติดปัญหาขนาดไฟล์ตอนอัปโหลดผ่าน connector — ไฟล์พร้อมใน local)
- [ ] รัน selftest + worker รอบแรกของ perc

## เป้าหมายระยะสั้น (V1.x – V2)

1. **ขยาย mission ใหม่** ที่ยังอยู่ในกรอบ simulation/scientific discovery
   - [x] 2D site percolation (กำลังทำ)
   - [ ] โมเดลอื่น ๆ (XY model, spin glasses, percolation variants)
   - [ ] การค้นหา observable เอง (ไม่ใช่ชุด moment ที่ hard-code)
   - [ ] Clean-room R2/R3 สำหรับ reference engines

2. **ปรับปรุง robustness**
   - [x] Surrogate null models ที่รักษา short-range correlation (null_short)
   - [ ] Multi-seed / multi-size scaling ที่เข้มงวดขึ้น
   - [ ] Automated experiment design ที่ดีขึ้น (Bayesian / information-theoretic)

## เป้าหมายระยะกลาง (V3 – Practical Layer) — เริ่ม scaffold แล้ว

เริ่มเพิ่มชั้นที่เชื่อมกับโลกจริง โดยยังคงหลักการ event-sourced + measurable impact:

1. **Discover จากข้อมูลสาธารณะ**
   - ดึงปัญหาจาก GitHub issues, arXiv, Reddit, Stack Overflow, patent databases, open datasets
   - จัดอันดับตาม frequency, severity, และช่องว่างของ solution ที่มีอยู่

2. **Evaluate Opportunities**
   - เกณฑ์: มีคนต้องการจริงหรือไม่, มี solution เดิมดีพอหรือยัง, ต้นทุน vs ผลประโยชน์, ความเป็นไปได้ด้วยทรัพยากรปัจจุบัน

3. **Design & Build**
   - สร้าง prototype ที่รันได้จริง (script, library, small service, dataset pipeline)
   - ใช้ code generation + test + measure loop ที่คล้ายกับ loop ปัจจุบัน

4. **Measure Impact**
   - วัดผลด้วย metric ที่ชัดเจน (เวลาที่ประหยัด, ความแม่นยำที่เพิ่มขึ้น, cost reduction, adoption)
   - เก็บผลการทดลองกลับเข้า knowledge base

## เป้าหมายระยะยาว

ระบบที่สามารถ:

- เลือกปัญหาจากหลักฐานในโลกจริง
- ออกแบบและสร้างเครื่องมือ/ผลิตภัณฑ์/บริการที่ใช้งานได้
- ทดสอบและวัดผลกระทบจริง
- เรียนรู้และปรับปรุงกระบวนการค้นหา/พัฒนาเอง
- มนุษย์ยังคงมีอำนาจอนุมัติและควบคุมส่วนที่มีความเสี่ยงสูง

## หลักการที่ต้องรักษาไว้

- **ประโยชน์จริงมาก่อนความซับซ้อนของเทคโนโลยี**
- **ผลลัพธ์ต้องตรวจสอบได้** (ไม่ใช่แค่รายงานแนวคิด)
- **Event-sourced / append-only knowledge** เพื่อให้ทุกการตัดสินใจย้อนกลับได้
- **Assumption ledger ชัดเจน** ทุกข้อสรุปต้องระบุ assumption
- **Human oversight** สำหรับการกระทำที่มีผลกระทบภายนอก

---

อัปเดตล่าสุด: 2026-12-02
