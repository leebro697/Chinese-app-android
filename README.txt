[APK 만드는 법 - 5분]
1) github.com 가입/로그인 -> 오른쪽 위 + -> New repository -> 이름 zhquiz -> Create
2) "uploading an existing file" 링크 클릭 -> 이 폴더 안의 파일/폴더를 전부 끌어다 놓기
   (www, .github, package.json, capacitor.config.json, make_icons.py, icon.png)
   -> Commit changes
3) 위쪽 Actions 탭 -> Build APK 가 초록색 체크될 때까지 기다리기 (약 5~8분)
4) 완료된 항목 클릭 -> 아래 Artifacts 의 zhquiz-apk 다운로드 -> 압축 풀면 app-debug.apk
5) apk를 폰으로 보내 열기 -> "출처를 알 수 없는 앱 설치" 허용 -> 설치

[참고]
- 문장/앨범/API 키는 앱 전용 내부 저장소에 저장돼요 (브라우저와 별개, 앱 삭제 전까지 유지).
- 앱 삭제 전에 [JSON 내보내기]로 백업하세요. 내보내기를 누르면 공유창이 떠서 드라이브/카톡/파일에 저장할 수 있어요.
- 앱을 수정해 다시 올리려면 www/index.html 만 바꿔 같은 방식으로 커밋하면 새 APK가 만들어져요.
