# 実写質感を追求する動画制作 SOP（MAGI-2）

## 目的・適用範囲
工業製品、車両、人物・アンドロイド、都市の質感を、参照素材と映画文法に基づき、再現可能な手順で映像化する。PBR風の演出・生成であり、物理レンダリングエンジンの実測精度を保証しない。

## 1. 制作準備
1. キャラクターや小物の承認済み参照資料を確認。写真・設定画のどの特徴を維持するか記述する。スタイル参照とは分離し、冒頭を完全一致させたい場合だけ開始フレームに指定。
2. 参照資料のライセンス・利用権・送信先を確認。非公開の素材を外部の生成サービスに送信する前に必要な同意を得る。公開Gitへ非公開画像、素材ID、生成ジョブID、署名付きURL、認証情報を入れない。
3. モデル、尺、画角、音声、予算を確定。既定は MAGI-2・1080p・30秒・16:9・音声付き。カタログを実行時に確認する。
4. [マテリアルディレクション](material-direction.md) の工業製品／人物／都市プリセットを選択し、シーン固有の素材を追加。

## 2. ショット設計とプロンプト
次の順序を維持する。英語の自然言語指示が一つの検証例で有効だったが、英語の使用自体による品質向上は比較測定していない。

1. ジャンル、作品尺、画面比率、世界観、キャラクター同一性、衣装と物体の構造を明記。
2. **素材ロック**：各素材による光沢、反射・微細構造の違いを描写。例えば、真珠色セラミック多層塗装の長いクリアコート反射、切削チタンの方向性加工痕、マットなゴム、スモークガラスの角度依存反射。肌・布・硬質外装は質感を分ける。
3. **照明ロック**：物理的な矩形照明、冷色フィル、暖色バウンス、接地影、濡れた床の不完全な反射。照明と反射が移動時に連続的に変わるよう指示。都市のパース、空気遠近、ネオン光源を指定。
4. **形状・時間ロック**：顔、髪、衣装、車体、部品数・車輪、色、向き、手の位置、重心、接触を固定。イマジナリーラインの同じ側、画面方向、カット間の動きの始点・終点を決める。
5. **秒単位の演出**：30秒で7カット程度。カット境界の時刻・画角・カメラ側・移動・音を記述する。過密な動作やカメラ指示は避ける。例：

| 秒 | ショット |
|---|---|
| 0–4 | 28mm低い引き、地下ガレージ、車体の曲面反射 |
| 4–8 | 85mm相当の手元・機構アップ、起動 |
| 8–12 | 同じ軸側の中景、乗り込み、40°程度の位置変更 |
| 12–16 | 35mm相当の低いタイヤトラッキング、発進 |
| 16–21 | ガレージから都市へ、照明変化 |
| 21–26 | 都市の側面トラッキング、奥行きとパララックス |
| 26–30 | 後方3/4の引き、都市の全景 |

6. **抑制条件**：玩具的なプラスチック、不自然な反射、過剰ブルーム、部品の融解・変形、人物の変化、鏡像、ちらつき、浮き、不要な字幕・ロゴを避ける。環境音・同期する効果音のみ、楽曲不要などを明記。

### 汎用プロンプト骨格
```text
[duration] premium cinematic film, [aspect ratio], [world].
Keep the approved character identity and wardrobe, and original object geometry
and construction constant. Reference sheets are identity/style references only.
Material direction: multilayer ceramic paint with clear coat and long highlights;
CNC-machined brushed titanium, fine directional tool marks; satin anodized
metal; matte rubber with defined tread; smoked glass with angle-dependent
reflection; distinct skin, hair and fabric textures.
Light: practical rectangular fixtures, cool fill, restrained warm bounce,
grounded contact shadows, soft imperfect wet-surface reflections, controlled
highlight roll-off, atmospheric depth and coherent moving reflections.
[Timed shots with lens / side of axis / size / action / motion / sound]
No identity drift, shape morphing, texture crawl, flickering highlights,
toy-like plastic, excessive bloom, or disconnected shadows.
Native environmental sound and synchronized effects only unless music or dialogue is requested.
```

