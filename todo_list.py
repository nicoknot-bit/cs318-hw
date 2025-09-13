#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
โปรแกรม Todo List
ฟีเจอร์:
- เพิ่มงานใหม่ (add)
- ดูรายการทั้งหมด (list)
- ลบงาน (remove)
- ออกจากโปรแกรม (exit)
"""

def main():
    """ฟังก์ชันหลักของโปรแกรม"""
    todo_list = []
    
    print("=== โปรแกรม Todo List ===")
    print("คำสั่งที่ใช้ได้:")
    print("- add <งาน> : เพิ่มงานใหม่")
    print("- list : ดูรายการงานทั้งหมด")
    print("- remove <หมายเลข> : ลบงานตามหมายเลข")
    print("- exit : ออกจากโปรแกรม")
    print("-" * 30)
    
    while True:
        try:
            # รับคำสั่งจากผู้ใช้
            command = input("\nกรุณาใส่คำสั่ง: ").strip()
            
            # แยกคำสั่งและอาร์กิวเมนต์
            parts = command.split(' ', 1)
            cmd = parts[0].lower()
            
            if cmd == "add":
                if len(parts) < 2:
                    print("❌ กรุณาระบุงานที่ต้องการเพิ่ม")
                    continue
                
                task = parts[1]
                todo_list.append(task)
                print(f"✅ เพิ่มงาน '{task}' เรียบร้อยแล้ว")
                
            elif cmd == "list":
                if not todo_list:
                    print("📝 ไม่มีงานในรายการ")
                else:
                    print("\n📋 รายการงานทั้งหมด:")
                    for i, task in enumerate(todo_list, 1):
                        print(f"{i}. {task}")
                        
            elif cmd == "remove":
                if len(parts) < 2:
                    print("❌ กรุณาระบุหมายเลขงานที่ต้องการลบ")
                    continue
                
                try:
                    task_number = int(parts[1])
                    if 1 <= task_number <= len(todo_list):
                        removed_task = todo_list.pop(task_number - 1)
                        print(f"✅ ลบงาน '{removed_task}' เรียบร้อยแล้ว")
                    else:
                        print(f"❌ ไม่พบงานหมายเลข {task_number}")
                except ValueError:
                    print("❌ กรุณาระบุหมายเลขที่ถูกต้อง")
                    
            elif cmd == "exit":
                print("👋 ขอบคุณที่ใช้โปรแกรม Todo List")
                break
                
            else:
                print("❌ คำสั่งไม่ถูกต้อง กรุณาลองใหม่")
                print("คำสั่งที่ใช้ได้: add, list, remove, exit")
                
        except KeyboardInterrupt:
            print("\n\n👋 ขอบคุณที่ใช้โปรแกรม Todo List")
            break
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    main()
