import argparse
import json
from pathlib import Path

from infrastructure.path_resolver import PathResolver
from infrastructure.transcriber import WhisperTranscriber
from usecase.transcribe_usecase import TranscribeUseCase

def save_text(text: str, output_path: str):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def save_json(data, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("file", help="Audio file path")
    parser.add_argument("-o", "--output", default="output.txt")
    parser.add_argument(
        "-f", "--format",
        choices=["txt", "json", "vtt"],
        default="json"
    )

    args = parser.parse_args()
    path = PathResolver.resolve(args.file)

    transcriber = WhisperTranscriber("small")
    usecase = TranscribeUseCase(transcriber)

    result = usecase.execute(str(path))

    if args.output:
        if args.format == "txt":
            save_text(result.to_text(), args.output)
        elif args.format == "json":
            save_json(result.to_json(), args.output)
        elif args.format == "vtt":
            save_text(result.to_vtt(), args.output)
    else:
        print(result)

    print("Done: ", args.output)

if __name__ == "__main__":
    main()
