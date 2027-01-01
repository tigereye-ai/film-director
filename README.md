# Film Director

短編映像のキャラクター設定、シナリオ、カット割り、生成条件の選択、完成映像の確認を支援する日本語のスキルです。フォーム、チャット、両方の併用を選べます。

## フォームを試す

1. [Film_Settings.html](assets/Film_Settings.html) をダウンロードし、ブラウザで開きます。ファイル単体で使えます。
2. 「まとめて入力」または「チャットと併用」を選びます。併用では、画面で指定した項目だけが依頼文に入ります。
3. 企画と出力条件を選び、「依頼文をコピー」を押して元のチャットに貼り付けます。入力内容は自動送信されません。

標準設定は Magi V2、1080p、30秒、16:9、音声付きです。フォームを開く操作や依頼文の作成で生成サービスへの通信や課金は発生しません。

## チャットでの使い方

[SKILL.md](SKILL.md) と同梱のディレクトリを一緒に取り込み、利用環境で `magi-film-director` を有効にしてください。Git で取得する場合は次のコマンドを使います。

```sh
git clone https://github.com/tigereye-ai/film-director.git magi-film-director
cd magi-film-director
```

> @magi-film-director フォームとチャットを併用したい。夜の港を舞台に、会話のない30秒の短編を企画します。主人公と結末を一緒に考えてください。

- [企画と脚本](references/brief.md) では、決定済みの条件を引き継いで未定の要素を聞き取ります。
- [演出設計](references/direction.md) では、モンタージュ、クレショフ効果、イマジナリーライン、180度・30度ルールをカット割りに反映します。
- [実写質感制作 SOP](references/cinematic-production-sop.md) は素材設計、MAGI-2の生成、質感QA、4K・60fps仕上げ、Instagram Reels用プロンプト、制作記録を通しで管理する手順です。
- [マテリアルディレクション](references/material-direction.md) では工業製品・人物・建築などの素材と照明、反射、微細構造、連続性を設計し、生成後に質感QAを行います。フォームの質感プリセットから指定できます。
- [出力設定](references/selection.md) と [接続確認](references/connections.md) では利用可能なモデルと条件を確認します。動画生成には Higgsfield などの対応サービスとの接続が必要で、料金が発生する場合があります。

## ローカルでの映像確認

Python 3、Pillow、FFmpeg、ffprobe を使用します。リポジトリのルートで、入力動画と新しい出力先を指定します。

```sh
python3 scripts/inspect_film.py input.mp4 review
```

`report.json` で動画の仕様を、`overview.jpg` と `cuts.jpg` で映像とカットの前後を確認します。撮影角度の判定や演出の評価には目視確認が必要です。

フォームの質感設定の回帰テスト（Node.js）：`node tests/material-direction.test.cjs`。
