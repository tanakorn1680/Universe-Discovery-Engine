# Discovery Engine V1.2 → V1.3 (in progress)

เครื่องยนต์ค้นพบแบบ event-sourced ไม่มี LLM ในวงจร ใช้ simulation เป็นผู้ตัดสิน  
เป้าหมายของ V0: ค้นพบ phase transition (Tc, เลขชี้กำลัง) เอง โดยไม่ถูกบอกค่า

> **เป้าหมายสูงสุด** → [VISION.md](VISION.md)  
> **แผนการพัฒนา** → [ROADMAP.md](ROADMAP.md)  
> **Practical Layer** → [practical/](practical/)

## โจทย์ปัจจุบัน

- `ising` : Ising 2 มิติ → `report.md`
- `potts3`: Potts q=3 (held-out) → `report-potts3.md`
- `pca`   : noisy CA family (32 rules) → `report-pca.md`
- `perc`  : 2D site percolation (held-out, V1.3) — กำลังเพิ่ม

## สถานะ V1.3 (2026-12-02)

- ออกแบบและ implement 2D site percolation + null_short แล้ว (local)
- worker.yml อัปเดตให้รวม perc แล้ว
- กำลังจัดการการ push ไฟล์ engine.py ขนาดใหญ่
- เริ่ม scaffold Practical Layer แล้ว (ดู `practical/`)

## เริ่มจากมือถือ (ไม่มีค่าใช้จ่าย)

1. สร้าง repo ใหม่บน GitHub แบบ **Public**
2. เพิ่มไฟล์ `engine.py`, `.github/workflows/worker.yml`, `.gitignore`, `README.md`
3. แท็บ Actions > discovery-worker > Run workflow
4. รอจบ แล้วเปิดรายงานใน repo; รันซ้ำเพื่อให้ระบบเลือกการทดลองรอบถัดไป

## แต่ละรอบทำอะไร

`verify` → `plan` → `work` → `analyze` → commit state กลับเข้า repo

## ความทนทาน

state ทั้งหมดอยู่ใน `state*/events.jsonl` (hash chain, append-only) กับ `state*/artifacts/`

## ทดสอบระบบเอง

```bash
python engine.py selftest
python engine.py selftest --quick
```
