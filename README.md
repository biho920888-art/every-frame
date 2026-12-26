![有看到 every-frame](assets/banner.jpg)

# 有看到 every-frame

影片一秒有 24 格，AI 常常一秒只看 1 格。
這包讓 Claude 把每一格都看過，再告訴你這支片是怎麼剪的。

![一秒攤開的樣子](assets/sample.jpg)

*上面是同一秒的每一格。紅框是換鏡頭，格子上面的橘線越長，那一格變得越多。*

## 它會做什麼

1. **攤開每一格**：一秒一張圖，每格都有格號和時間
2. **畫出節奏**：哪裡最密、哪裡停下來，一張圖看完
3. **逐秒寫筆記**：看到什麼、怎麼接到下一個畫面
4. **抓漏看**：哪一秒沒寫、哪幾秒是複製貼上，會被退回去重看
5. **整理成規則**：把別人的節奏變成你剪片可以照著做的 6 條

## 開始用

**要先有**
- [Claude Code](https://code.claude.com/docs)
- Python 3.9 以上
- ffmpeg（Mac：`brew install ffmpeg`；Windows：`winget install ffmpeg`）

在 Mac 上測過。Windows 還沒測，遇到問題開 Issue 跟我說。

**裝起來**

```
git clone https://github.com/biho920888-art/every-frame.git
cd every-frame
pip3 install -r requirements.txt
```

不會用指令：按右上角綠色 **Code → Download ZIP**，解壓縮後用 Claude Code 打開這個資料夾，跟它說「幫我把這個工具需要的東西裝好」。

**拆第一支**

1. 把想學的那支影片放進 `videos/`
2. 在這個資料夾打開 Claude Code，貼這段：

```
幫我拆 videos 裡這支影片的前 5 秒
每一格都要看過，逐秒寫下看到什麼、怎麼接到下一個畫面
最後告訴我：最值得學的是哪一刀，在第幾格
沒看到的就說沒看到，不要猜
```

結果在 `work/影片名/`。

## 接著可以這樣講

| 你說 | 它做 |
|---|---|
| 第 3 秒那個轉場怎麼做的 | 回去看那一秒的每一格，指出從第幾格到第幾格 |
| 整理成我可以照著剪的規則 | 寫成 6 條，每條都有數字 |
| 這是我剪的，跟那支差在哪 | 兩支都攤開，比每顆的長度和密度 |
| 你看錯了，那是甩鏡頭 | 重新打開那張圖確認，再改筆記 |

規則整理好，想直接剪：用 [帥剪 shuai-cut](https://github.com/biho920888-art/shuai-cut)，把 `rules.md` 一起丟給它。

## 常見問題

**會不會很吃用量？** 一秒大約一張圖，60 格的影片一秒兩張。先從 5 秒開始，不要一次丟整支。

**換鏡頭抓得準嗎？** 電腦先猜，Claude 再用眼睛確認。閃光和甩鏡頭最容易猜錯。

**聲音呢？** 它只看畫面。拍點和音效要你自己聽。

**我的影片會被上傳嗎？** 影片留在你電腦裡。Claude 看的是截圖，截圖會傳給 Claude。

**可以拆別人的片嗎？** 拿來學可以。鏡頭、文案、音樂不要照抄。

## 授權

自己用、學習、接案都可以。不可以把工具包本身拿去賣或重新發佈，詳見 [LICENSE](LICENSE)。

---

Marshall HO · Instagram [@l3theshall](https://www.instagram.com/l3theshall/)
拆了哪一支，標記我讓我看。
