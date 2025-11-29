import argparse, pathlib, sys, requests, json
from config import IAM_TOKEN, FOLDER_ID

parser = argparse.ArgumentParser(description="Simple text file translator app that uses Yandex Cloud API")
parser.add_argument("filepath", type=pathlib.Path, help="Path to the file with the text to be translated")
parser.add_argument("-o", "--out", 
                    type=pathlib.Path, 
                    help=
                    "Path to save the translated file. Without this option, " \
                    "the translation will be saved in the same directory as original file, " \
                    "but with prefix `translated_`")
parser.add_argument("-q", "--quiet", action="store_true", help="Hide console output")
args = parser.parse_args()

filepath: pathlib.Path = args.filepath 
if not filepath.exists():
    print(f"File {filepath} does not exist")
    sys.exit(1)

text = ""
with open(filepath, "rt", encoding="utf-8") as f:
    lines = f.readlines()
    text = "".join(lines)
    if len(text) == 0:
        print(f"File {filepath} is empty")
        sys.exit(1)

# Параметры для аутентификации с помощью IAM-токена:    
target_language = "ru"
body = {
    "targetLanguageCode": target_language,
    "texts": [text],
    "folderId": FOLDER_ID,
}
headers = {
    "Content-Type": "application/json",
    # Параметры для аутентификации с помощью IAM-токена:
    "Authorization": "Bearer {0}".format(IAM_TOKEN)
}
response = requests.post(
    "https://translate.api.cloud.yandex.net/translate/v2/translate",
    json=body,
    headers=headers,
)
result = response.json()["translations"][0]["text"]
if not args.quiet: 
    print(f"Original text:\n{text}")
    print(f"Translated text:\n{result}")

result_filepath = filepath.parent / f"translated_{filepath.name}" if not args.out else args.out
with open(result_filepath, "wt", encoding="utf-8") as f:
    f.writelines(result)
