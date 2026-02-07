-- 設定：ページ数を指定
set repeatCount to 10

-- Kindleにフォーカスを移動
tell application "Kindle"
    activate
end tell
delay 1

-- キャプチャ取得
tell application "System Events"
    repeat repeatCount times
        -- Command + 4 (Key Code 21) - スクリーンショット取得
        key code 21 using command down
        delay 1
            
        -- 左矢印キー (Key Code 123) - ページ送り
        key code 123
        delay 1
    end repeat
end tell

display dialog "scan completed." buttons {"OK"} default button "OK" with icon note
