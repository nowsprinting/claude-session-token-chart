# Claude Session Token Chart

## 使い方

### Claude Code plugin

```
/plugin marketplace add nowsprinting/claude-session-token-chart
/plugin install session-token-chart@nowsprinting-claude-session-token-chart
```

`/token-chart` でカレントセッション、`/token-chart <セッションやサブエージェントの指定>` で指定したもののチャートをブラウザで開く。

### HTML 単体

[skills/token-chart/assets/index.html](skills/token-chart/assets/index.html) をブラウザで開いて、セッションの .jsonl と同じ名前のフォルダをドロップする。

## 棒グラフの分け方

### デフォルト表示

- メインエージェントは、ユーザーの入力と、ターンの途中の text が出たところで区切って1本ずつ
- サブエージェントも同じく、途中の text が出たところで区切って1本ずつ
- 全部の棒を開始時刻の順に並べる。ただしサブエージェントの棒はサブエージェントの開始時刻の位置にまとめて並べる

### Split into API requests

- メインもサブも、API リクエスト（`message.id`）1つで1本にバラすモード
- advisor の分はそれを呼んだリクエストの棒に積む
- サブエージェントのリクエストはサブエージェントの開始時刻の位置にまとめて並べる

## Tip

- ターンおよびサブエージェント途中で大きい `cache_creation_input_tokens` があるときは、プロンプトキャッシュが失われている
- `input_tokens` は通常ほぼ無視できるが、advisorが動くとそれなりに使う（つまり視認できる `input_tokens` はadvisor）

## Notes

- モデルごとの単価は、2026-12-17時点の公式の [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) ページの数字をそのまま HTML に書いてる。料金が変わったら `PRICE` を直すこと
- fast mode の2倍と `inference_geo: "us"` の1.1倍も計算に入れてるが未確認
- 棒グラフの配色は https://www.docswell.com/s/UnityJapan/ZR8RM3-2026-11-16-234500 インスパイア
