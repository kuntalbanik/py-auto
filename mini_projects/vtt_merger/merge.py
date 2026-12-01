import glob
import re

output_file = "merged_subtitles.vtt"

def natural_sort_key(filename):
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', filename)]

# আউটপুট ফাইল বাদ দিয়ে বাকি সব .vtt ফাইল নেওয়া হচ্ছে
vtt_files = sorted([f for f in glob.glob("*.vtt") if f != output_file], key=natural_sort_key)

with open(output_file, "w", encoding="utf-8") as outfile:
    outfile.write("WEBVTT\n\n")
    
    for file in vtt_files:
        with open(file, "r", encoding="utf-8") as infile:
            for line in infile:
                if line.strip().startswith("WEBVTT"):
                    continue
                outfile.write(line)
        outfile.write("\n")

print("ফাইলগুলো এই ক্রমে মার্জ হয়েছে:")
for f in vtt_files:
    print(" ->", f)
