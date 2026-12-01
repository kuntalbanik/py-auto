import os
import re

# সংখ্যা অনুযায়ী সঠিকভাবে সাজানোর ফাংশন (Natural Sort)
def natural_sort_key(name):
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', name)]

# প্যারেন্ট ডিরেক্টরির সব সাব-ডিরেক্টরি খুঁজে বের করা এবং নাম অনুযায়ী সাজানো
subdirs = sorted(
    [d for d in os.listdir('.') if os.path.isdir(d)],
    key=natural_sort_key
)

for folder in subdirs:
    # আউটপুট ফাইলের নাম হবে সাব-ডিরেক্টরির নামেই (যেমন: FolderName.vtt)
    output_filename = f"{folder}.vtt"
    
    # যদি ফাইলটি সাব-ডিরেক্টরির ভেতরে সেভ করতে চান তবে নিচের লাইনটি ব্যবহার করুন:
    output_path = os.path.join(folder, output_filename)
    
    # আর যদি ফাইলটি প্যারেন্ট ডিরেক্টরিতেই সেভ করতে চান, তবে উপরের লাইনটি কমেন্ট করে নিচেরটি চালু করুন:
    # output_path = output_filename

    # ওই সাব-ডিরেক্টরির ভেতরের সব .vtt ফাইল খুঁজে বের করা (আগের তৈরি আউটপুট ফাইল বাদে)
    vtt_files = [
        f for f in os.listdir(folder) 
        if f.endswith(".vtt") and f != output_filename
    ]
    
    # যদি ফোল্ডারে কোনো .vtt ফাইল না থাকে তবে স্কিপ করবে
    if not vtt_files:
        continue

    # ফাইলের নাম অনুযায়ী (01, 02...) সাজানো
    vtt_files.sort(key=natural_sort_key)

    print(f"\n📂 ফোল্ডার: '{folder}'")
    
    with open(output_path, "w", encoding="utf-8") as outfile:
        outfile.write("WEBVTT\n\n")
        
        for vtt in vtt_files:
            print(f"   └── মার্জ হচ্ছে: {vtt}")
            file_path = os.path.join(folder, vtt)
            
            with open(file_path, "r", encoding="utf-8") as infile:
                for line in infile:
                    # প্রতিটি ফাইলের শুরুর WEBVTT হেডার বাদ দেওয়া হচ্ছে
                    if line.strip().startswith("WEBVTT"):
                        continue
                    outfile.write(line)
            outfile.write("\n")

    print(f"✅ তৈরি হয়েছে: {output_path}")
