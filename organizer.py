import os
import shutil

# 정리할 대상 폴더의 이름
folder_path = os.path.expanduser('~/Downloads')

# 폴더 이름과 그 폴더에 들어갈 파일 확장자들
extensions = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.heic', '.svg'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx', '.key', '.hwp', '.hwpx', '.csv'],
    'Videos': ['.mp4', '.mkv', '.mov'],
    'Archives': ['.zip', '.tar', '.gz', '.dmg', '.rar'],
    'Code': ['.ipynb', '.cpp', '.c', '.java', '.js', '.dart', '.html', '.css', '.py']
}


# 폴더 안의 모든 파일을 하나씩 확인하기
for filename in os.listdir(folder_path):
    # 파일의 전체 주소 만들기 (예: TestFolder/cat.png)
    file_path = os.path.join(folder_path, filename)
    
    # 폴더가 아닌 '파일'일 때만 작업하기
    if os.path.isfile(file_path):
        # 파일 이름과 확장자를 반으로 쪼개기
        name, ext = os.path.splitext(filename)
        
        # 혹시 모를 대문자 확장자(.PNG 등)를 소문자로 통일
        ext = ext.lower()

# 기본적으로 이사 갈 폴더를 'Others'로 설정해두기
        target_folder = 'Others'
        
        # 우리가 만든 사전(extensions)을 하나씩 확인하기
        for category, ext_list in extensions.items():
            if ext in ext_list:
                target_folder = category  # 앗, 찾았다! 목표 폴더 이름 업데이트
                break  # 찾았으니까 더 이상 안 찾아도 됨!
        
        # 이사 갈 새 폴더의 전체 주소 만들기 (예: TestFolder/Images)
        target_path = os.path.join(folder_path, target_folder)
        
        # 만약 새 폴더가 없다면 만들기 (exist_ok=True는 이미 폴더가 있으면 에러 없이 넘어가라는 뜻)
        os.makedirs(target_path, exist_ok=True)
        
        # 파일 옮기기! (원래 주소 -> 새 주소)
        shutil.move(file_path, os.path.join(target_path, filename))
        
        print(f"[{filename}] -> {target_folder} 폴더로 이동 완료! 🚀")