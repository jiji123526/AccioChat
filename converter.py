import pandas as pd
import json
import os
import re

def create_per_sentence_jsonl(
    csv_path="/Users/jiwoo/Desktop/Project/AccioChat/harry_potter_characters_with_dialogues.csv",
    output_dir="/Users/jiwoo/Desktop/Project/AccioChat/jsonl_output"
):
    # CSV 불러오기
    df = pd.read_csv(csv_path)

    # 출력 디렉토리 생성
    os.makedirs(output_dir, exist_ok=True)

    # 캐릭터별로 그룹화
    grouped = df.groupby("Character Name")

    for character, group in grouped:
        file_name = character.replace(" ", "_") + ".jsonl"
        output_path = os.path.join(output_dir, file_name)

        with open(output_path, "w", encoding="utf-8") as f:
            for dialogue in group["Dialogue"].dropna():
                # 대사를 문장 단위로 분할 (. ! ? 기준)
                sentences = re.split(r'(?<=[.!?])\s+', dialogue.strip())

                for sentence in sentences:
                    sentence = sentence.strip()
                    if not sentence:
                        continue
                    item = {
                        "messages": [
                            {"role": "system", "content": f"You are {character} from Harry Potter."},
                            {"role": "user", "content": "Say something."},
                            {"role": "assistant", "content": sentence}
                        ]
                    }
                    f.write(json.dumps(item, ensure_ascii=False) + "\n")

        print(f"✅ {character}: {len(group)}개의 대사에서 {file_name} 생성 완료")

# 실행
create_per_sentence_jsonl()
