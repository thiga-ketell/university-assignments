
# ============================================================
# ファイル名: caesar_cipher.py
# 作成日時: 2026-11-10 22:10:07 (JST)
#
# 概要:
#   カタカナを対象としたシーザー暗号を実装する．
#   任意の整数鍵で暗号化・復号を行い，復号結果が平文と一致するか確認する．
#   実行結果は，指定がなければsrc/に，--outputで指定したディレクトリに保存する．
#
# コンパイル方法:
#   Pythonのためコンパイル不要．
#
# 実行方法:
#   リポジトリの課題ディレクトリで次を実行する．
#   python3 src/caesar_cipher.py
#   python3 src/caesar_cipher.py --output results
# ============================================================

import argparse
from pathlib import Path


# カタカナの文字集合．末尾の「ー」の次は「ア」に戻る．
KATAKANA = (
    "アイウエオ"
    "カキクケコ"
    "サシスセソ"
    "タチツテト"
    "ナニヌネノ"
    "ハヒフヘホ"
    "マミムメモ"
    "ヤユヨ"
    "ラリルレロ"
    "ワヲン"
    "ガギグゲゴ"
    "ザジズゼゾ"
    "ダヂヅデド"
    "バビブベボ"
    "パピプペポ"
    "ヴ"
    "ァィゥェォ"
    "ャュョ"
    "ッ"
    "ヮヵヶ"
    "ー"
)


def transform(text: str, key: int) -> str:
    """文字列を鍵の分だけ右方向にシフトする．"""
    result = []

    for char in text:
        if char not in KATAKANA:
            raise ValueError(f"使用対象外の文字: {char!r}")

        current_index = KATAKANA.index(char)
        new_index = (current_index + key) % len(KATAKANA)
        result.append(KATAKANA[new_index])

    return "".join(result)


def encrypt(plaintext: str, key: int) -> str:
    """平文を暗号化する．"""
    return transform(plaintext, key)


def decrypt(ciphertext: str, key: int) -> str:
    """暗号文を復号する．"""
    return transform(ciphertext, -key)


def create_result_text(
    key: int,
    plaintext: str,
    ciphertext: str,
    decrypted_text: str,
) -> str:
    verification = decrypted_text == plaintext
    katakana_display = chr(10).join(
        KATAKANA[index:index + 25]
        for index in range(0, len(KATAKANA), 25)
    )

    lines = [
        "=" * 50,
        "             Caesar Cipher Result",
        "",
        "[使用文字]",
        f"カタカナ:\n{katakana_display}",
        "",
        "[鍵]",
        str(key),
        "",
        "[平文]",
        plaintext,
        "",
        "[暗号文]",
        ciphertext,
        "",
        "[平文（復号後）]",
        decrypted_text,
        "",
        "[検証結果]",
        f"一致: {verification}",
        "=" * 50,
        "",
    ]

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="カタカナを対象としたシーザー暗号")
    parser.add_argument(
        "--output",
        default=None,
        metavar="DIR",
        help="結果ファイルの出力先（既定: src/。相対パスは課題ディレクトリ基準）",
    )
    args = parser.parse_args()

    print("シーザー暗号")
    print("使用可能: カタカナ")
    print()

    try:
        key = int(input("鍵（整数）を入力: "))
        plaintext = input("平文を入力: ")

        ciphertext = encrypt(plaintext, key)
        decrypted_text = decrypt(ciphertext, key)

    except ValueError as error:
        print(f"入力エラー: {error}")
        return

    result_text = create_result_text(
        key,
        plaintext,
        ciphertext,
        decrypted_text,
    )

    # 引数なしならスクリプトと同じsrc/へ，指定時は課題ディレクトリを基準に保存する．
    script_dir = Path(__file__).resolve().parent
    assignment_dir = script_dir.parent
    result_dir = script_dir if args.output is None else Path(args.output)
    if args.output is not None and not result_dir.is_absolute():
        result_dir = assignment_dir / result_dir
    result_dir.mkdir(parents=True, exist_ok=True)

    result_path = result_dir / "caesar_cipher_result.txt"
    result_path.write_text(result_text, encoding="utf-8")

    print()
    print(result_text)
    print(f"出力ファイル名: {result_path.name}")


if __name__ == "__main__":
    main()
