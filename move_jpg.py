import os
import shutil

def move_jpg_files(source_folder, destination_folder):
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    moved_files = 0
    skipped_files = 0

    for file in os.listdir(source_folder):
        if file.lower().endswith(".jpg"):
            src_path = os.path.join(source_folder, file)
            dest_path = os.path.join(destination_folder, file)
            
            try:
                shutil.copy2(src_path, dest_path)  # copy instead of move (safer)
                os.remove(src_path)  # manually delete after copy
                moved_files += 1
            except PermissionError:
                print(f"❌ Skipped (permission denied): {file}")
                skipped_files += 1
            except FileNotFoundError:
                print(f"❌ Skipped (file missing): {file}")
                skipped_files += 1
            except Exception as e:
                print(f"❌ Error with {file}: {e}")
                skipped_files += 1

    print(f"\n✔ Successfully moved: {moved_files}")
    print(f"⚠ Skipped files: {skipped_files}")
    print(f"📁 Saved in: {destination_folder}")

# -------- MAIN --------
source = input("Enter source folder path: ")
destination = input("Enter destination folder path: ")

move_jpg_files(source, destination)
