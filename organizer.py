from pathlib import Path
import shutil


folder = Path("test_folder")

categories = { #กำหนดว่าไฟล์ไหนอยู่ใน Folder อะไร
    ".jpg": "Images",
    ".png": "Images",
    ".jpeg": "Images",

    ".pdf": "PDF",

    ".mp4": "Videos",

    ".mp3": "Music",

    ".docx": "Documents"
}

def organize(folder):

  for file in folder.iterdir():
    if file.is_dir():
      continue #ถ้าเป็น Folder ให้ข้ามไป

    extension = file.suffix #นามสกุลไฟล์

    folder_name = categories.get(extension, "Others") #ส่ง key ไป เอา value ของ key นั้นๆ ถ้าไม่มี key ให้เป็น Others

    destination = folder / folder_name # สร้าง Path ของ Folder ที่จะย้ายไฟล์ไป
    destination.mkdir(exist_ok=True) # exist_ok=True ถ้ามีอยู่แล้ว ไม่ต้อง Error

    shutil.move(file, destination / file.name) #ย้ายไฟล์ไปยัง Folder ที่กำหนด


if __name__ == "__main__":
  organize(Path("test_folder")) #เรียกใช้ฟังก์ชัน organize โดยส่ง Path ของ Folder ที่ต้องการจัดระเบียบ
