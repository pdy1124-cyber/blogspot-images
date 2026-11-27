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

숫자·기간·기관명은 해당 글 본문(주로 「30초 요약」)의 문장을 그대로 옮깁니다.
새 사실을 만들지 않고, 본문에 없는 내용은 넣지 않습니다.

## 생성 스크립트

`scripts/make_covers.py` — 저장소 루트에서 실행하면 `covers/<날짜>/`에 배너와 인포그래픽을 만듭니다.
(`POSTS` 목록의 제목·요약 문구만 그날 글로 바꿔 실행)

```bash
python3 scripts/make_covers.py
```

## 표지 사용 규칙

- 티스토리: 대표이미지 + 본문 첫 이미지로 banner, `{{IMG_1}}` 자리에 infographic.
- 블로그스팟: 본문 최상단에 banner, `{{IMG_1}}` 자리에 infographic.
- 이미지는 AI로 만든 도표·타이포 표지이며 사실 근거 자료가 아니라는 안내 문구는 기존과 같이 본문에 남깁니다.
