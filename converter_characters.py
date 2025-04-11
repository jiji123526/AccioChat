import pandas as pd
import re
import os

# 1. CSV 파일 경로
file_path = '/Users/jiwoo/Desktop/Project/AccioChat/harry_potter_characters_with_dialogues.csv'

# ✅ 2. 저장할 경로 지정 (원하는 절대경로 또는 상대경로로 설정)
output_folder = '/Users/jiwoo/Desktop/Project/AccioChat/lines'  # ← 여기를 원하는 경로로 바꿔줘!

# 폴더 없으면 생성
os.makedirs(output_folder, exist_ok=True)

# 3. CSV 로딩
df = pd.read_csv(file_path)

# 4. 문장 분리 및 단어/기호 분리 함수 정의
def split_dialogue_into_token_lists(dialogue):
    sentences = re.split(r'(?<=[.!?])\s+', dialogue.strip())
    results = []
    for sentence in sentences:
        tokens = re.findall(r'\w+|[^\w\s]', sentence)
        if tokens:
            results.append(tokens)
    return results

# 5. 캐릭터별 저장
for character in df['Character Name'].unique():
    # 해당 캐릭터의 대사 추출
    character_dialogues = df[df['Character Name'] == character]['Dialogue']
    
    all_tokenized_sentences = []
    for line in character_dialogues:
        all_tokenized_sentences.extend(split_dialogue_into_token_lists(str(line)))

    # 비어있지 않다면 저장
    if all_tokenized_sentences:
        df_output = pd.DataFrame(all_tokenized_sentences)
        # 파일 이름 지정
        file_name = character.replace(" ", "_") + ".csv"
        output_path = os.path.join(output_folder, file_name)
        df_output.to_csv(output_path, index=False, header=False)

print(f"✅ 저장 완료! 파일들은 여기에 저장됨: {output_folder}")
