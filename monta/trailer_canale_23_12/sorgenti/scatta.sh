cd /tmp/ban; google-chrome --headless=new --no-sandbox --disable-gpu --allow-file-access-from-files --hide-scrollbars --window-size=2560,1440 --virtual-time-budget=4000 --screenshot=ban.png file:///tmp/ban/ban.html >/dev/null 2>&1
convert ban.png -crop 2560x423+0+508 +repage desk.png; convert ban.png -crop 1546x423+507+508 +repage tel.png
convert desk.png -resize 1546x desk2.png; convert desk2.png tel.png -background white -splice 0x14 -append foglio.jpg
