# Universe Discovery Engine

ระบบค้นพบความรู้ รูปแบบ และความสัมพันธ์ใหม่จากข้อมูลหลายสาขา ตั้งสมมติฐานที่ตรวจสอบได้ ออกแบบและรันการทดลองอย่างทำซ้ำได้ แล้วเปลี่ยนข้อค้นพบที่ผ่านการตรวจสอบเป็นเครื่องมือ ข้อมูล โมเดล หรือผลงานที่ใช้งานจริง

เป้าหมายหลักคือการค้นพบและสร้างสิ่งที่มีประโยชน์ ไม่ใช่ระบบค้นหาลูกค้าหรือระบบสแกนตลาด

## Architecture
อ่าน VISION.md และ UNIVERSE_DISCOVERY_ARCHITECTURE.md สำหรับเป้าหมายและสถาปัตยกรรมหลัก

1. Ingestion — รับข้อมูลสาธารณะจากหลายสาขา โดยเก็บแหล่งที่มาและสิทธิ์การใช้งาน
2. Evidence Store — เก็บข้อมูลดิบและข้อมูลที่แปลงแล้วอย่างตรวจสอบย้อนหลังได้
3. Knowledge Layer — เชื่อมโยงแนวคิด วิธีการ ผลการสังเกต และหลักฐาน
4. Discovery — ตรวจหารูปแบบ ความผิดปกติ ความขัดแย้ง และช่องว่างความรู้
5. Hypothesis — สร้างสมมติฐานที่ทดสอบและหักล้างได้
6. Experiment — ออกแบบการทดลอง มี baseline, controls และงบประมาณ
7. Validation — ทำซ้ำ ทดสอบกับข้อมูลที่กันไว้ และวิเคราะห์ความไว
8. Artifacts — ส่งมอบโค้ด ชุดข้อมูล โมเดล อัลกอริทึม หรือต้นแบบ
9. Learning — บันทึกผลสำเร็จและความล้มเหลวเพื่อกำหนดการค้นคว้ารอบต่อไป

## Existing components

### Scientific experiment core
engine.py เป็น backend การทดลองเชิงจำลองในโดเมน Ising 2D, Potts q=3 และ noisy cellular-automata family (PCA)

คำสั่งที่รองรับ:
- python engine.py plan
- python engine.py work --budget-seconds 600
- python engine.py analyze
- python engine.py verify
- python engine.py status
- python engine.py selftest --quick

เลือกโดเมนด้วย DE_MISSION=ising|potts3|pca ตามที่ engine รองรับ

### Legacy practical scanner
โฟลเดอร์ practical/ มีตัวทดลองเดิมสำหรับสแกน GitHub Issues และ Hacker News เพื่อประเมินปัญหา/ตลาด งานนี้ถูกเก็บไว้เป็นโมดูลรอง ไม่ใช่แกนหลักของ Universe Discovery Engine

Workflow practical-discovery เปลี่ยนเป็น manual-only เพื่อไม่ใช้รอบอัตโนมัติกับการสแกนตลาดที่ไม่ตรงเป้าหมาย

## Current development priority
ดู ROADMAP.md สำหรับลำดับการพัฒนา เป้าหมายถัดไปคือสร้าง evidence/knowledge/hypothesis layer ที่เชื่อมกับ scientific experiment core โดยไม่เขียนทับระบบเดิม

## Engineering rules
- Preserve provenance, content hashes, reproducibility, resumability, and event history.
- Every hypothesis must specify evidence, alternative explanations, and a falsifiable test.
- Every claimed discovery must be compared with a baseline and replicated where feasible.
- Keep raw data immutable; transformations are versioned.
- Respect dataset licenses and source terms.
- No revenue, novelty, or scientific claim without supporting evidence.
