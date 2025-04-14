import csv
import json

# 입력 파일 경로
input_file = "/Users/jiwoo/Desktop/Project/Accio-Chat/lines/Ron_Weasley.csv"

# 출력 파일 경로
output_file = "/Users/jiwoo/Desktop/Project/Accio-Chat/Ron_Weasley.jsonl"

# 붙이지 말아야 할 기호 (앞에 공백 없어야 함)
no_space_before = {".", ",", "!", "?", ":", ";", "'", '"', "’", "”"}

with open(input_file, 'r', encoding='utf-8') as csv_file, open(output_file, 'w', encoding='utf-8') as jsonl_file:
    reader = csv.reader(csv_file)

    for row in reader:
        sentence = ""
        for i, word in enumerate(row):
            word = word.strip()
            if not word:
                continue

            if i == 0:
                sentence += word
            elif word in no_space_before:
                sentence += word
            elif sentence and sentence[-1] in {"'", '"'}:
                # 바로 앞이 따옴표면 붙임
                sentence += word
            else:
                sentence += ' ' + word

        if sentence:
            json_obj = {"text": sentence}
            jsonl_file.write(json.dumps(json_obj, ensure_ascii=False) + '\n')

print(f"✅ 특수문자 띄어쓰기 제거 포함 변환 완료: {output_file}")
