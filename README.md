# Claude session token chart

## 棒グラフの分け方

- **メインエージェント**: ユーザーの入力と、ターンの途中の text が出たところで区切って1本ずつ
- **サブエージェント**: 1つのサブエージェントで1本
- **並び順**: 全部の棒を開始時刻の順に並べる

## Tip

- ターンおよびサブエージェント途中で大きい `cache_creation_input_tokens` があるときは、プロンプトキャッシュが失われている
- `input_tokens` は通常ほぼ無視できるが、advisorが動くとそれなりに使う（つまり視認できる `input_tokens` はadvisor）

## Notes

- モデルごとの単価は、2026-12-17時点の公式の [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) ページの数字をそのまま HTML に書いてる。料金が変わったら `PRICE` を直すこと
- fast mode の2倍と `inference_geo: "us"` の1.1倍も計算に入れてるが未確認
- 棒グラフの配色は https://www.docswell.com/s/UnityJapan/ZR8RM3-2026-11-16-234500 インスパイア
