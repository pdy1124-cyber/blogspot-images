# blogspot-images

블로그(티스토리·블로그스팟) 표지·본문 이미지 **공개 호스팅** 저장소입니다.
Drive 비공개 링크는 외부 블로그에서 표시되지 않아, 여기에 올린 파일의 raw URL을 본문에 직접 넣습니다.

## URL 규칙

```
https://raw.githubusercontent.com/pdy1124-cyber/blogspot-images/main/<경로>
```

예)
```
https://raw.githubusercontent.com/pdy1124-cyber/blogspot-images/main/covers/2026-11-27/2026-11-27_blog07-banner.jpg
```

## 폴더 규칙

| 경로 | 용도 |
| --- | --- |
| `covers/YYYY-MM-DD/YYYY-MM-DD_blogNN-banner.jpg` | 표지(대표이미지) · 1920×1080 |
| `covers/YYYY-MM-DD/YYYY-MM-DD_blogNN-infographic.jpg` | 본문 `{{IMG_1}}` 자리 인포그래픽 · 1080×1920 |

- `NN`은 그날 발행 슬롯 번호(`04`·`07`·`12`·`18` 등).
- 파일명은 영문·숫자·`-`·`_`만 씁니다(한글·공백 금지).
- 브랜치: `main`

## 인포그래픽 문구 규칙

숫자·기간·기관명은 해당 글 본문의 문장을 그대로 옮깁니다. (2026-12-31: 「30초 요약」 같은 요약 박스는 폐지 — 원칙은 `blog-backup-publisher/templates/blog-post-rules.md`)
새 사실을 만들지 않고, 본문에 없는 내용은 넣지 않습니다.

## 생성 스크립트

`scripts/make_covers.py` — 저장소 루트에서 실행하면 `covers/<날짜>/`에 배너와 인포그래픽을 만듭니다.
(`POSTS` 목록의 제목·요약 문구만 그날 글로 바꿔 실행)

```bash
python3 scripts/make_covers.py
```

## Drive 미러 (매일 06:10 동기화)

Google Drive `blogspot-images` 폴더(`pdy1124@gmail.com`, 폴더 ID `1eEQ5GWX-IC86zWKjjwNE17nBV95WNEzK`)의 표지·인포그래픽을 이 저장소로 매일 06:10 동기화합니다.

| 항목 | 규칙 |
| --- | --- |
| 경로 | 파일명이 `YYYY-MM-DD`로 시작하면 `covers/YYYY-MM-DD/`, 날짜가 없으면 `covers/` 바로 아래 |
| 파일명 | **드라이브 원본 이름·확장자 그대로**(변환·리네임 없음). URL이 드라이브 원본과 1:1로 맞습니다 |
| 같은 이름·다른 내용 | 수정시각이 오래된 것부터 `_v1`, `_v2` … 접미사 |
| 동기화 대장 | `MIRROR_MANIFEST.json` — 드라이브 file id·이름·md5·크기·저장 경로 |
| 실행 | 대장의 md5와 저장소 파일 md5를 비교해 **신규·변경분만** 올립니다 |

위 폴더 규칙 표의 `covers/YYYY-MM-DD/YYYY-MM-DD_blogNN-banner.jpg` 표기는 12-02 이전 수동 제작분(`scripts/make_covers.py` 산출물)의 규칙입니다. Drive에서 넘어온 미러 파일은 원본 이름·확장자를 유지합니다.

## 표지 사용 규칙

- 티스토리: 대표이미지 + 본문 첫 이미지로 banner, `{{IMG_1}}` 자리에 infographic.
- 블로그스팟: 본문 최상단에 banner, `{{IMG_1}}` 자리에 infographic.
- 이미지는 AI로 만든 도표·타이포 표지이며 사실 근거 자료가 아니라는 안내 문구는 기존과 같이 본문에 남깁니다.
