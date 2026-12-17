# カット割りと演出の実例

## 一行ずつ書く設計表

「主人公が何を見て、何を選び、最後に何が変わるか」を一文にする。各行に時刻、画角、カメラ位置、画面内の向き、動きの始点と終点、音を入れる。軸の両側を区別するために「川側／遊歩道側」のような場所の名前を使う。左右は画面を見ている観客からの向き、右手・左手は人物自身の手を指す。

## 例1　月に舞う桜

一人の踊り手が、扇にとまった花びらを水面へ送る。顔のアップを繰り返して、見守る気持ちから別れの余韻への変化を観客に委ねる。下表は演出案。実際の映像の秒数や角度は生成後に確認する。

| 秒 | 画角・位置 | 動き・視線 | 音 |
|---|---|---|---|
| 0–5 | 正面の全身、遊歩道側を基準0° | 右手の扇は画面左。左にすり足で進み扇を下げる | 川音と琴 |
| 5–9 | 同じ側から約40°移動、腰上 | 下げる軌道を継ぎ、扇に花びらが乗る | 衣擦れ |
| 9–12 | 基準位置から顔の寄り | 顔を画面右に置き、左下を見る。表情を抑える | 琴の余韻 |
| 12–16 | 扇の先の接写、水面へ追う | 右手の手首が傾き、一片が水面の月に触れる | 着水音 |
| 16–19 | 9秒の顔と同じ構図、光、視線 | 表情を保ち、最後に一度まばたきする | 川音だけ |
| 19–26 | 同じ側から約45°、低い全身 | 左に二歩。右手で扇を弧状に上げ、袖が遅れて追う | 琴が戻る |
| 26–30 | 基準位置の引き | 上げる動きをつないで静止。花びらだけが流れる | 一音を残す |

構図を比べるときは、一度目の顔、花びらが水面に触れる瞬間、二度目の顔を順に取り出す。視線の向きと表情が保たれ、水面の出来事だけで意味の変化が伝わるかを見る。別の作品ではこの例の人物や衣装、舞台をすべて今回の素材に合わせて置き換える。

### 生成用の記述例

```text
Open on the supplied still in motion. One adult android dancer, consistent face, black floral kimono, articulated legs, one luminous fan in her anatomical right hand on screen left. Keep her eyeline down-left. Film from the promenade side throughout, river behind her. Photographic moonlit night, tactile silk, restrained movement. Seven timed shots with clean cuts.
0–5s Front wide. Glide left as the open fan descends. Sleeves follow with weight.
5–9s Cut 40 degrees along the same side to waist-up. Continue the lowering arc. One petal rests on the fan.
9–12s Tight portrait from the initial camera side. Face on right third, neutral gaze down-left.
12–16s Eyeline insert. Her wrist tips. Follow the petal from the fan to the moon reflected on water. A single ripple.
16–19s Return to the same portrait, identical light and expression. Hold, then blink once.
19–26s Low full shot 45 degrees along the same side. Two measured steps left, raise the fan in one crescent.
26–30s Match that lift into the original wide, finish the pose and hold for two seconds.
River ambience, sparse koto, silk rustle. One water sound at contact. Let music drop out on the second portrait. No speech, lettering, mirrored shots or changes of costume.
```

## 例2　改札で鍵を返す二人

12秒、縦画面、実写、無音。駅のホーム側から二人を撮る。Aは画面左で右向き、Bは画面右で左向き。Aの右手に鍵を一本だけ置く。縦画面は顔と鍵の高さを近づけて、画面の上下端で手を切らない。

- 0–3秒　やや引いた二人の斜めの構図で、Aが鍵を差し出す。Bは手を出さない。
- 3–5秒　Bが画面左下を見る。A越しに撮る。Bの目の高さを次の視線と合わせる。
- 5–8秒　鍵とAの手の寄り。Bの左手が画面右から入り、鍵ごとAの指を閉じさせる。
- 8–10秒　同じ位置のBの顔に戻る。目を上げてAを見る。
- 10–12秒　最初の二人の構図に戻る。鍵はAの右手に残り、Bは一歩下がる。

別人への切り返しに30°を機械的に当てはめない。人物の視線、手の入り方、鍵の持ち主で連続性を確かめる。

## 例3　追跡から室内へ

走者と追手の進行はともに画面右。扉を右奥に置く。足の接地、同じ手でのノブの回転、扉が同じ蝶番を軸に開く様子をつなぐ。入室をワイドで見せ、通過後に振り向く顔へ切る。方向転換が必要なら、廊下の角を曲がる体と進路が一緒に見えるショットで新しい軸を定める。移動前後で着替えや持ち替えが必要なら、その原因や動作を一瞬入れる。

## 編集時の判断

- 顔の間に別の対象を置いたときの解釈を試すには、同じ表情の前後で対象だけを変える。厳密に同一の映像が必要な場合は、編集で同一素材を再使用する。
- テンポを速めるときは、足の着地や振り向きの直前で切る。要所で広い画を戻して方向を確認できる時間を作る。
- ワンカット指定では、被写体から視線の先へ焦点を移し、再び顔へ戻す。空間のつながりは連続移動で伝える。
- 位置の入れ替わりや不安を見せる意図がある場合は、崩す箇所、理由、その後の位置関係が読めるカットを先に決める。