## 3. 生成・費用の事前確認
- 現行のモデルIDと入力ロール、解像度・尺・比率・音声の対応を確認。MAGI-2 の検証条件は `model=magi_2, duration=30, resolution=1080p, aspect_ratio=16:9, generate_audio=true, enhance_prompt=false, count=1`。
- 承認済みの人物画像は image reference として一度だけ登録。MAGI-2の実行時スキーマで `image_references` へ変換される場合は見積結果に従う。開始画像や動画参照とは役割を混ぜない。
- 本番パラメータと参照を含む見積もりを行い、予算・承認条件を確認。利用可能なら返却された quote ref で同一条件を送信する。価格は都度確認。
- 生成IDを記録し、同一ジョブのみ状態追跡する。通信エラーや待機中を理由に重複送信しない。完了と実際のメディアの返却を確認後に取得・保存。

## 4. 元映像の品質検証（初回QA）
```sh
python3 scripts/inspect_film.py input.mp4 review-native
```
report.json の実尺・解像度・fps・音声と overview.jpg／cuts.jpg の実画像を確認する。1秒ごとの画像だけで全フレーム検査済みとはしない。FFprobeでコーデックも測定。6つの質感QA項目を0/1/2点または未確認として記録。カット候補と実カット数は同一と断定しない。音声があること・非無音であることと聴感検証は分ける。重大な破綻があれば元映像を保持し、追加費用の確認後に限定修正。

## 5. 4K・60fps仕上げ
- 元映像の合格後、同じ生成ジョブ結果を入力にAIアップスケール。検証例は Bytedance Video Upscale（`bytedance_video_upscale`）の `resolution=4k, fps=60, preset=aigc, model_version=standard`。実行時にスキーマと見積もりを確認。Proは価格差が大きいことがあるため無条件切替しない。
- 4K化・フレーム補間は後処理でありネイティブ生成ではない。アップスケールが元素材、構図、音声を保持したか、同じカット前後と抽出フレームを比較。
- 4K UHD（横）、60fps、H.264/AAC MP4、faststart、動画と音声の実尺を検証。異なる仕様の場合は実測を報告する。
- 元映像と4K版を両方保存する。4K版の完成前でも完成した元映像は独立して納品できる。

## 6. Instagram Reels専用設計
横画面から単純クロップするだけでなく、9:16用に再構成したプロンプトを用意する。例えば15秒、1080p、音声付き（現行モデル対応を確認）。人物・製品の中心を見切れさせず、上下にUI余白を確保。
- 0–2秒：素材反射と起動を接写し、瞬時に内容を伝える。
- 2–5秒：主人公・製品のヒーローショット。
- 5–8秒：発進・照明変化の接写。
- 8–12秒：縦の建築スケールと視差を活かしたトラッキング。
- 12–15秒：都市の引き、冒頭と共通する色・反射でループ感を出す。
- テロップ・タグは投稿時のキャプションに分離。作品名、制作方法、AI生成・後処理仕様を正確に記す。プロンプトのみの依頼で動画を生成しない。

## 7. 制作記録の保存
各成功・失敗の制作について、以下を保存する：
- 企画・採用参照・承認範囲・素材のハッシュ（非公開原本を公開しない）。
- 実行した完全プロンプト、モデルID、リクエスト/実施設定、seedの有無、見積もりと確認済みの請求、生成ID。
- カット表、評価結果、観測したカット候補、元映像と処理版の実測仕様・ファイルハッシュ、成果物リンク。
- 制約・未確認点・改善候補・採用しなかった方法・次回の改良指示。
- SNS向けの縦型プロンプト・説明文。
制作実績と公開できる汎用手順を分離する。個別プロジェクトの素材・ID・全プロンプト・検証画像はアクセス制限された保存先に記録し、Gitには汎用SOPとテンプレートを配置する。seedなしの場合は同一フレームの再生成を保証しない。
