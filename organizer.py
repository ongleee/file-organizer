from pathlib import Path
import shutil


folder = Path("test_folder")

CATEGORIES = { #กำหนดว่าไฟล์ไหนอยู่ใน Folder อะไร
    ".jpg": "Images",
    ".png": "Images",
    ".jpeg": "Images",

    ".pdf": "PDF",

    ".mp4": "Videos",

    ".mp3": "Music",

    ".docx": "Documents"
}

def main():
  path = input("Folder: ")

  if not folder.exists() and not folder.is_dir():
    print("not found")
    return

  while True:
    print("1. Organize")
    print("2. Undo")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
      organize(Path(path))

    elif choice == "2":
      undo(Path(path))

    elif choice == "3":
      print("Exiting...")
      break
    else :
      print("Invalid choice. Please try again.")


def undo(folder):
  for file in folder.iterdir():
      if file.is_dir(): #ถ้าเจอ folder 
        for sub_file in file.iterdir(): #เข้าไปใน folder นั้นๆ
            shutil.move(sub_file, folder) #ย้ายไฟล์กลับไปยัง Folder เดิม
            print(f"Moved {sub_file.name} -> {folder.name}") #แสดงชื่อไฟล์ที่ย้ายกลับไปยัง Folder ไหน
        file.rmdir() #ลบ Folder ที่ว่างเปล่า
        print(f"Removed folder: {file.name}") #แสดงชื่อ Folder ที่ถูกลบ



def organize(folder):
  count = 0
  for file in folder.iterdir():
    if file.is_dir():
      continue #ถ้าเป็น Folder ให้ข้ามไป

    extension = file.suffix #นามสกุลไฟล์

    folder_name = CATEGORIES.get(extension, "Others") #ส่ง key ไป เอา value ของ key นั้นๆ ถ้าไม่มี key ให้เป็น Others

    destination = folder / folder_name # สร้าง Path ของ Folder ที่จะย้ายไฟล์ไป
    destination.mkdir(exist_ok=True) # exist_ok=True ถ้ามีอยู่แล้ว ไม่ต้อง Error

    target_path = destination / file.name #สร้าง Path ของไฟล์ที่จะย้ายไป

    if target_path.exists(): #เช็คว่ามีไฟล์อยู่แล้วหรือไม่
      base_name = file.stem # เอาแค่ชื่อไฟล์ (ไม่เอานามสกุล)
      counter = 1

      # วนลูปเช็คไปเรื่อยๆ จนกว่าจะได้ชื่อที่ไม่ซ้ำ
      while target_path.exists():
        new_name = f"{base_name}({counter}){extension}" #สร้างชื่อไฟล์ใหม่ เช่น file(1).jpg, file(2).jpg
        target_path = destination / new_name #สร้าง Path ของไฟล์ที่จะย้ายไป
        counter += 1

    shutil.move(file, target_path) #ย้ายไฟล์ไปยัง Folder ที่กำหนด
    print(f"Moved {file.name} -> {destination.name}") #แสดงชื่อไฟล์ที่ย้ายไปยัง Folder ไหน
    count += 1

  print(f"Moved: {count} files") #แสดงจำนวนไฟล์ที่ย้ายไปแล้ว


if __name__ == "__main__":
    main()
