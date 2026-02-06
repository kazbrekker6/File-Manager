import os
import shutil
import pandas as pd
import matplotlib.pyplot as plt

# Scan Directory and Collect Data
def scan_directory(path):
    data = []

    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            size = os.path.getsize(file_path)
            ext = os.path.splitext(file)[1] or "NO_EXT"

            data.append({
                "File Name": file,
                "Extension": ext,
                "Size (KB)": round(size / 1024, 2),
                "Path": file_path
            })

    return pd.DataFrame(data)

# Show Data Summary
def show_summary(df):
    print("\n📊 File Summary")
    print("----------------")
    print("Total files:", len(df))
    print("Total size (MB):", round(df["Size (KB)"].sum() / 1024, 2))

    print("\nTop 5 Largest Files:")
    print(df.sort_values("Size (KB)", ascending=False).head())

# File Type Analysis
def file_type_analysis(df):
    print("\n📁 File Type Count:")
    print(df["Extension"].value_counts())

# Plot File Distribution
def plot_file_types(df):
    df["Extension"].value_counts().plot(kind="bar")
    plt.title("File Type Distribution")
    plt.xlabel("Extension")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

# Organize Files by Extension
def organize_files(path, df):
    for _, row in df.iterrows():
        ext = row["Extension"].replace(".", "")
        dest_dir = os.path.join(path, ext)

        os.makedirs(dest_dir, exist_ok=True)
        try:
            shutil.move(row["Path"], dest_dir)
        except:
            pass

    print("✅ Files organized by extension")

# Delete Large Files
def delete_large_files(df, threshold_kb):
    large_files = df[df["Size (KB)"] > threshold_kb]

    for _, row in large_files.iterrows():
        os.remove(row["Path"])

    print(f"🗑 Deleted {len(large_files)} files larger than {threshold_kb} KB")

# Main Menu
def main():
    path = input("Enter directory path: ")

    if not os.path.exists(path):
        print("❌ Invalid path")
        return

    df = scan_directory(path)

    while True:
        print("\n📁 File Manager")
        print("1 ➜ Show Summary")
        print("2 ➜ File Type Analysis")
        print("3 ➜ Plot File Distribution")
        print("4 ➜ Organize Files by Type")
        print("5 ➜ Delete Large Files")
        print("6 ➜ Exit")

        choice = input("Choose option: ")

        if choice == "1":
            show_summary(df)
        elif choice == "2":
            file_type_analysis(df)
        elif choice == "3":
            plot_file_types(df)
        elif choice == "4":
            organize_files(path, df)
        elif choice == "5":
            size = float(input("Delete files larger than (KB): "))
            delete_large_files(df, size)
        elif choice == "6":
            print("👋 Exiting File Manager")
            break
        else:
            print("❌ Invalid choice")

main()
