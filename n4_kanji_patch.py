"""
Patch script: replaces the N4 kanji block in seed_data.py with all 252 N4 kanji.
Run once: python n4_kanji_patch.py
"""

N4_KANJI = [
    {"character":"会","onyomi":"カイ、エ","kunyomi":"あ・う、あ・わせる","meaning":"meet, assembly, society",
     "compounds":[
         {"word":"会社","reading":"かいしゃ","meaning":"company","sentence":"彼は大きな会社で働いています。","sentence_en":"He works at a large company."},
         {"word":"会議","reading":"かいぎ","meaning":"meeting; conference","sentence":"午後に大事な会議があります。","sentence_en":"There is an important meeting in the afternoon."},
         {"word":"社会","reading":"しゃかい","meaning":"society","sentence":"社会のルールを守ることが大切です。","sentence_en":"It is important to follow the rules of society."},
         {"word":"会う","reading":"あう","meaning":"to meet","sentence":"駅で友達に会いました。","sentence_en":"I met my friend at the station."}]},
    {"character":"員","onyomi":"イン","kunyomi":"","meaning":"member, personnel",
     "compounds":[
         {"word":"店員","reading":"てんいん","meaning":"store clerk","sentence":"店員さんに道を聞きました。","sentence_en":"I asked the store clerk for directions."},
         {"word":"会員","reading":"かいいん","meaning":"member (of an organization)","sentence":"このジムの会員になりました。","sentence_en":"I became a member of this gym."},
         {"word":"全員","reading":"ぜんいん","meaning":"all members; everyone","sentence":"クラス全員で写真を撮りました。","sentence_en":"The whole class took a photo together."},
         {"word":"社員","reading":"しゃいん","meaning":"company employee","sentence":"彼女は優秀な社員です。","sentence_en":"She is an excellent employee."}]},
    {"character":"運","onyomi":"ウン","kunyomi":"はこ・ぶ","meaning":"carry, transport, luck",
     "compounds":[
         {"word":"運動","reading":"うんどう","meaning":"exercise; movement","sentence":"毎朝30分運動しています。","sentence_en":"I exercise for 30 minutes every morning."},
         {"word":"運転","reading":"うんてん","meaning":"driving","sentence":"兄は車の運転が上手です。","sentence_en":"My brother is good at driving."},
         {"word":"運","reading":"うん","meaning":"luck; fortune","sentence":"試験に受かったのは運がよかったからです。","sentence_en":"I passed the exam because I was lucky."},
         {"word":"運ぶ","reading":"はこぶ","meaning":"to carry; to transport","sentence":"重い荷物を部屋まで運びました。","sentence_en":"I carried the heavy luggage to the room."}]},
    {"character":"荷","onyomi":"カ","kunyomi":"に","meaning":"luggage, load, cargo",
     "compounds":[
         {"word":"荷物","reading":"にもつ","meaning":"luggage; baggage","sentence":"荷物が多くて困っています。","sentence_en":"I am troubled because I have a lot of luggage."},
         {"word":"荷台","reading":"にだい","meaning":"loading platform; truck bed","sentence":"荷台に重い箱を乗せた。","sentence_en":"I placed a heavy box on the truck bed."},
         {"word":"手荷物","reading":"てにもつ","meaning":"hand luggage","sentence":"機内に手荷物を持ち込みます。","sentence_en":"I bring hand luggage into the cabin."},
         {"word":"荷造り","reading":"にづくり","meaning":"packing luggage","sentence":"旅行の前に荷造りをしました。","sentence_en":"I packed my luggage before the trip."}]},
    {"character":"界","onyomi":"カイ","kunyomi":"","meaning":"world, boundary, realm",
     "compounds":[
         {"word":"世界","reading":"せかい","meaning":"the world","sentence":"世界には多くの美しい国があります。","sentence_en":"There are many beautiful countries in the world."},
         {"word":"業界","reading":"ぎょうかい","meaning":"industry; business world","sentence":"IT業界は急速に発展しています。","sentence_en":"The IT industry is developing rapidly."},
         {"word":"限界","reading":"げんかい","meaning":"limit; boundary","sentence":"体の限界まで努力しました。","sentence_en":"I worked hard to the limits of my body."},
         {"word":"世界中","reading":"せかいじゅう","meaning":"throughout the world","sentence":"世界中から観光客が来ます。","sentence_en":"Tourists come from all over the world."}]},
    {"character":"絵","onyomi":"カイ、エ","kunyomi":"","meaning":"picture, painting, drawing",
     "compounds":[
         {"word":"絵","reading":"え","meaning":"picture; painting","sentence":"子供のころ絵を描くのが好きでした。","sentence_en":"I liked drawing pictures when I was a child."},
         {"word":"絵本","reading":"えほん","meaning":"picture book","sentence":"子供に絵本を読んであげました。","sentence_en":"I read a picture book to the child."},
         {"word":"絵画","reading":"かいが","meaning":"painting; picture","sentence":"美術館で美しい絵画を鑑賞した。","sentence_en":"I appreciated beautiful paintings at the art museum."},
         {"word":"絵葉書","reading":"えはがき","meaning":"picture postcard","sentence":"旅行先から絵葉書を送りました。","sentence_en":"I sent a picture postcard from my travel destination."}]},
    {"character":"音","onyomi":"オン、イン","kunyomi":"おと、ね","meaning":"sound, noise",
     "compounds":[
         {"word":"音楽","reading":"おんがく","meaning":"music","sentence":"音楽を聴くと気持ちが落ち着きます。","sentence_en":"Listening to music calms me down."},
         {"word":"発音","reading":"はつおん","meaning":"pronunciation","sentence":"日本語の発音を練習しています。","sentence_en":"I am practicing Japanese pronunciation."},
         {"word":"音声","reading":"おんせい","meaning":"voice; audio","sentence":"音声ガイドを聞きながら歩きました。","sentence_en":"I walked while listening to the audio guide."},
         {"word":"消音","reading":"しょうおん","meaning":"silencing; muting","sentence":"図書館では消音モードにしてください。","sentence_en":"Please put your phone on silent mode in the library."}]},
    {"character":"下","onyomi":"カ、ゲ","kunyomi":"した、しも、さ・がる、くだ・る","meaning":"below, down, under, give",
     "compounds":[
         {"word":"地下","reading":"ちか","meaning":"underground","sentence":"地下鉄で会社に通っています。","sentence_en":"I commute to work by subway."},
         {"word":"以下","reading":"いか","meaning":"below; less than or equal to","sentence":"参加者は10人以下でした。","sentence_en":"There were 10 or fewer participants."},
         {"word":"下がる","reading":"さがる","meaning":"to fall; to go down","sentence":"気温が急に下がりました。","sentence_en":"The temperature dropped suddenly."},
         {"word":"下手","reading":"へた","meaning":"poor at; unskillful","sentence":"私は料理が下手です。","sentence_en":"I am poor at cooking."}]},
    {"character":"家","onyomi":"カ、ケ","kunyomi":"いえ、や","meaning":"house, home, family, expert",
     "compounds":[
         {"word":"家族","reading":"かぞく","meaning":"family","sentence":"家族と一緒に夕食を食べます。","sentence_en":"I eat dinner together with my family."},
         {"word":"家具","reading":"かぐ","meaning":"furniture","sentence":"新しい家具を買いました。","sentence_en":"I bought new furniture."},
         {"word":"帰宅","reading":"きたく","meaning":"returning home","sentence":"毎晩8時ごろ帰宅します。","sentence_en":"I return home around 8 every evening."},
         {"word":"専門家","reading":"せんもんか","meaning":"expert; specialist","sentence":"彼は環境問題の専門家です。","sentence_en":"He is an expert on environmental issues."}]},
    {"character":"歌","onyomi":"カ","kunyomi":"うた、うた・う","meaning":"song, sing",
     "compounds":[
         {"word":"歌手","reading":"かしゅ","meaning":"singer","sentence":"彼女の夢は歌手になることです。","sentence_en":"Her dream is to become a singer."},
         {"word":"歌う","reading":"うたう","meaning":"to sing","sentence":"カラオケで友達と歌いました。","sentence_en":"I sang with friends at karaoke."},
         {"word":"国歌","reading":"こっか","meaning":"national anthem","sentence":"試合の前に国歌を歌います。","sentence_en":"We sing the national anthem before the match."},
         {"word":"歌詞","reading":"かし","meaning":"lyrics","sentence":"この曲の歌詞が好きです。","sentence_en":"I like the lyrics of this song."}]},
    {"character":"画","onyomi":"ガ、カク","kunyomi":"","meaning":"picture, drawing, stroke",
     "compounds":[
         {"word":"映画","reading":"えいが","meaning":"movie; film","sentence":"週末に映画を見に行きました。","sentence_en":"I went to see a movie on the weekend."},
         {"word":"計画","reading":"けいかく","meaning":"plan; project","sentence":"旅行の計画を立てました。","sentence_en":"I made a travel plan."},
         {"word":"画面","reading":"がめん","meaning":"screen; display","sentence":"スマホの画面が割れてしまいました。","sentence_en":"The smartphone screen cracked."},
         {"word":"漫画","reading":"まんが","meaning":"manga; comics","sentence":"子供のころから漫画が好きです。","sentence_en":"I have liked manga since childhood."}]},
    {"character":"回","onyomi":"カイ、エ","kunyomi":"まわ・る","meaning":"turn, rotate, times, round",
     "compounds":[
         {"word":"回答","reading":"かいとう","meaning":"answer; reply","sentence":"アンケートの回答をお願いします。","sentence_en":"Please fill in the questionnaire answers."},
         {"word":"今回","reading":"こんかい","meaning":"this time","sentence":"今回の旅行はとても楽しかった。","sentence_en":"This trip was very enjoyable."},
         {"word":"回る","reading":"まわる","meaning":"to go around; to rotate","sentence":"地球は太陽の周りを回っています。","sentence_en":"The Earth goes around the Sun."},
         {"word":"毎回","reading":"まいかい","meaning":"every time; each time","sentence":"毎回同じ間違いをしてしまう。","sentence_en":"I make the same mistake every time."}]},
    {"character":"開","onyomi":"カイ","kunyomi":"ひら・く、あ・く、あ・ける","meaning":"open",
     "compounds":[
         {"word":"開店","reading":"かいてん","meaning":"opening of a shop","sentence":"新しいカフェが来週開店します。","sentence_en":"A new cafe opens next week."},
         {"word":"開始","reading":"かいし","meaning":"start; commencement","sentence":"授業の開始時間は9時です。","sentence_en":"Class starts at 9 o'clock."},
         {"word":"開く","reading":"ひらく","meaning":"to open (a book, door, etc.)","sentence":"辞書を開いて意味を調べた。","sentence_en":"I opened the dictionary and looked up the meaning."},
         {"word":"公開","reading":"こうかい","meaning":"public release; open to the public","sentence":"新しい映画が公開されました。","sentence_en":"A new movie was released."}]},
    {"character":"階","onyomi":"カイ","kunyomi":"","meaning":"floor, story, staircase",
     "compounds":[
         {"word":"階段","reading":"かいだん","meaning":"staircase; stairs","sentence":"エレベーターが混んでいたので階段を使いました。","sentence_en":"The elevator was crowded, so I used the stairs."},
         {"word":"三階","reading":"さんかい","meaning":"third floor","sentence":"図書館は三階にあります。","sentence_en":"The library is on the third floor."},
         {"word":"地階","reading":"ちかい","meaning":"basement floor","sentence":"スーパーは地階に食品売り場があります。","sentence_en":"The supermarket has a food section in the basement."},
         {"word":"二階建て","reading":"にかいだて","meaning":"two-story building","sentence":"私の家は二階建てです。","sentence_en":"My house is two stories."}]},
    {"character":"角","onyomi":"カク","kunyomi":"かど、つの","meaning":"corner, angle, horn",
     "compounds":[
         {"word":"角","reading":"かど","meaning":"corner; street corner","sentence":"あの角を左に曲がってください。","sentence_en":"Please turn left at that corner."},
         {"word":"三角","reading":"さんかく","meaning":"triangle","sentence":"三角形の紙を折りました。","sentence_en":"I folded the triangular paper."},
         {"word":"直角","reading":"ちょっかく","meaning":"right angle","sentence":"この建物の角は直角になっています。","sentence_en":"The corners of this building are right angles."},
         {"word":"四角","reading":"しかく","meaning":"square; rectangle","sentence":"四角い箱に荷物を詰めました。","sentence_en":"I packed the luggage into a square box."}]},
    {"character":"活","onyomi":"カツ","kunyomi":"い・きる","meaning":"live, active, lively",
     "compounds":[
         {"word":"生活","reading":"せいかつ","meaning":"daily life; living","sentence":"一人暮らしの生活に慣れました。","sentence_en":"I got used to living alone."},
         {"word":"活動","reading":"かつどう","meaning":"activity; action","sentence":"ボランティア活動に参加しています。","sentence_en":"I participate in volunteer activities."},
         {"word":"活用","reading":"かつよう","meaning":"practical use; application","sentence":"スマートフォンを活用して勉強しています。","sentence_en":"I study by making use of my smartphone."},
         {"word":"活発","reading":"かっぱつ","meaning":"active; lively","sentence":"彼女は活発な性格です。","sentence_en":"She has an active personality."}]},
    {"character":"間","onyomi":"カン、ケン","kunyomi":"あいだ、ま","meaning":"interval, space, between, room",
     "compounds":[
         {"word":"時間","reading":"じかん","meaning":"time; hour","sentence":"時間を守ることが大切です。","sentence_en":"It is important to be on time."},
         {"word":"間違い","reading":"まちがい","meaning":"mistake; error","sentence":"間違いに気づいてすぐ直しました。","sentence_en":"I noticed the mistake and corrected it right away."},
         {"word":"人間","reading":"にんげん","meaning":"human being","sentence":"人間は言葉でコミュニケーションをとります。","sentence_en":"Human beings communicate using language."},
         {"word":"空間","reading":"くうかん","meaning":"space; room","sentence":"この部屋は空間が広くて気持ちいい。","sentence_en":"This room has a lot of space and feels good."}]},
    {"character":"感","onyomi":"カン","kunyomi":"","meaning":"feeling, sensation, sense",
     "compounds":[
         {"word":"感じ","reading":"かんじ","meaning":"feeling; sense","sentence":"あの映画は怖い感じがします。","sentence_en":"That movie gives a scary feeling."},
         {"word":"感謝","reading":"かんしゃ","meaning":"gratitude; thanks","sentence":"助けてくれて本当に感謝しています。","sentence_en":"I am truly grateful for your help."},
         {"word":"感動","reading":"かんどう","meaning":"deep emotion; being moved","sentence":"その映画を見て感動しました。","sentence_en":"I was deeply moved by that movie."},
         {"word":"感想","reading":"かんそう","meaning":"impression; thoughts","sentence":"本を読んだ感想を教えてください。","sentence_en":"Please share your impressions after reading the book."}]},
    {"character":"漢","onyomi":"カン","kunyomi":"","meaning":"Chinese, man, kanji",
     "compounds":[
         {"word":"漢字","reading":"かんじ","meaning":"Chinese characters; kanji","sentence":"日本語では漢字、ひらがな、カタカナを使います。","sentence_en":"Japanese uses kanji, hiragana, and katakana."},
         {"word":"漢方","reading":"かんぽう","meaning":"Chinese herbal medicine","sentence":"漢方薬を飲んで体調が良くなりました。","sentence_en":"My condition improved after taking Chinese herbal medicine."},
         {"word":"漢字検定","reading":"かんじけんてい","meaning":"kanji proficiency test","sentence":"漢字検定2級に合格しました。","sentence_en":"I passed the Level 2 Kanji Proficiency Test."},
         {"word":"日漢辞典","reading":"にっかんじてん","meaning":"Japanese-Chinese dictionary","sentence":"日漢辞典で意味を調べました。","sentence_en":"I looked up the meaning in a Japanese-Chinese dictionary."}]},
    {"character":"館","onyomi":"カン","kunyomi":"やかた","meaning":"building, hall, mansion",
     "compounds":[
         {"word":"図書館","reading":"としょかん","meaning":"library","sentence":"図書館で静かに本を読みました。","sentence_en":"I quietly read a book at the library."},
         {"word":"体育館","reading":"たいいくかん","meaning":"gymnasium","sentence":"体育館でバスケットボールをします。","sentence_en":"We play basketball in the gymnasium."},
         {"word":"旅館","reading":"りょかん","meaning":"Japanese inn","sentence":"京都の旅館に泊まりました。","sentence_en":"I stayed at a Japanese inn in Kyoto."},
         {"word":"美術館","reading":"びじゅつかん","meaning":"art museum","sentence":"有名な絵画が美術館に展示されています。","sentence_en":"Famous paintings are displayed at the art museum."}]},
    {"character":"顔","onyomi":"ガン","kunyomi":"かお","meaning":"face, expression",
     "compounds":[
         {"word":"顔","reading":"かお","meaning":"face","sentence":"鏡で顔を確認してから出かけました。","sentence_en":"I checked my face in the mirror before going out."},
         {"word":"笑顔","reading":"えがお","meaning":"smiling face; smile","sentence":"彼女はいつも笑顔で挨拶してくれます。","sentence_en":"She always greets me with a smile."},
         {"word":"顔色","reading":"かおいろ","meaning":"complexion; color of one's face","sentence":"顔色が悪いですね。大丈夫ですか。","sentence_en":"Your complexion looks bad. Are you okay?"},
         {"word":"洗顔","reading":"せんがん","meaning":"washing one's face","sentence":"朝起きたらすぐ洗顔します。","sentence_en":"I wash my face right after waking up."}]},
    {"character":"記","onyomi":"キ","kunyomi":"しる・す、き・める","meaning":"record, write, chronicle",
     "compounds":[
         {"word":"日記","reading":"にっき","meaning":"diary","sentence":"毎晩日記を書いています。","sentence_en":"I write in my diary every night."},
         {"word":"記念","reading":"きねん","meaning":"commemoration; memory","sentence":"卒業記念に写真を撮りました。","sentence_en":"I took a photo to commemorate graduation."},
         {"word":"記事","reading":"きじ","meaning":"news article","sentence":"新聞の記事を読みました。","sentence_en":"I read a newspaper article."},
         {"word":"記録","reading":"きろく","meaning":"record","sentence":"世界記録を更新しました。","sentence_en":"I broke the world record."}]},
    {"character":"起","onyomi":"キ","kunyomi":"お・きる、お・こす","meaning":"rise, get up, occur",
     "compounds":[
         {"word":"起きる","reading":"おきる","meaning":"to wake up; to get up","sentence":"毎朝7時に起きます。","sentence_en":"I wake up at 7 every morning."},
         {"word":"起こす","reading":"おこす","meaning":"to wake someone up","sentence":"明日6時に起こしてください。","sentence_en":"Please wake me up at 6 tomorrow."},
         {"word":"起こる","reading":"おこる","meaning":"to happen; to occur","sentence":"事故が起こらないように気をつけます。","sentence_en":"I am careful so accidents do not happen."},
         {"word":"早起き","reading":"はやおき","meaning":"early rising","sentence":"早起きして公園を散歩しました。","sentence_en":"I woke up early and took a walk in the park."}]},
    {"character":"期","onyomi":"キ、ゴ","kunyomi":"ご","meaning":"period, term, expect",
     "compounds":[
         {"word":"期間","reading":"きかん","meaning":"period; term","sentence":"このキャンペーンの期間は1か月です。","sentence_en":"The campaign period is one month."},
         {"word":"時期","reading":"じき","meaning":"time; season; period","sentence":"桜の時期に京都を訪れたい。","sentence_en":"I want to visit Kyoto during cherry blossom season."},
         {"word":"学期","reading":"がっき","meaning":"school term; semester","sentence":"新しい学期が始まりました。","sentence_en":"A new school term has begun."},
         {"word":"期待","reading":"きたい","meaning":"expectation; hope","sentence":"試合の結果に期待しています。","sentence_en":"I am looking forward to the result of the game."}]},
    {"character":"客","onyomi":"キャク、カク","kunyomi":"","meaning":"guest, customer, visitor",
     "compounds":[
         {"word":"お客さん","reading":"おきゃくさん","meaning":"guest; customer","sentence":"お客さんが来るので部屋を片付けました。","sentence_en":"I cleaned the room because guests were coming."},
         {"word":"観客","reading":"かんきゃく","meaning":"audience; spectators","sentence":"スタジアムの観客が大きな声で応援しました。","sentence_en":"The stadium audience cheered loudly."},
         {"word":"乗客","reading":"じょうきゃく","meaning":"passenger","sentence":"電車の乗客がとても多かったです。","sentence_en":"There were many passengers on the train."},
         {"word":"顧客","reading":"こきゃく","meaning":"client; regular customer","sentence":"顧客のニーズに応えることが大切です。","sentence_en":"It is important to respond to customers' needs."}]},
    {"character":"球","onyomi":"キュウ","kunyomi":"たま","meaning":"ball, sphere, globe",
     "compounds":[
         {"word":"野球","reading":"やきゅう","meaning":"baseball","sentence":"子供のころ野球が好きでした。","sentence_en":"I liked baseball when I was a child."},
         {"word":"地球","reading":"ちきゅう","meaning":"the Earth","sentence":"地球を守るために節電しています。","sentence_en":"I save electricity to protect the Earth."},
         {"word":"電球","reading":"でんきゅう","meaning":"light bulb","sentence":"電球が切れたので新しいものと取り替えました。","sentence_en":"The light bulb burned out so I replaced it with a new one."},
         {"word":"サッカーボール","reading":"さっかーぼーる","meaning":"soccer ball","sentence":"公園でサッカーボールを蹴りました。","sentence_en":"I kicked the soccer ball in the park."}]},
    {"character":"去","onyomi":"キョ、コ","kunyomi":"さ・る","meaning":"leave, past, gone",
     "compounds":[
         {"word":"過去","reading":"かこ","meaning":"the past","sentence":"過去の経験から多くのことを学びました。","sentence_en":"I learned a lot from past experiences."},
         {"word":"去年","reading":"きょねん","meaning":"last year","sentence":"去年の夏に海外旅行をしました。","sentence_en":"I traveled abroad last summer."},
         {"word":"去る","reading":"さる","meaning":"to leave; to go away","sentence":"春が去って夏が来ました。","sentence_en":"Spring left and summer arrived."},
         {"word":"消去","reading":"しょうきょ","meaning":"deletion; erasure","sentence":"不要なファイルを消去しました。","sentence_en":"I deleted unnecessary files."}]},
    {"character":"橋","onyomi":"キョウ","kunyomi":"はし","meaning":"bridge",
     "compounds":[
         {"word":"橋","reading":"はし","meaning":"bridge","sentence":"川に大きな橋がかかっています。","sentence_en":"A large bridge spans the river."},
         {"word":"陸橋","reading":"りっきょう","meaning":"overpass; footbridge","sentence":"陸橋を渡って反対側へ行きました。","sentence_en":"I crossed the overpass to get to the other side."},
         {"word":"鉄橋","reading":"てっきょう","meaning":"railway bridge; iron bridge","sentence":"列車が鉄橋を渡りました。","sentence_en":"The train crossed the iron bridge."},
         {"word":"歩道橋","reading":"ほどうきょう","meaning":"pedestrian bridge","sentence":"歩道橋を渡って道路の反対側に行きます。","sentence_en":"I cross the pedestrian bridge to the other side of the road."}]},
    {"character":"業","onyomi":"ギョウ、ゴウ","kunyomi":"わざ","meaning":"business, industry, work, karma",
     "compounds":[
         {"word":"授業","reading":"じゅぎょう","meaning":"class; lesson","sentence":"今日の授業はとても面白かったです。","sentence_en":"Today's class was very interesting."},
         {"word":"農業","reading":"のうぎょう","meaning":"agriculture; farming","sentence":"祖父は農業を営んでいます。","sentence_en":"My grandfather runs a farm."},
         {"word":"工業","reading":"こうぎょう","meaning":"industry; manufacturing","sentence":"この地域は工業が盛んです。","sentence_en":"This area has a thriving industry."},
         {"word":"卒業","reading":"そつぎょう","meaning":"graduation","sentence":"来春、大学を卒業します。","sentence_en":"I will graduate from university next spring."}]},
    {"character":"曲","onyomi":"キョク","kunyomi":"ま・がる、まが・り","meaning":"bend, curve, music piece",
     "compounds":[
         {"word":"曲","reading":"きょく","meaning":"piece of music; tune","sentence":"この曲は聴くたびに懐かしい気持ちになります。","sentence_en":"Every time I hear this tune, I feel nostalgic."},
         {"word":"曲がる","reading":"まがる","meaning":"to turn; to bend","sentence":"次の角を右に曲がってください。","sentence_en":"Please turn right at the next corner."},
         {"word":"作曲","reading":"さっきょく","meaning":"musical composition","sentence":"彼は作曲家として有名です。","sentence_en":"He is famous as a composer."},
         {"word":"曲線","reading":"きょくせん","meaning":"curve; curved line","sentence":"道路が曲線を描いて続いています。","sentence_en":"The road continues in a curve."}]},
    {"character":"近","onyomi":"キン","kunyomi":"ちか・い","meaning":"near, close, recent",
     "compounds":[
         {"word":"近く","reading":"ちかく","meaning":"nearby; close","sentence":"駅の近くにコンビニがあります。","sentence_en":"There is a convenience store near the station."},
         {"word":"最近","reading":"さいきん","meaning":"recently; lately","sentence":"最近、日本語の勉強を始めました。","sentence_en":"I recently started studying Japanese."},
         {"word":"近道","reading":"ちかみち","meaning":"shortcut","sentence":"近道を通って早く着きました。","sentence_en":"I took a shortcut and arrived quickly."},
         {"word":"近代","reading":"きんだい","meaning":"modern times","sentence":"近代の日本は大きく発展しました。","sentence_en":"Modern Japan has developed greatly."}]},
    {"character":"苦","onyomi":"ク","kunyomi":"くる・しい、にが・い","meaning":"suffering, bitter, hardship",
     "compounds":[
         {"word":"苦手","reading":"にがて","meaning":"poor at; not good with","sentence":"私は数学が苦手です。","sentence_en":"I am poor at math."},
         {"word":"苦労","reading":"くろう","meaning":"hardship; trouble","sentence":"親は子供のために多くの苦労をします。","sentence_en":"Parents go through a lot of hardship for their children."},
         {"word":"苦しい","reading":"くるしい","meaning":"painful; suffering","sentence":"山の頂上は空気が薄くて苦しかった。","sentence_en":"The air was thin at the mountain summit and I struggled."},
         {"word":"苦情","reading":"くじょう","meaning":"complaint; grievance","sentence":"お客様から苦情が入りました。","sentence_en":"We received a complaint from a customer."}]},
    {"character":"具","onyomi":"グ","kunyomi":"そな・える","meaning":"tool, implement, ingredient",
     "compounds":[
         {"word":"道具","reading":"どうぐ","meaning":"tool; implement","sentence":"大工さんは道具を丁寧に使います。","sentence_en":"The carpenter uses tools carefully."},
         {"word":"具合","reading":"ぐあい","meaning":"condition; state of health","sentence":"具合が悪いので今日は休みます。","sentence_en":"I am not feeling well, so I will rest today."},
         {"word":"文具","reading":"ぶんぐ","meaning":"stationery","sentence":"文具店で消しゴムを買いました。","sentence_en":"I bought an eraser at a stationery shop."},
         {"word":"具体的","reading":"ぐたいてき","meaning":"concrete; specific","sentence":"具体的な計画を立てましょう。","sentence_en":"Let's make a concrete plan."}]},
    {"character":"君","onyomi":"クン","kunyomi":"きみ","meaning":"you (informal), lord, master",
     "compounds":[
         {"word":"君","reading":"きみ","meaning":"you (informal)","sentence":"君のことが心配だよ。","sentence_en":"I am worried about you."},
         {"word":"諸君","reading":"しょくん","meaning":"everyone; ladies and gentlemen","sentence":"諸君、今日は大切なことを話します。","sentence_en":"Everyone, I have something important to say today."},
         {"word":"君主","reading":"くんしゅ","meaning":"monarch; sovereign","sentence":"昔は君主が国を治めていました。","sentence_en":"In the old days, monarchs ruled countries."},
         {"word":"君子","reading":"くんし","meaning":"gentleman; man of virtue","sentence":"彼は君子のような人柄です。","sentence_en":"He has the character of a gentleman."}]},
    {"character":"計","onyomi":"ケイ","kunyomi":"はか・る","meaning":"measure, plan, calculate",
     "compounds":[
         {"word":"時計","reading":"とけい","meaning":"clock; watch","sentence":"壁に古い時計がかかっています。","sentence_en":"An old clock hangs on the wall."},
         {"word":"計画","reading":"けいかく","meaning":"plan","sentence":"来年の旅行の計画を立てています。","sentence_en":"I am making plans for next year's trip."},
         {"word":"体温計","reading":"たいおんけい","meaning":"thermometer","sentence":"体温計で熱を測りました。","sentence_en":"I measured my fever with a thermometer."},
         {"word":"合計","reading":"ごうけい","meaning":"total; sum","sentence":"買い物の合計は3000円でした。","sentence_en":"The total for my shopping was 3,000 yen."}]},
    {"character":"軽","onyomi":"ケイ","kunyomi":"かる・い","meaning":"light (weight), easy, slight",
     "compounds":[
         {"word":"軽い","reading":"かるい","meaning":"light; not heavy","sentence":"このリュックはとても軽いです。","sentence_en":"This backpack is very light."},
         {"word":"軽食","reading":"けいしょく","meaning":"light meal; snack","sentence":"会議の前に軽食を食べました。","sentence_en":"I had a light snack before the meeting."},
         {"word":"軽減","reading":"けいげん","meaning":"reduction; alleviation","sentence":"ストレスを軽減する方法を探しています。","sentence_en":"I am looking for ways to reduce stress."},
         {"word":"軽率","reading":"けいそつ","meaning":"rash; careless","sentence":"軽率な発言は相手を傷つけます。","sentence_en":"Careless remarks can hurt others."}]},
    {"character":"研","onyomi":"ケン","kunyomi":"と・ぐ","meaning":"grind, polish, study, research",
     "compounds":[
         {"word":"研究","reading":"けんきゅう","meaning":"research; study","sentence":"新しい薬の研究を進めています。","sentence_en":"Research on new medicine is progressing."},
         {"word":"研修","reading":"けんしゅう","meaning":"training; workshop","sentence":"新入社員の研修が始まりました。","sentence_en":"Training for new employees has started."},
         {"word":"研究室","reading":"けんきゅうしつ","meaning":"laboratory; research room","sentence":"教授の研究室で実験をしました。","sentence_en":"I did an experiment in the professor's laboratory."},
         {"word":"研ぐ","reading":"とぐ","meaning":"to sharpen; to grind","sentence":"包丁を研いで切れ味を良くしました。","sentence_en":"I sharpened the kitchen knife to improve its cutting ability."}]},
    {"character":"言","onyomi":"ゲン、ゴン","kunyomi":"い・う、こと","meaning":"say, word, speech",
     "compounds":[
         {"word":"言葉","reading":"ことば","meaning":"word; language","sentence":"優しい言葉が人の心を温めます。","sentence_en":"Kind words warm people's hearts."},
         {"word":"言う","reading":"いう","meaning":"to say","sentence":"先生は明日テストがあると言いました。","sentence_en":"The teacher said there is a test tomorrow."},
         {"word":"方言","reading":"ほうげん","meaning":"dialect","sentence":"関西弁は有名な方言です。","sentence_en":"Kansai dialect is a famous dialect."},
         {"word":"宣言","reading":"せんげん","meaning":"declaration; proclamation","sentence":"彼は独立を宣言しました。","sentence_en":"He declared independence."}]},
    {"character":"古","onyomi":"コ","kunyomi":"ふる・い","meaning":"old, ancient",
     "compounds":[
         {"word":"古い","reading":"ふるい","meaning":"old","sentence":"この建物はとても古いです。","sentence_en":"This building is very old."},
         {"word":"古代","reading":"こだい","meaning":"ancient times","sentence":"古代ローマの遺跡を見学しました。","sentence_en":"I visited ancient Roman ruins."},
         {"word":"中古","reading":"ちゅうこ","meaning":"secondhand; used","sentence":"中古の自転車を安く買いました。","sentence_en":"I bought a used bicycle at a low price."},
         {"word":"古典","reading":"こてん","meaning":"classic; classical literature","sentence":"日本の古典を読むのが好きです。","sentence_en":"I like reading Japanese classics."}]},
    {"character":"公","onyomi":"コウ","kunyomi":"おおやけ","meaning":"public, official, fair",
     "compounds":[
         {"word":"公園","reading":"こうえん","meaning":"park","sentence":"休日に子供と公園で遊びました。","sentence_en":"I played at the park with my child on a holiday."},
         {"word":"公式","reading":"こうしき","meaning":"official; formal","sentence":"公式サイトで情報を確認してください。","sentence_en":"Please check the official website for information."},
         {"word":"公共","reading":"こうきょう","meaning":"public","sentence":"公共交通機関を利用して移動します。","sentence_en":"I travel using public transportation."},
         {"word":"公平","reading":"こうへい","meaning":"fair; impartial","sentence":"みんなに公平に接することが大事です。","sentence_en":"It is important to treat everyone fairly."}]},
    {"character":"工","onyomi":"コウ、ク","kunyomi":"","meaning":"craft, construction, work",
     "compounds":[
         {"word":"工場","reading":"こうじょう","meaning":"factory","sentence":"この工場では自動車を作っています。","sentence_en":"This factory produces automobiles."},
         {"word":"工事","reading":"こうじ","meaning":"construction; construction work","sentence":"道路工事で渋滞が起きています。","sentence_en":"Road construction is causing traffic jams."},
         {"word":"工夫","reading":"くふう","meaning":"idea; device; invention","sentence":"工夫して収納スペースを増やしました。","sentence_en":"I devised a way to increase storage space."},
         {"word":"人工","reading":"じんこう","meaning":"artificial; man-made","sentence":"人工知能が急速に発展しています。","sentence_en":"Artificial intelligence is developing rapidly."}]},
    {"character":"広","onyomi":"コウ","kunyomi":"ひろ・い、ひろ・がる","meaning":"wide, broad, spread",
     "compounds":[
         {"word":"広い","reading":"ひろい","meaning":"wide; spacious","sentence":"新しいアパートは広くて快適です。","sentence_en":"The new apartment is spacious and comfortable."},
         {"word":"広場","reading":"ひろば","meaning":"plaza; open space","sentence":"駅前の広場でイベントがありました。","sentence_en":"There was an event at the plaza in front of the station."},
         {"word":"広告","reading":"こうこく","meaning":"advertisement","sentence":"新聞に商品の広告を出しました。","sentence_en":"I placed an advertisement for the product in the newspaper."},
         {"word":"広がる","reading":"ひろがる","meaning":"to spread; to expand","sentence":"うわさが町中に広がりました。","sentence_en":"The rumor spread throughout the town."}]},
    {"character":"考","onyomi":"コウ","kunyomi":"かんが・える","meaning":"think, consider",
     "compounds":[
         {"word":"考える","reading":"かんがえる","meaning":"to think; to consider","sentence":"この問題についてじっくり考えました。","sentence_en":"I thought carefully about this problem."},
         {"word":"考え方","reading":"かんがえかた","meaning":"way of thinking","sentence":"彼とは考え方が違います。","sentence_en":"My way of thinking is different from his."},
         {"word":"思考","reading":"しこう","meaning":"thought; thinking","sentence":"論理的な思考が大切です。","sentence_en":"Logical thinking is important."},
         {"word":"参考","reading":"さんこう","meaning":"reference; consultation","sentence":"この本を参考にレポートを書きました。","sentence_en":"I wrote the report with reference to this book."}]},
    {"character":"号","onyomi":"ゴウ","kunyomi":"","meaning":"number, signal, name, issue",
     "compounds":[
         {"word":"番号","reading":"ばんごう","meaning":"number; phone number","sentence":"電話番号を教えてください。","sentence_en":"Please tell me your phone number."},
         {"word":"号","reading":"ごう","meaning":"issue number; signal","sentence":"この雑誌の最新号を買いました。","sentence_en":"I bought the latest issue of this magazine."},
         {"word":"信号","reading":"しんごう","meaning":"traffic signal; signal","sentence":"赤信号では必ず止まりましょう。","sentence_en":"Always stop at a red traffic signal."},
         {"word":"暗号","reading":"あんごう","meaning":"code; cipher","sentence":"パスワードは暗号のようなものです。","sentence_en":"Passwords are like codes."}]},
    {"character":"合","onyomi":"ゴウ、ガッ、カッ","kunyomi":"あ・う","meaning":"combine, fit, join, together",
     "compounds":[
         {"word":"場合","reading":"ばあい","meaning":"case; situation","sentence":"緊急の場合は119番に電話してください。","sentence_en":"In an emergency, please call 119."},
         {"word":"試合","reading":"しあい","meaning":"match; game","sentence":"明日は大事な試合があります。","sentence_en":"There is an important match tomorrow."},
         {"word":"合格","reading":"ごうかく","meaning":"passing (an exam)","sentence":"試験に合格してとても嬉しいです。","sentence_en":"I am very happy to have passed the exam."},
         {"word":"合わせる","reading":"あわせる","meaning":"to combine; to match","sentence":"音楽に合わせて踊りました。","sentence_en":"I danced to the music."}]},
    {"character":"国","onyomi":"コク","kunyomi":"くに","meaning":"country, nation",
     "compounds":[
         {"word":"国際","reading":"こくさい","meaning":"international","sentence":"国際的なイベントに参加しました。","sentence_en":"I participated in an international event."},
         {"word":"外国","reading":"がいこく","meaning":"foreign country","sentence":"外国語を勉強するのは楽しいです。","sentence_en":"Studying foreign languages is fun."},
         {"word":"国内","reading":"こくない","meaning":"domestic; within the country","sentence":"国内旅行より海外旅行が好きです。","sentence_en":"I prefer international travel over domestic travel."},
         {"word":"国民","reading":"こくみん","meaning":"citizen; national","sentence":"国民の意見を大切にする政府が必要です。","sentence_en":"We need a government that values the opinions of its citizens."}]},
    {"character":"黒","onyomi":"コク","kunyomi":"くろ","meaning":"black",
     "compounds":[
         {"word":"黒い","reading":"くろい","meaning":"black","sentence":"黒い猫が庭を走っています。","sentence_en":"A black cat is running in the garden."},
         {"word":"黒板","reading":"こくばん","meaning":"blackboard","sentence":"先生が黒板に答えを書きました。","sentence_en":"The teacher wrote the answer on the blackboard."},
         {"word":"黒字","reading":"くろじ","meaning":"black ink; profit (accounting)","sentence":"今年度は黒字になりました。","sentence_en":"We turned a profit this fiscal year."},
         {"word":"暗黒","reading":"あんこく","meaning":"darkness; blackness","sentence":"暗黒の時代を乗り越えて成功しました。","sentence_en":"I overcame the dark times and succeeded."}]},
    {"character":"今","onyomi":"コン、キン","kunyomi":"いま","meaning":"now, present, today",
     "compounds":[
         {"word":"今日","reading":"きょう","meaning":"today","sentence":"今日は天気がいいですね。","sentence_en":"The weather is nice today."},
         {"word":"今週","reading":"こんしゅう","meaning":"this week","sentence":"今週末は友達と映画を見ます。","sentence_en":"I will watch a movie with friends this weekend."},
         {"word":"今後","reading":"こんご","meaning":"from now on; in the future","sentence":"今後も努力を続けます。","sentence_en":"I will continue to work hard from now on."},
         {"word":"今月","reading":"こんげつ","meaning":"this month","sentence":"今月は忙しい日が続いています。","sentence_en":"Busy days have been continuing this month."}]},
    {"character":"才","onyomi":"サイ","kunyomi":"","meaning":"genius, talent, age (years)",
     "compounds":[
         {"word":"才能","reading":"さいのう","meaning":"talent; ability","sentence":"彼女には音楽の才能があります。","sentence_en":"She has a talent for music."},
         {"word":"二十歳","reading":"はたち","meaning":"20 years old","sentence":"来年、二十歳になります。","sentence_en":"I will turn 20 next year."},
         {"word":"天才","reading":"てんさい","meaning":"genius","sentence":"彼は数学の天才と言われています。","sentence_en":"He is said to be a mathematics genius."},
         {"word":"秀才","reading":"しゅうさい","meaning":"gifted person; prodigy","sentence":"彼女はクラスの秀才として知られています。","sentence_en":"She is known as the most gifted student in class."}]},
    {"character":"作","onyomi":"サク、サ","kunyomi":"つく・る","meaning":"make, create, produce",
     "compounds":[
         {"word":"作る","reading":"つくる","meaning":"to make; to create","sentence":"母が手料理を作ってくれました。","sentence_en":"My mother made a homemade meal for me."},
         {"word":"作品","reading":"さくひん","meaning":"work (of art/literature)","sentence":"この作品は世界中で有名です。","sentence_en":"This work is famous throughout the world."},
         {"word":"作家","reading":"さっか","meaning":"writer; author","sentence":"彼はベストセラーの作家です。","sentence_en":"He is a best-selling author."},
         {"word":"工作","reading":"こうさく","meaning":"craft work; handicraft","sentence":"学校で紙工作をしました。","sentence_en":"I did paper crafts at school."}]},
    {"character":"産","onyomi":"サン","kunyomi":"う・まれる、うぶ","meaning":"produce, birth, property",
     "compounds":[
         {"word":"生産","reading":"せいさん","meaning":"production; manufacturing","sentence":"この工場での生産量は年々増えています。","sentence_en":"The production volume at this factory increases year by year."},
         {"word":"農産物","reading":"のうさんぶつ","meaning":"agricultural products","sentence":"地元の農産物を直売所で買います。","sentence_en":"I buy local agricultural products at the direct sales store."},
         {"word":"国産","reading":"こくさん","meaning":"domestic product","sentence":"国産の食材を使った料理が好きです。","sentence_en":"I like dishes made with domestic ingredients."},
         {"word":"遺産","reading":"いさん","meaning":"heritage; inheritance","sentence":"世界遺産を訪れるのが夢です。","sentence_en":"It is my dream to visit World Heritage Sites."}]},
    {"character":"算","onyomi":"サン","kunyomi":"","meaning":"calculate, count, arithmetic",
     "compounds":[
         {"word":"計算","reading":"けいさん","meaning":"calculation; computation","sentence":"電卓で計算しました。","sentence_en":"I calculated with a calculator."},
         {"word":"算数","reading":"さんすう","meaning":"arithmetic; math (elementary)","sentence":"小学校で算数を勉強しています。","sentence_en":"I study arithmetic at elementary school."},
         {"word":"予算","reading":"よさん","meaning":"budget","sentence":"旅行の予算を決めました。","sentence_en":"I decided on the travel budget."},
         {"word":"暗算","reading":"あんざん","meaning":"mental arithmetic","sentence":"暗算が得意な人はすごいと思います。","sentence_en":"I think people who are good at mental arithmetic are amazing."}]},
    {"character":"市","onyomi":"シ","kunyomi":"いち","meaning":"city, market",
     "compounds":[
         {"word":"市場","reading":"しじょう","meaning":"market; marketplace","sentence":"新鮮な野菜を市場で買います。","sentence_en":"I buy fresh vegetables at the market."},
         {"word":"都市","reading":"とし","meaning":"city; urban area","sentence":"大都市に住むのは便利ですが物価が高い。","sentence_en":"Living in a big city is convenient, but prices are high."},
         {"word":"市内","reading":"しない","meaning":"within the city","sentence":"市内の観光地を回りました。","sentence_en":"I visited tourist spots within the city."},
         {"word":"市民","reading":"しみん","meaning":"citizen; resident","sentence":"市民がお祭りに参加しました。","sentence_en":"Citizens participated in the festival."}]},
    {"character":"姉","onyomi":"シ","kunyomi":"あね","meaning":"older sister",
     "compounds":[
         {"word":"姉","reading":"あね","meaning":"older sister (own)","sentence":"姉は大学院で勉強しています。","sentence_en":"My older sister studies at graduate school."},
         {"word":"お姉さん","reading":"おねえさん","meaning":"older sister (someone else's)","sentence":"彼女のお姉さんは医者です。","sentence_en":"Her older sister is a doctor."},
         {"word":"義姉","reading":"ぎし","meaning":"sister-in-law","sentence":"義姉と一緒に料理をしました。","sentence_en":"I cooked together with my sister-in-law."},
         {"word":"長姉","reading":"ちょうし","meaning":"eldest sister","sentence":"長姉は家族の中で一番しっかりしています。","sentence_en":"The eldest sister is the most dependable in the family."}]},
    {"character":"思","onyomi":"シ","kunyomi":"おも・う","meaning":"think, feel, consider",
     "compounds":[
         {"word":"思う","reading":"おもう","meaning":"to think; to feel","sentence":"あなたの意見は正しいと思います。","sentence_en":"I think your opinion is correct."},
         {"word":"思い出","reading":"おもいで","meaning":"memory; recollection","sentence":"子供のころの思い出を話しました。","sentence_en":"I talked about memories from childhood."},
         {"word":"思い切り","reading":"おもいきり","meaning":"with all one's might","sentence":"思い切り走って一位になりました。","sentence_en":"I ran with all my might and finished first."},
         {"word":"不思議","reading":"ふしぎ","meaning":"mysterious; wonder","sentence":"不思議な夢を見ました。","sentence_en":"I had a mysterious dream."}]},
    {"character":"紙","onyomi":"シ","kunyomi":"かみ","meaning":"paper",
     "compounds":[
         {"word":"紙","reading":"かみ","meaning":"paper","sentence":"紙に名前を書いてください。","sentence_en":"Please write your name on the paper."},
         {"word":"新聞紙","reading":"しんぶんし","meaning":"newspaper (paper)","sentence":"新聞紙でゴミ箱を作りました。","sentence_en":"I made a trash can out of newspaper."},
         {"word":"手紙","reading":"てがみ","meaning":"letter","sentence":"友達に手紙を書きました。","sentence_en":"I wrote a letter to my friend."},
         {"word":"色紙","reading":"しきし","meaning":"colored paper; autograph card","sentence":"色紙に好きな言葉を書きました。","sentence_en":"I wrote my favorite phrase on the colored paper."}]},
    {"character":"自","onyomi":"ジ、シ","kunyomi":"みずか・ら","meaning":"self, oneself",
     "compounds":[
         {"word":"自分","reading":"じぶん","meaning":"oneself","sentence":"自分の意見を自信を持って言いましょう。","sentence_en":"Let's state your own opinion with confidence."},
         {"word":"自転車","reading":"じてんしゃ","meaning":"bicycle","sentence":"自転車で学校に通っています。","sentence_en":"I commute to school by bicycle."},
         {"word":"自然","reading":"しぜん","meaning":"nature","sentence":"自然の中でキャンプをするのが好きです。","sentence_en":"I like camping in nature."},
         {"word":"自由","reading":"じゆう","meaning":"freedom; liberty","sentence":"自由な時間に読書をします。","sentence_en":"I read books in my free time."}]},
    {"character":"室","onyomi":"シツ","kunyomi":"むろ","meaning":"room, chamber",
     "compounds":[
         {"word":"教室","reading":"きょうしつ","meaning":"classroom","sentence":"教室で日本語を勉強しています。","sentence_en":"I study Japanese in the classroom."},
         {"word":"洗面室","reading":"せんめんしつ","meaning":"washroom; bathroom","sentence":"朝、洗面室で歯を磨きます。","sentence_en":"I brush my teeth in the washroom in the morning."},
         {"word":"個室","reading":"こしつ","meaning":"private room","sentence":"病院で個室に入院しました。","sentence_en":"I was admitted to a private room at the hospital."},
         {"word":"室内","reading":"しつない","meaning":"indoors; inside a room","sentence":"雨の日は室内で遊びます。","sentence_en":"On rainy days, I play indoors."}]},
    {"character":"質","onyomi":"シツ、シチ","kunyomi":"たち、ちち","meaning":"quality, nature, substance",
     "compounds":[
         {"word":"質問","reading":"しつもん","meaning":"question","sentence":"先生に質問があります。","sentence_en":"I have a question for the teacher."},
         {"word":"品質","reading":"ひんしつ","meaning":"quality (of a product)","sentence":"この製品は品質が高い。","sentence_en":"This product is of high quality."},
         {"word":"物質","reading":"ぶっしつ","meaning":"matter; substance","sentence":"有害な物質が環境に影響を与えます。","sentence_en":"Harmful substances affect the environment."},
         {"word":"体質","reading":"たいしつ","meaning":"constitution; physical makeup","sentence":"アレルギー体質なので食べ物に気をつけます。","sentence_en":"I have an allergic constitution, so I am careful about food."}]},
    {"character":"写","onyomi":"シャ","kunyomi":"うつ・す、うつ・る","meaning":"copy, photograph, reflect",
     "compounds":[
         {"word":"写真","reading":"しゃしん","meaning":"photograph","sentence":"旅行でたくさん写真を撮りました。","sentence_en":"I took many photographs on my trip."},
         {"word":"写す","reading":"うつす","meaning":"to copy; to photograph","sentence":"ノートに黒板の内容を写しました。","sentence_en":"I copied the contents of the blackboard into my notebook."},
         {"word":"複写","reading":"ふくしゃ","meaning":"copy; duplicate","sentence":"書類を複写して保管しました。","sentence_en":"I made a copy of the document and stored it."},
         {"word":"描写","reading":"びょうしゃ","meaning":"description; depiction","sentence":"その小説の情景描写はとても美しい。","sentence_en":"The scene description in that novel is very beautiful."}]},
    {"character":"者","onyomi":"シャ","kunyomi":"もの","meaning":"person, one who",
     "compounds":[
         {"word":"患者","reading":"かんじゃ","meaning":"patient (medical)","sentence":"医師が患者を丁寧に診察しました。","sentence_en":"The doctor carefully examined the patient."},
         {"word":"記者","reading":"きしゃ","meaning":"reporter; journalist","sentence":"新聞記者のインタビューを受けました。","sentence_en":"I was interviewed by a newspaper reporter."},
         {"word":"若者","reading":"わかもの","meaning":"young person","sentence":"若者のエネルギーは素晴らしい。","sentence_en":"The energy of young people is wonderful."},
         {"word":"消費者","reading":"しょうひしゃ","meaning":"consumer","sentence":"消費者の権利を守ることが大切です。","sentence_en":"It is important to protect consumer rights."}]},
    {"character":"借","onyomi":"シャク","kunyomi":"か・りる","meaning":"borrow, rent",
     "compounds":[
         {"word":"借りる","reading":"かりる","meaning":"to borrow; to rent","sentence":"図書館で本を借りました。","sentence_en":"I borrowed a book from the library."},
         {"word":"賃借","reading":"ちんしゃく","meaning":"lease; rental","sentence":"マンションを賃借して生活しています。","sentence_en":"I live by renting an apartment."},
         {"word":"借金","reading":"しゃっきん","meaning":"debt","sentence":"借金は早めに返済するべきです。","sentence_en":"Debts should be repaid as soon as possible."},
         {"word":"借用","reading":"しゃくよう","meaning":"borrowing; use on loan","sentence":"書類を借用してコピーしました。","sentence_en":"I borrowed the document and made a copy."}]},
    {"character":"主","onyomi":"シュ、ス","kunyomi":"ぬし、おも","meaning":"master, main, chief, lord",
     "compounds":[
         {"word":"主人","reading":"しゅじん","meaning":"husband; master; head of household","sentence":"主人はいつも6時に帰宅します。","sentence_en":"My husband always returns home at 6."},
         {"word":"主に","reading":"おもに","meaning":"mainly; chiefly","sentence":"この店は主に若い人たちに人気があります。","sentence_en":"This shop is mainly popular among young people."},
         {"word":"主食","reading":"しゅしょく","meaning":"staple food","sentence":"日本人の主食はご飯です。","sentence_en":"The staple food of Japanese people is rice."},
         {"word":"民主主義","reading":"みんしゅしゅぎ","meaning":"democracy","sentence":"民主主義は国民の意見を大切にします。","sentence_en":"Democracy values the opinions of its citizens."}]},
    {"character":"取","onyomi":"シュ","kunyomi":"と・る","meaning":"take, fetch, get",
     "compounds":[
         {"word":"取る","reading":"とる","meaning":"to take; to get","sentence":"写真を取ってもいいですか。","sentence_en":"May I take a photo?"},
         {"word":"取り出す","reading":"とりだす","meaning":"to take out","sentence":"かばんから財布を取り出しました。","sentence_en":"I took my wallet out of my bag."},
         {"word":"受け取る","reading":"うけとる","meaning":"to receive","sentence":"荷物を受け取りました。","sentence_en":"I received the parcel."},
         {"word":"取り消す","reading":"とりけす","meaning":"to cancel","sentence":"予約を取り消しました。","sentence_en":"I cancelled the reservation."}]},
    {"character":"守","onyomi":"シュ、ス","kunyomi":"まも・る、もり","meaning":"protect, guard, obey",
     "compounds":[
         {"word":"守る","reading":"まもる","meaning":"to protect; to defend","sentence":"交通ルールを守ってください。","sentence_en":"Please follow traffic rules."},
         {"word":"お守り","reading":"おまもり","meaning":"amulet; charm","sentence":"神社でお守りを買いました。","sentence_en":"I bought a good luck charm at the shrine."},
         {"word":"子守","reading":"こもり","meaning":"babysitting","sentence":"妹の子守をするのが好きです。","sentence_en":"I like babysitting my little sister."},
         {"word":"保守","reading":"ほしゅ","meaning":"maintenance; conservatism","sentence":"システムの保守作業を行いました。","sentence_en":"I performed maintenance work on the system."}]},
    {"character":"手","onyomi":"シュ","kunyomi":"て、た","meaning":"hand, skill",
     "compounds":[
         {"word":"手紙","reading":"てがみ","meaning":"letter","sentence":"祖母に手紙を書きました。","sentence_en":"I wrote a letter to my grandmother."},
         {"word":"上手","reading":"じょうず","meaning":"skilled; good at","sentence":"彼女はピアノが上手です。","sentence_en":"She is skilled at the piano."},
         {"word":"選手","reading":"せんしゅ","meaning":"athlete; player","sentence":"オリンピック選手を目指して練習しています。","sentence_en":"I practice aiming to become an Olympic athlete."},
         {"word":"握手","reading":"あくしゅ","meaning":"handshake","sentence":"試合後に相手と握手しました。","sentence_en":"I shook hands with my opponent after the match."}]},
    {"character":"週","onyomi":"シュウ","kunyomi":"","meaning":"week",
     "compounds":[
         {"word":"今週","reading":"こんしゅう","meaning":"this week","sentence":"今週は忙しくて会えません。","sentence_en":"I am busy this week and cannot meet."},
         {"word":"来週","reading":"らいしゅう","meaning":"next week","sentence":"来週から新しい仕事が始まります。","sentence_en":"A new job starts next week."},
         {"word":"毎週","reading":"まいしゅう","meaning":"every week","sentence":"毎週土曜日に図書館へ行きます。","sentence_en":"I go to the library every Saturday."},
         {"word":"週末","reading":"しゅうまつ","meaning":"weekend","sentence":"週末は家族と過ごします。","sentence_en":"I spend the weekend with my family."}]},
    {"character":"春","onyomi":"シュン","kunyomi":"はる","meaning":"spring (season)",
     "compounds":[
         {"word":"春","reading":"はる","meaning":"spring","sentence":"春になると桜がきれいに咲きます。","sentence_en":"When spring comes, the cherry blossoms bloom beautifully."},
         {"word":"春休み","reading":"はるやすみ","meaning":"spring break","sentence":"春休みに旅行する予定があります。","sentence_en":"I plan to travel during spring break."},
         {"word":"青春","reading":"せいしゅん","meaning":"youth; adolescence","sentence":"高校時代の青春がなつかしいです。","sentence_en":"I am nostalgic for my high school youth."},
         {"word":"春分","reading":"しゅんぶん","meaning":"spring equinox","sentence":"春分の日は昼と夜の長さが同じです。","sentence_en":"On the spring equinox, the day and night are the same length."}]},
    {"character":"少","onyomi":"ショウ","kunyomi":"すく・ない、すこ・し","meaning":"few, little, small",
     "compounds":[
         {"word":"少し","reading":"すこし","meaning":"a little; a few","sentence":"もう少し待ってください。","sentence_en":"Please wait a little longer."},
         {"word":"少ない","reading":"すくない","meaning":"few; scarce","sentence":"この町は若い人が少ない。","sentence_en":"There are few young people in this town."},
         {"word":"少年","reading":"しょうねん","meaning":"boy; youth","sentence":"その少年は礼儀正しい。","sentence_en":"That boy is polite."},
         {"word":"最少","reading":"さいしょう","meaning":"minimum; least","sentence":"最少人数で開催します。","sentence_en":"We will hold it with the minimum number of people."}]},
    {"character":"場","onyomi":"ジョウ","kunyomi":"ば","meaning":"place, spot, scene, occasion",
     "compounds":[
         {"word":"場所","reading":"ばしょ","meaning":"place; location","sentence":"集合場所は駅の前です。","sentence_en":"The meeting place is in front of the station."},
         {"word":"工場","reading":"こうじょう","meaning":"factory","sentence":"この工場では車が作られています。","sentence_en":"Cars are made at this factory."},
         {"word":"空港","reading":"くうこう","meaning":"airport","sentence":"空港で友達を見送りました。","sentence_en":"I saw off my friend at the airport."},
         {"word":"市場","reading":"しじょう","meaning":"market","sentence":"魚市場で新鮮な魚を買いました。","sentence_en":"I bought fresh fish at the fish market."}]},
    {"character":"色","onyomi":"ショク、シキ","kunyomi":"いろ","meaning":"color, appearance",
     "compounds":[
         {"word":"色","reading":"いろ","meaning":"color","sentence":"彼女のお気に入りの色は青です。","sentence_en":"Her favorite color is blue."},
         {"word":"景色","reading":"けしき","meaning":"scenery; landscape","sentence":"山の頂上からの景色は素晴らしかった。","sentence_en":"The scenery from the mountain top was wonderful."},
         {"word":"色紙","reading":"いろがみ","meaning":"colored paper","sentence":"折り紙用の色紙を買いました。","sentence_en":"I bought colored paper for origami."},
         {"word":"特色","reading":"とくしょく","meaning":"characteristic; feature","sentence":"この地方の特色ある食文化を体験しました。","sentence_en":"I experienced the distinctive food culture of this region."}]},
    {"character":"食","onyomi":"ショク、ジキ","kunyomi":"た・べる","meaning":"eat, food",
     "compounds":[
         {"word":"食事","reading":"しょくじ","meaning":"meal","sentence":"一日三回食事をとります。","sentence_en":"I have three meals a day."},
         {"word":"食べ物","reading":"たべもの","meaning":"food","sentence":"好きな食べ物はお寿司です。","sentence_en":"My favorite food is sushi."},
         {"word":"外食","reading":"がいしょく","meaning":"eating out","sentence":"週に一度外食します。","sentence_en":"I eat out once a week."},
         {"word":"食欲","reading":"しょくよく","meaning":"appetite","sentence":"風邪で食欲がなくなりました。","sentence_en":"I lost my appetite because of a cold."}]},
    {"character":"心","onyomi":"シン","kunyomi":"こころ","meaning":"heart, mind, spirit",
     "compounds":[
         {"word":"心配","reading":"しんぱい","meaning":"worry; concern","sentence":"試験のことが心配です。","sentence_en":"I am worried about the exam."},
         {"word":"安心","reading":"あんしん","meaning":"relief; peace of mind","sentence":"彼の笑顔を見て安心しました。","sentence_en":"I felt relieved when I saw his smile."},
         {"word":"関心","reading":"かんしん","meaning":"interest; concern","sentence":"環境問題に強い関心を持っています。","sentence_en":"I have strong interest in environmental issues."},
         {"word":"中心","reading":"ちゅうしん","meaning":"center; core","sentence":"東京は日本の経済の中心です。","sentence_en":"Tokyo is the economic center of Japan."}]},
    {"character":"新","onyomi":"シン","kunyomi":"あたら・しい、あら・た","meaning":"new, fresh, recent",
     "compounds":[
         {"word":"新しい","reading":"あたらしい","meaning":"new","sentence":"新しいスマートフォンを買いました。","sentence_en":"I bought a new smartphone."},
         {"word":"新幹線","reading":"しんかんせん","meaning":"bullet train","sentence":"東京から大阪まで新幹線で行きました。","sentence_en":"I went from Tokyo to Osaka by bullet train."},
         {"word":"更新","reading":"こうしん","meaning":"renewal; update","sentence":"パスワードを定期的に更新してください。","sentence_en":"Please update your password regularly."},
         {"word":"新聞","reading":"しんぶん","meaning":"newspaper","sentence":"毎朝新聞を読む習慣があります。","sentence_en":"I have a habit of reading the newspaper every morning."}]},
    {"character":"親","onyomi":"シン","kunyomi":"おや、した・しい","meaning":"parent, intimate",
     "compounds":[
         {"word":"親","reading":"おや","meaning":"parent","sentence":"親に感謝の気持ちを伝えました。","sentence_en":"I expressed my gratitude to my parents."},
         {"word":"親切","reading":"しんせつ","meaning":"kind; kindness","sentence":"駅で親切な人に道を教えてもらいました。","sentence_en":"A kind person at the station told me the way."},
         {"word":"両親","reading":"りょうしん","meaning":"both parents","sentence":"両親は田舎に住んでいます。","sentence_en":"Both my parents live in the countryside."},
         {"word":"親友","reading":"しんゆう","meaning":"close friend; best friend","sentence":"高校時代からの親友がいます。","sentence_en":"I have a close friend from high school days."}]},
    {"character":"図","onyomi":"ズ、ト","kunyomi":"はか・る","meaning":"diagram, map, plan, figure",
     "compounds":[
         {"word":"図書館","reading":"としょかん","meaning":"library","sentence":"図書館で静かに勉強しています。","sentence_en":"I study quietly at the library."},
         {"word":"図形","reading":"ずけい","meaning":"figure; shape","sentence":"算数で図形の面積を計算しました。","sentence_en":"I calculated the area of figures in math."},
         {"word":"地図","reading":"ちず","meaning":"map","sentence":"地図を見ながら目的地を探しました。","sentence_en":"I looked for my destination while looking at the map."},
         {"word":"図る","reading":"はかる","meaning":"to plan; to aim for","sentence":"効率化を図るために工夫しました。","sentence_en":"I devised ideas to aim for efficiency."}]},
    {"character":"数","onyomi":"スウ、ス","kunyomi":"かず、かぞ・える","meaning":"number, count",
     "compounds":[
         {"word":"数学","reading":"すうがく","meaning":"mathematics","sentence":"数学の問題を解くのが好きです。","sentence_en":"I like solving math problems."},
         {"word":"数える","reading":"かぞえる","meaning":"to count","sentence":"参加者の数を数えました。","sentence_en":"I counted the number of participants."},
         {"word":"少数","reading":"しょうすう","meaning":"a small number; minority","sentence":"少数意見も尊重しましょう。","sentence_en":"Let's also respect minority opinions."},
         {"word":"複数","reading":"ふくすう","meaning":"plural; multiple","sentence":"複数の選択肢から選んでください。","sentence_en":"Please choose from multiple options."}]},
    {"character":"世","onyomi":"セイ、セ","kunyomi":"よ","meaning":"world, era, generation",
     "compounds":[
         {"word":"世界","reading":"せかい","meaning":"the world","sentence":"世界平和のために努力したい。","sentence_en":"I want to work for world peace."},
         {"word":"世紀","reading":"せいき","meaning":"century","sentence":"21世紀は情報技術の時代です。","sentence_en":"The 21st century is the age of information technology."},
         {"word":"世代","reading":"せだい","meaning":"generation","sentence":"若い世代の意見を聞くことが大切です。","sentence_en":"It is important to listen to the opinions of the younger generation."},
         {"word":"世話","reading":"せわ","meaning":"care; looking after","sentence":"植物の世話をするのが好きです。","sentence_en":"I like taking care of plants."}]},
    {"character":"正","onyomi":"セイ、ショウ","kunyomi":"ただ・しい、まさ","meaning":"correct, right, true",
     "compounds":[
         {"word":"正しい","reading":"ただしい","meaning":"correct; right","sentence":"正しい答えを選んでください。","sentence_en":"Please choose the correct answer."},
         {"word":"正直","reading":"しょうじき","meaning":"honest; honesty","sentence":"正直に話してくれてありがとう。","sentence_en":"Thank you for speaking honestly."},
         {"word":"修正","reading":"しゅうせい","meaning":"correction; revision","sentence":"レポートを修正して提出しました。","sentence_en":"I revised the report and submitted it."},
         {"word":"正月","reading":"しょうがつ","meaning":"New Year","sentence":"正月は家族と一緒に過ごします。","sentence_en":"I spend New Year with my family."}]},
    {"character":"声","onyomi":"セイ、ショウ","kunyomi":"こえ","meaning":"voice, sound",
     "compounds":[
         {"word":"声","reading":"こえ","meaning":"voice","sentence":"彼女の声はとても優しくて聞きやすい。","sentence_en":"Her voice is very gentle and easy to listen to."},
         {"word":"大声","reading":"おおごえ","meaning":"loud voice","sentence":"大声で笑いました。","sentence_en":"I laughed loudly."},
         {"word":"歌声","reading":"うたごえ","meaning":"singing voice","sentence":"彼の歌声は感動的でした。","sentence_en":"His singing voice was moving."},
         {"word":"声優","reading":"せいゆう","meaning":"voice actor","sentence":"憧れの声優にサインをもらいました。","sentence_en":"I got the autograph of my favorite voice actor."}]},
    {"character":"切","onyomi":"セツ、サイ","kunyomi":"き・る、き・れる","meaning":"cut, sever, crucial",
     "compounds":[
         {"word":"大切","reading":"たいせつ","meaning":"important; precious","sentence":"家族はとても大切な存在です。","sentence_en":"Family is a very important presence."},
         {"word":"切る","reading":"きる","meaning":"to cut","sentence":"包丁でリンゴを切りました。","sentence_en":"I cut the apple with a kitchen knife."},
         {"word":"親切","reading":"しんせつ","meaning":"kindness","sentence":"見知らぬ人に親切にしてもらいました。","sentence_en":"A stranger was kind to me."},
         {"word":"切符","reading":"きっぷ","meaning":"ticket","sentence":"電車の切符を買いました。","sentence_en":"I bought a train ticket."}]},
    {"character":"専","onyomi":"セン","kunyomi":"もっぱ・ら","meaning":"exclusive, specialty, solely",
     "compounds":[
         {"word":"専門","reading":"せんもん","meaning":"specialty; major","sentence":"彼女の専門は化学です。","sentence_en":"Her specialty is chemistry."},
         {"word":"専門家","reading":"せんもんか","meaning":"expert; specialist","sentence":"専門家に相談することをお勧めします。","sentence_en":"I recommend consulting an expert."},
         {"word":"専用","reading":"せんよう","meaning":"exclusive use; dedicated","sentence":"このパスワードは専用のものです。","sentence_en":"This password is for exclusive use."},
         {"word":"専攻","reading":"せんこう","meaning":"major (academic)","sentence":"大学で日本語学を専攻しています。","sentence_en":"I am majoring in Japanese linguistics at university."}]},
    {"character":"送","onyomi":"ソウ","kunyomi":"おく・る","meaning":"send, dispatch, give",
     "compounds":[
         {"word":"送る","reading":"おくる","meaning":"to send; to escort","sentence":"友達に誕生日プレゼントを送りました。","sentence_en":"I sent a birthday present to my friend."},
         {"word":"放送","reading":"ほうそう","meaning":"broadcast","sentence":"毎晩8時にニュースが放送されます。","sentence_en":"The news is broadcast every evening at 8."},
         {"word":"送別","reading":"そうべつ","meaning":"farewell","sentence":"転勤する同僚の送別会を開きました。","sentence_en":"We held a farewell party for a colleague transferring jobs."},
         {"word":"輸送","reading":"ゆそう","meaning":"transportation; shipment","sentence":"商品を輸送する手段を検討しています。","sentence_en":"We are considering ways to transport the goods."}]},
    {"character":"族","onyomi":"ゾク","kunyomi":"","meaning":"family, tribe, group",
     "compounds":[
         {"word":"家族","reading":"かぞく","meaning":"family","sentence":"家族と一緒に夕食を食べました。","sentence_en":"I ate dinner together with my family."},
         {"word":"民族","reading":"みんぞく","meaning":"ethnic group; people","sentence":"この国には様々な民族が住んでいます。","sentence_en":"Various ethnic groups live in this country."},
         {"word":"親族","reading":"しんぞく","meaning":"relatives","sentence":"お盆に親族が集まりました。","sentence_en":"Relatives gathered during the Obon holiday."},
         {"word":"氏族","reading":"しぞく","meaning":"clan; family","sentence":"歴史的な氏族について調べました。","sentence_en":"I researched historical clans."}]},
    {"character":"台","onyomi":"ダイ、タイ","kunyomi":"","meaning":"stand, counter for machines, platform",
     "compounds":[
         {"word":"台所","reading":"だいどころ","meaning":"kitchen","sentence":"台所で料理を作っています。","sentence_en":"I am cooking in the kitchen."},
         {"word":"台風","reading":"たいふう","meaning":"typhoon","sentence":"大きな台風が来ると聞きました。","sentence_en":"I heard a large typhoon is coming."},
         {"word":"舞台","reading":"ぶたい","meaning":"stage","sentence":"初めて舞台に立ちました。","sentence_en":"I stood on stage for the first time."},
         {"word":"台本","reading":"だいほん","meaning":"script; screenplay","sentence":"俳優が台本を読んでいます。","sentence_en":"The actor is reading the script."}]},
    {"character":"体","onyomi":"タイ、テイ","kunyomi":"からだ","meaning":"body, substance, style",
     "compounds":[
         {"word":"体育","reading":"たいいく","meaning":"physical education","sentence":"体育の授業でサッカーをしました。","sentence_en":"I played soccer in physical education class."},
         {"word":"身体","reading":"しんたい","meaning":"body","sentence":"健康な身体を保つことが大切です。","sentence_en":"It is important to maintain a healthy body."},
         {"word":"体験","reading":"たいけん","meaning":"experience; firsthand experience","sentence":"農業体験をするツアーに参加しました。","sentence_en":"I participated in a tour for farming experience."},
         {"word":"全体","reading":"ぜんたい","meaning":"the whole; overall","sentence":"全体的に見て良い結果でした。","sentence_en":"Overall, it was a good result."}]},
    {"character":"代","onyomi":"ダイ、タイ","kunyomi":"か・わる、しろ","meaning":"generation, substitute, age, charge",
     "compounds":[
         {"word":"時代","reading":"じだい","meaning":"era; period","sentence":"江戸時代の文化について学びました。","sentence_en":"I learned about the culture of the Edo period."},
         {"word":"代表","reading":"だいひょう","meaning":"representative","sentence":"クラスの代表として発表しました。","sentence_en":"I gave a presentation as the class representative."},
         {"word":"交代","reading":"こうたい","meaning":"alternation; takeover","sentence":"担当者が交代しました。","sentence_en":"The person in charge has changed."},
         {"word":"現代","reading":"げんだい","meaning":"modern times; the present day","sentence":"現代の技術は目覚ましく発展しています。","sentence_en":"Modern technology is developing remarkably."}]},
    {"character":"題","onyomi":"ダイ","kunyomi":"","meaning":"title, topic, subject, question",
     "compounds":[
         {"word":"問題","reading":"もんだい","meaning":"problem; question","sentence":"難しい問題でも諦めずに挑戦します。","sentence_en":"Even for difficult problems, I challenge without giving up."},
         {"word":"話題","reading":"わだい","meaning":"topic of conversation","sentence":"最近の話題はAI技術です。","sentence_en":"The recent topic of conversation is AI technology."},
         {"word":"題名","reading":"だいめい","meaning":"title (of a work)","sentence":"この映画の題名を教えてください。","sentence_en":"Please tell me the title of this movie."},
         {"word":"課題","reading":"かだい","meaning":"assignment; task","sentence":"今週の課題を提出しました。","sentence_en":"I submitted this week's assignment."}]},
    {"character":"着","onyomi":"チャク、ジャク","kunyomi":"き・る、つ・く","meaning":"wear, arrive, attach",
     "compounds":[
         {"word":"着る","reading":"きる","meaning":"to wear (clothing)","sentence":"今日は青いコートを着ています。","sentence_en":"Today I am wearing a blue coat."},
         {"word":"着く","reading":"つく","meaning":"to arrive","sentence":"空港に定刻通り着きました。","sentence_en":"I arrived at the airport on schedule."},
         {"word":"洋服","reading":"ようふく","meaning":"Western-style clothes","sentence":"洋服ダンスに服をしまいました。","sentence_en":"I put the clothes in the wardrobe."},
         {"word":"上着","reading":"うわぎ","meaning":"jacket; outer garment","sentence":"寒いので上着を着てください。","sentence_en":"It is cold, so please put on your jacket."}]},
    {"character":"注","onyomi":"チュウ","kunyomi":"そそ・ぐ","meaning":"pour, inject, concentrate on, note",
     "compounds":[
         {"word":"注意","reading":"ちゅうい","meaning":"attention; caution","sentence":"道路を渡るときは注意してください。","sentence_en":"Please be careful when crossing the road."},
         {"word":"注文","reading":"ちゅうもん","meaning":"order (at a restaurant)","sentence":"レストランで食事を注文しました。","sentence_en":"I ordered food at the restaurant."},
         {"word":"注射","reading":"ちゅうしゃ","meaning":"injection; shot","sentence":"インフルエンザの注射を受けました。","sentence_en":"I received a flu shot."},
         {"word":"注目","reading":"ちゅうもく","meaning":"attention; notice","sentence":"この選手は世界中から注目されています。","sentence_en":"This athlete is receiving attention from around the world."}]},
    {"character":"昼","onyomi":"チュウ","kunyomi":"ひる","meaning":"daytime, noon, lunch",
     "compounds":[
         {"word":"昼ご飯","reading":"ひるごはん","meaning":"lunch","sentence":"昼ご飯は同僚と一緒に食べました。","sentence_en":"I ate lunch with my colleague."},
         {"word":"昼間","reading":"ひるま","meaning":"daytime; during the day","sentence":"昼間は仕事をして夜に勉強します。","sentence_en":"I work during the day and study at night."},
         {"word":"昼寝","reading":"ひるね","meaning":"nap","sentence":"休日に短い昼寝をしました。","sentence_en":"I took a short nap on the holiday."},
         {"word":"正午","reading":"しょうご","meaning":"noon; midday","sentence":"正午に昼食をとります。","sentence_en":"I have lunch at noon."}]},
    {"character":"長","onyomi":"チョウ","kunyomi":"なが・い、おさ","meaning":"long, leader, chief",
     "compounds":[
         {"word":"長い","reading":"ながい","meaning":"long","sentence":"この道はとても長いです。","sentence_en":"This road is very long."},
         {"word":"校長","reading":"こうちょう","meaning":"school principal","sentence":"校長先生がスピーチをしました。","sentence_en":"The principal gave a speech."},
         {"word":"成長","reading":"せいちょう","meaning":"growth; development","sentence":"子供の成長を見守るのは喜びです。","sentence_en":"Watching a child grow is a joy."},
         {"word":"所長","reading":"しょちょう","meaning":"director (of an institute)","sentence":"研究所の所長が挨拶しました。","sentence_en":"The director of the research institute greeted us."}]},
    {"character":"鳥","onyomi":"チョウ","kunyomi":"とり","meaning":"bird",
     "compounds":[
         {"word":"小鳥","reading":"ことり","meaning":"small bird","sentence":"庭で小鳥が歌っています。","sentence_en":"A small bird is singing in the garden."},
         {"word":"渡り鳥","reading":"わたりどり","meaning":"migratory bird","sentence":"秋になると渡り鳥が南へ飛んでいきます。","sentence_en":"In autumn, migratory birds fly south."},
         {"word":"鳥居","reading":"とりい","meaning":"torii gate (Shinto shrine gate)","sentence":"神社の鳥居をくぐりました。","sentence_en":"I passed through the torii gate of the shrine."},
         {"word":"焼き鳥","reading":"やきとり","meaning":"grilled chicken skewers","sentence":"居酒屋で焼き鳥を注文しました。","sentence_en":"I ordered grilled chicken skewers at the izakaya."}]},
    {"character":"朝","onyomi":"チョウ","kunyomi":"あさ","meaning":"morning, dynasty",
     "compounds":[
         {"word":"朝ご飯","reading":"あさごはん","meaning":"breakfast","sentence":"毎朝7時に朝ご飯を食べます。","sentence_en":"I eat breakfast at 7 every morning."},
         {"word":"今朝","reading":"けさ","meaning":"this morning","sentence":"今朝は少し遅く起きました。","sentence_en":"I woke up a little late this morning."},
         {"word":"朝日","reading":"あさひ","meaning":"morning sun","sentence":"朝日が昇るのを見るのが好きです。","sentence_en":"I like watching the morning sun rise."},
         {"word":"朝礼","reading":"ちょうれい","meaning":"morning assembly","sentence":"会社では毎朝朝礼があります。","sentence_en":"There is a morning assembly at the company every morning."}]},
    {"character":"通","onyomi":"ツウ、ツ","kunyomi":"とお・る、とお・す、かよ・う","meaning":"pass through, commute, via, avenue",
     "compounds":[
         {"word":"通う","reading":"かよう","meaning":"to commute; to attend regularly","sentence":"電車で学校に通っています。","sentence_en":"I commute to school by train."},
         {"word":"交通","reading":"こうつう","meaning":"traffic; transportation","sentence":"交通事故に気をつけてください。","sentence_en":"Please be careful of traffic accidents."},
         {"word":"通じる","reading":"つうじる","meaning":"to connect; to understand","sentence":"この道は駅まで通じています。","sentence_en":"This road connects to the station."},
         {"word":"普通","reading":"ふつう","meaning":"ordinary; usual","sentence":"今日は普通の一日でした。","sentence_en":"Today was an ordinary day."}]},
    {"character":"転","onyomi":"テン","kunyomi":"ころ・がる、ころ・ぶ","meaning":"roll, turn, revolve, change",
     "compounds":[
         {"word":"自転車","reading":"じてんしゃ","meaning":"bicycle","sentence":"自転車で公園を走りました。","sentence_en":"I rode my bicycle in the park."},
         {"word":"運転","reading":"うんてん","meaning":"driving","sentence":"車の運転を練習しています。","sentence_en":"I am practicing driving a car."},
         {"word":"転職","reading":"てんしょく","meaning":"changing jobs","sentence":"来年転職しようと考えています。","sentence_en":"I am thinking of changing jobs next year."},
         {"word":"転ぶ","reading":"ころぶ","meaning":"to fall; to tumble","sentence":"雨で滑って転んでしまいました。","sentence_en":"I slipped in the rain and fell."}]},
    {"character":"電","onyomi":"デン","kunyomi":"","meaning":"electricity, lightning, telegram",
     "compounds":[
         {"word":"電車","reading":"でんしゃ","meaning":"electric train","sentence":"毎日電車で通勤しています。","sentence_en":"I commute by train every day."},
         {"word":"電話","reading":"でんわ","meaning":"telephone","sentence":"友達に電話をかけました。","sentence_en":"I called my friend on the phone."},
         {"word":"電気","reading":"でんき","meaning":"electricity; light","sentence":"電気を消して省エネをします。","sentence_en":"I turn off the lights to save energy."},
         {"word":"電池","reading":"でんち","meaning":"battery","sentence":"リモコンの電池が切れました。","sentence_en":"The battery in the remote control ran out."}]},
    {"character":"働","onyomi":"ドウ","kunyomi":"はたら・く","meaning":"work, labor",
     "compounds":[
         {"word":"働く","reading":"はたらく","meaning":"to work","sentence":"一生懸命働いて夢を実現したい。","sentence_en":"I want to work hard and realize my dreams."},
         {"word":"労働","reading":"ろうどう","meaning":"labor; work","sentence":"労働条件の改善が求められています。","sentence_en":"Improvement of labor conditions is being demanded."},
         {"word":"稼働","reading":"かどう","meaning":"operation; working","sentence":"工場が24時間稼働しています。","sentence_en":"The factory operates 24 hours a day."},
         {"word":"働き方","reading":"はたらきかた","meaning":"way of working","sentence":"働き方改革が日本で進んでいます。","sentence_en":"Work style reform is progressing in Japan."}]},
    {"character":"特","onyomi":"トク","kunyomi":"","meaning":"special, particular",
     "compounds":[
         {"word":"特別","reading":"とくべつ","meaning":"special","sentence":"今日は特別な日なのでケーキを買いました。","sentence_en":"Today is a special day, so I bought a cake."},
         {"word":"特に","reading":"とくに","meaning":"especially; particularly","sentence":"彼は特に数学が得意です。","sentence_en":"He is especially good at math."},
         {"word":"特急","reading":"とっきゅう","meaning":"express train","sentence":"特急電車に乗って早く着きました。","sentence_en":"I took the express train and arrived quickly."},
         {"word":"特徴","reading":"とくちょう","meaning":"characteristic; feature","sentence":"この地方の特徴ある文化を楽しみました。","sentence_en":"I enjoyed the characteristic culture of this region."}]},
    {"character":"肉","onyomi":"ニク","kunyomi":"","meaning":"meat, flesh",
     "compounds":[
         {"word":"牛肉","reading":"ぎゅうにく","meaning":"beef","sentence":"牛肉のステーキを注文しました。","sentence_en":"I ordered a beef steak."},
         {"word":"鶏肉","reading":"とりにく","meaning":"chicken meat","sentence":"鶏肉は低カロリーで健康的です。","sentence_en":"Chicken meat is low in calories and healthy."},
         {"word":"筋肉","reading":"きんにく","meaning":"muscle","sentence":"毎日運動して筋肉をつけています。","sentence_en":"I exercise every day to build muscle."},
         {"word":"肉親","reading":"にくしん","meaning":"blood relative; close relative","sentence":"肉親との別れはつらいです。","sentence_en":"Parting from a blood relative is painful."}]},
    {"character":"荷","onyomi":"カ","kunyomi":"に","meaning":"load, luggage, cargo",
     "compounds":[
         {"word":"荷物","reading":"にもつ","meaning":"luggage","sentence":"重い荷物を持って階段を上りました。","sentence_en":"I carried heavy luggage up the stairs."},
         {"word":"出荷","reading":"しゅっか","meaning":"shipment; dispatch","sentence":"商品の出荷を確認しました。","sentence_en":"I confirmed the shipment of the goods."},
         {"word":"入荷","reading":"にゅうか","meaning":"arrival of goods","sentence":"新しい商品が入荷しました。","sentence_en":"New goods have arrived."},
         {"word":"積み荷","reading":"つみに","meaning":"cargo; load","sentence":"トラックに積み荷を載せました。","sentence_en":"I loaded cargo onto the truck."}]},
    {"character":"馬","onyomi":"バ","kunyomi":"うま、ま","meaning":"horse",
     "compounds":[
         {"word":"馬","reading":"うま","meaning":"horse","sentence":"牧場で馬に乗りました。","sentence_en":"I rode a horse at the ranch."},
         {"word":"競馬","reading":"けいば","meaning":"horse racing","sentence":"競馬場に行ったことがあります。","sentence_en":"I have been to a horse racing track."},
         {"word":"乗馬","reading":"じょうば","meaning":"horse riding","sentence":"乗馬を趣味にしている友達がいます。","sentence_en":"I have a friend who has horse riding as a hobby."},
         {"word":"馬力","reading":"ばりき","meaning":"horsepower","sentence":"この車は強い馬力を持っています。","sentence_en":"This car has great horsepower."}]},
    {"character":"買","onyomi":"バイ","kunyomi":"か・う","meaning":"buy, purchase",
     "compounds":[
         {"word":"買う","reading":"かう","meaning":"to buy","sentence":"スーパーで野菜を買いました。","sentence_en":"I bought vegetables at the supermarket."},
         {"word":"買い物","reading":"かいもの","meaning":"shopping","sentence":"週末に買い物に行きます。","sentence_en":"I go shopping on the weekend."},
         {"word":"購買","reading":"こうばい","meaning":"purchase; buying","sentence":"購買担当の仕事をしています。","sentence_en":"I work in the purchasing department."},
         {"word":"売買","reading":"ばいばい","meaning":"buying and selling; trade","sentence":"不動産の売買を仲介する会社です。","sentence_en":"It is a company that mediates real estate transactions."}]},
    {"character":"倍","onyomi":"バイ","kunyomi":"","meaning":"double, times (multiplication)",
     "compounds":[
         {"word":"二倍","reading":"にばい","meaning":"twice; double","sentence":"今年の売上は去年の二倍になりました。","sentence_en":"This year's sales doubled compared to last year."},
         {"word":"倍増","reading":"ばいぞう","meaning":"doubling; twofold increase","sentence":"会員数が倍増しました。","sentence_en":"The number of members doubled."},
         {"word":"何倍","reading":"なんばい","meaning":"how many times","sentence":"元の何倍の大きさですか。","sentence_en":"How many times larger than the original is it?"},
         {"word":"数倍","reading":"すうばい","meaning":"several times","sentence":"この仕事は以前より数倍難しくなりました。","sentence_en":"This job has become several times more difficult than before."}]},
    {"character":"発","onyomi":"ハツ、ホツ","kunyomi":"た・つ","meaning":"depart, start, discharge, emit",
     "compounds":[
         {"word":"発音","reading":"はつおん","meaning":"pronunciation","sentence":"正しい発音で英語を話したい。","sentence_en":"I want to speak English with correct pronunciation."},
         {"word":"出発","reading":"しゅっぱつ","meaning":"departure","sentence":"電車は午前9時に出発します。","sentence_en":"The train departs at 9 a.m."},
         {"word":"発表","reading":"はっぴょう","meaning":"announcement; presentation","sentence":"研究の結果を発表しました。","sentence_en":"I presented the results of my research."},
         {"word":"開発","reading":"かいはつ","meaning":"development","sentence":"新製品の開発に取り組んでいます。","sentence_en":"I am working on the development of new products."}]},
    {"character":"反","onyomi":"ハン、ホン","kunyomi":"そ・る、そ・らす","meaning":"anti, oppose, reverse",
     "compounds":[
         {"word":"反対","reading":"はんたい","meaning":"opposition; opposite","sentence":"その意見には反対します。","sentence_en":"I am opposed to that opinion."},
         {"word":"反省","reading":"はんせい","meaning":"reflection; self-examination","sentence":"自分の行動を反省しました。","sentence_en":"I reflected on my own actions."},
         {"word":"反応","reading":"はんのう","meaning":"reaction; response","sentence":"新薬の反応を調べています。","sentence_en":"We are investigating the reaction to the new drug."},
         {"word":"違反","reading":"いはん","meaning":"violation; infringement","sentence":"交通違反をしてしまいました。","sentence_en":"I committed a traffic violation."}]},
    {"character":"番","onyomi":"バン","kunyomi":"","meaning":"number, order, watch, guard",
     "compounds":[
         {"word":"番号","reading":"ばんごう","meaning":"number","sentence":"座席番号を確認してください。","sentence_en":"Please check your seat number."},
         {"word":"一番","reading":"いちばん","meaning":"first; most; best","sentence":"クラスで一番成績が良いです。","sentence_en":"I have the best grades in the class."},
         {"word":"番組","reading":"ばんぐみ","meaning":"program (TV/radio)","sentence":"好きなテレビ番組を録画しました。","sentence_en":"I recorded my favorite TV program."},
         {"word":"交番","reading":"こうばん","meaning":"police box","sentence":"交番で道を聞きました。","sentence_en":"I asked for directions at the police box."}]},
    {"character":"病","onyomi":"ビョウ、ヘイ","kunyomi":"や・む、やまい","meaning":"sick, illness",
     "compounds":[
         {"word":"病院","reading":"びょういん","meaning":"hospital","sentence":"体の具合が悪くて病院に行きました。","sentence_en":"I did not feel well and went to the hospital."},
         {"word":"病気","reading":"びょうき","meaning":"illness; sickness","sentence":"病気で学校を休みました。","sentence_en":"I was absent from school because of illness."},
         {"word":"患者","reading":"かんじゃ","meaning":"patient","sentence":"医師が患者を診察しています。","sentence_en":"The doctor is examining the patient."},
         {"word":"入院","reading":"にゅういん","meaning":"hospitalization","sentence":"手術のために入院しました。","sentence_en":"I was hospitalized for surgery."}]},
    {"character":"品","onyomi":"ヒン、ホン","kunyomi":"しな","meaning":"article, goods, quality",
     "compounds":[
         {"word":"品物","reading":"しなもの","meaning":"goods; article","sentence":"この品物はとても丁寧に作られています。","sentence_en":"This article is made very carefully."},
         {"word":"食品","reading":"しょくひん","meaning":"food products","sentence":"スーパーで食品を買いました。","sentence_en":"I bought food products at the supermarket."},
         {"word":"製品","reading":"せいひん","meaning":"manufactured product","sentence":"この会社の製品は高品質で有名です。","sentence_en":"This company's products are famous for high quality."},
         {"word":"品質","reading":"ひんしつ","meaning":"quality","sentence":"品質管理が重要な仕事です。","sentence_en":"Quality control is an important job."}]},
    {"character":"不","onyomi":"フ、ブ","kunyomi":"","meaning":"not, negative, bad",
     "compounds":[
         {"word":"不思議","reading":"ふしぎ","meaning":"mysterious; strange","sentence":"不思議な体験をしました。","sentence_en":"I had a mysterious experience."},
         {"word":"不便","reading":"ふべん","meaning":"inconvenient","sentence":"田舎は交通が不便です。","sentence_en":"The countryside is inconvenient in terms of transportation."},
         {"word":"不満","reading":"ふまん","meaning":"dissatisfaction; discontent","sentence":"仕事に不満を感じていました。","sentence_en":"I was feeling dissatisfied with my job."},
         {"word":"不安","reading":"ふあん","meaning":"anxiety; unease","sentence":"試験の前に不安を感じます。","sentence_en":"I feel anxious before exams."}]},
    {"character":"服","onyomi":"フク","kunyomi":"","meaning":"clothing, obey, dose",
     "compounds":[
         {"word":"洋服","reading":"ようふく","meaning":"Western-style clothing","sentence":"新しい洋服を買いました。","sentence_en":"I bought new Western-style clothing."},
         {"word":"制服","reading":"せいふく","meaning":"uniform","sentence":"学校では制服を着ています。","sentence_en":"I wear a uniform at school."},
         {"word":"服装","reading":"ふくそう","meaning":"clothing; attire","sentence":"面接は服装に気をつけてください。","sentence_en":"Please be mindful of your attire for the interview."},
         {"word":"礼服","reading":"れいふく","meaning":"formal wear; ceremonial dress","sentence":"結婚式には礼服を着ました。","sentence_en":"I wore formal wear to the wedding."}]},
    {"character":"物","onyomi":"ブツ、モツ","kunyomi":"もの","meaning":"thing, object, matter",
     "compounds":[
         {"word":"食べ物","reading":"たべもの","meaning":"food","sentence":"好きな食べ物は何ですか。","sentence_en":"What is your favorite food?"},
         {"word":"買い物","reading":"かいもの","meaning":"shopping","sentence":"デパートで買い物をしました。","sentence_en":"I went shopping at the department store."},
         {"word":"荷物","reading":"にもつ","meaning":"luggage","sentence":"旅行の荷物をまとめました。","sentence_en":"I packed my luggage for the trip."},
         {"word":"植物","reading":"しょくぶつ","meaning":"plant; vegetation","sentence":"植物の世話をするのが趣味です。","sentence_en":"Taking care of plants is my hobby."}]},
    {"character":"文","onyomi":"ブン、モン","kunyomi":"ふみ","meaning":"sentence, writing, literature",
     "compounds":[
         {"word":"文章","reading":"ぶんしょう","meaning":"sentence; writing","sentence":"分かりやすい文章を書くように心がけています。","sentence_en":"I try to write easy-to-understand sentences."},
         {"word":"作文","reading":"さくぶん","meaning":"composition; writing (essay)","sentence":"学校で日本語の作文を書きました。","sentence_en":"I wrote a Japanese composition at school."},
         {"word":"文化","reading":"ぶんか","meaning":"culture","sentence":"日本の文化を深く学びたいです。","sentence_en":"I want to deeply study Japanese culture."},
         {"word":"文法","reading":"ぶんぽう","meaning":"grammar","sentence":"日本語文法の勉強は大変ですが楽しいです。","sentence_en":"Studying Japanese grammar is tough but enjoyable."}]},
    {"character":"平","onyomi":"ヘイ、ビョウ","kunyomi":"たい・ら、ひら","meaning":"flat, peace, even, ordinary",
     "compounds":[
         {"word":"平和","reading":"へいわ","meaning":"peace","sentence":"世界平和のために何ができるか考えます。","sentence_en":"I think about what I can do for world peace."},
         {"word":"平日","reading":"へいじつ","meaning":"weekday","sentence":"平日は仕事が忙しいです。","sentence_en":"Weekdays are busy with work."},
         {"word":"公平","reading":"こうへい","meaning":"fair; impartial","sentence":"みんなに公平に接することが大切です。","sentence_en":"It is important to treat everyone fairly."},
         {"word":"平均","reading":"へいきん","meaning":"average","sentence":"クラスの平均点は75点でした。","sentence_en":"The class average score was 75 points."}]},
    {"character":"方","onyomi":"ホウ","kunyomi":"かた","meaning":"direction, way, person, side",
     "compounds":[
         {"word":"方法","reading":"ほうほう","meaning":"method; way","sentence":"効果的な勉強方法を教えてください。","sentence_en":"Please teach me an effective study method."},
         {"word":"方向","reading":"ほうこう","meaning":"direction","sentence":"駅はどの方向ですか。","sentence_en":"Which direction is the station?"},
         {"word":"行き方","reading":"いきかた","meaning":"how to get there; way to go","sentence":"図書館への行き方を教えてください。","sentence_en":"Please tell me how to get to the library."},
         {"word":"両方","reading":"りょうほう","meaning":"both sides; both ways","sentence":"りんごとバナナの両方が好きです。","sentence_en":"I like both apples and bananas."}]},
    {"character":"毎","onyomi":"マイ","kunyomi":"","meaning":"every, each",
     "compounds":[
         {"word":"毎日","reading":"まいにち","meaning":"every day","sentence":"毎日30分ジョギングをします。","sentence_en":"I jog for 30 minutes every day."},
         {"word":"毎週","reading":"まいしゅう","meaning":"every week","sentence":"毎週日曜日に家族と夕食を食べます。","sentence_en":"I eat dinner with my family every Sunday."},
         {"word":"毎月","reading":"まいつき","meaning":"every month","sentence":"毎月お金を貯金しています。","sentence_en":"I save money every month."},
         {"word":"毎朝","reading":"まいあさ","meaning":"every morning","sentence":"毎朝ストレッチをして体をほぐします。","sentence_en":"I stretch every morning to loosen up my body."}]},
    {"character":"末","onyomi":"マツ、バツ","kunyomi":"すえ","meaning":"end, tip, insignificant",
     "compounds":[
         {"word":"週末","reading":"しゅうまつ","meaning":"weekend","sentence":"週末は家でゆっくり過ごします。","sentence_en":"I spend the weekend relaxing at home."},
         {"word":"月末","reading":"げつまつ","meaning":"end of the month","sentence":"月末に給料が振り込まれます。","sentence_en":"Salary is deposited at the end of the month."},
         {"word":"年末","reading":"ねんまつ","meaning":"year-end","sentence":"年末は大掃除をします。","sentence_en":"I do a big cleaning at year-end."},
         {"word":"末","reading":"すえ","meaning":"end; tip","sentence":"来月の末に旅行に行きます。","sentence_en":"I am going on a trip at the end of next month."}]},
    {"character":"明","onyomi":"メイ、ミョウ","kunyomi":"あか・るい、あ・ける","meaning":"bright, clear, next, dawn",
     "compounds":[
         {"word":"明日","reading":"あした、あす","meaning":"tomorrow","sentence":"明日は早起きしなければなりません。","sentence_en":"I must wake up early tomorrow."},
         {"word":"明るい","reading":"あかるい","meaning":"bright; cheerful","sentence":"この部屋は窓が大きくて明るいです。","sentence_en":"This room is bright because it has large windows."},
         {"word":"説明","reading":"せつめい","meaning":"explanation","sentence":"先生が丁寧に説明してくれました。","sentence_en":"The teacher explained clearly."},
         {"word":"証明","reading":"しょうめい","meaning":"proof; certification","sentence":"身分を証明する書類が必要です。","sentence_en":"A document proving your identity is needed."}]},
    {"character":"目","onyomi":"モク、ボク","kunyomi":"め、ま","meaning":"eye, look, item",
     "compounds":[
         {"word":"目的","reading":"もくてき","meaning":"purpose; goal","sentence":"目的を持って勉強することが大切です。","sentence_en":"It is important to study with a purpose."},
         {"word":"注目","reading":"ちゅうもく","meaning":"attention; focus","sentence":"その事件は世界中から注目されています。","sentence_en":"That incident is drawing attention from around the world."},
         {"word":"目立つ","reading":"めだつ","meaning":"to stand out; to be conspicuous","sentence":"彼女は服の色が目立っています。","sentence_en":"Her clothing color stands out."},
         {"word":"科目","reading":"かもく","meaning":"subject (academic)","sentence":"好きな科目は英語です。","sentence_en":"My favorite subject is English."}]},
    {"character":"問","onyomi":"モン","kunyomi":"と・う、とい、とん","meaning":"question, ask, problem",
     "compounds":[
         {"word":"質問","reading":"しつもん","meaning":"question","sentence":"先生に質問があります。","sentence_en":"I have a question for the teacher."},
         {"word":"問題","reading":"もんだい","meaning":"problem","sentence":"この問題を一緒に考えましょう。","sentence_en":"Let's think about this problem together."},
         {"word":"問い合わせ","reading":"といあわせ","meaning":"inquiry","sentence":"詳しくはお問い合わせください。","sentence_en":"Please contact us for more details."},
         {"word":"難問","reading":"なんもん","meaning":"difficult question; hard problem","sentence":"難問に挑戦するのが好きです。","sentence_en":"I like challenging difficult problems."}]},
    {"character":"夜","onyomi":"ヤ","kunyomi":"よる、よ","meaning":"night, evening",
     "compounds":[
         {"word":"夜","reading":"よる","meaning":"night; evening","sentence":"夜に散歩するのが好きです。","sentence_en":"I like taking walks at night."},
         {"word":"夜中","reading":"よなか","meaning":"midnight; in the middle of the night","sentence":"夜中に目が覚めてしまいました。","sentence_en":"I woke up in the middle of the night."},
         {"word":"今夜","reading":"こんや","meaning":"tonight","sentence":"今夜は友達と食事をします。","sentence_en":"I will eat with friends tonight."},
         {"word":"夜明け","reading":"よあけ","meaning":"dawn; daybreak","sentence":"夜明けに海岸を散歩しました。","sentence_en":"I walked along the coast at dawn."}]},
    {"character":"有","onyomi":"ユウ、ウ","kunyomi":"あ・る","meaning":"have, exist, possess",
     "compounds":[
         {"word":"有名","reading":"ゆうめい","meaning":"famous","sentence":"彼女は世界的に有名な歌手です。","sentence_en":"She is a world-famous singer."},
         {"word":"有利","reading":"ゆうり","meaning":"advantageous","sentence":"その選手は体力的に有利な立場にいます。","sentence_en":"That athlete is in an advantageous position physically."},
         {"word":"所有","reading":"しょゆう","meaning":"ownership; possession","sentence":"この土地は市の所有です。","sentence_en":"This land is owned by the city."},
         {"word":"有効","reading":"ゆうこう","meaning":"valid; effective","sentence":"このチケットは今月末まで有効です。","sentence_en":"This ticket is valid until the end of this month."}]},
    {"character":"用","onyomi":"ヨウ","kunyomi":"もち・いる","meaning":"use, employ, business",
     "compounds":[
         {"word":"用意","reading":"ようい","meaning":"preparation; readiness","sentence":"パーティーの用意をしました。","sentence_en":"I made preparations for the party."},
         {"word":"使用","reading":"しよう","meaning":"use; utilization","sentence":"スマートフォンを使用して調べました。","sentence_en":"I looked it up using my smartphone."},
         {"word":"費用","reading":"ひよう","meaning":"expense; cost","sentence":"旅行の費用を計算しました。","sentence_en":"I calculated the travel expenses."},
         {"word":"用件","reading":"ようけん","meaning":"business; errand","sentence":"用件を手短に話してください。","sentence_en":"Please state your business briefly."}]},
    {"character":"曜","onyomi":"ヨウ","kunyomi":"","meaning":"day of the week",
     "compounds":[
         {"word":"月曜日","reading":"げつようび","meaning":"Monday","sentence":"月曜日から新しい仕事が始まります。","sentence_en":"A new job starts from Monday."},
         {"word":"土曜日","reading":"どようび","meaning":"Saturday","sentence":"土曜日はクラブ活動があります。","sentence_en":"There is club activity on Saturday."},
         {"word":"曜日","reading":"ようび","meaning":"day of the week","sentence":"今日は何曜日ですか。","sentence_en":"What day of the week is it today?"},
         {"word":"日曜日","reading":"にちようび","meaning":"Sunday","sentence":"日曜日に家族と映画を見に行きます。","sentence_en":"I will go to watch a movie with my family on Sunday."}]},
    {"character":"来","onyomi":"ライ","kunyomi":"く・る、き・たる","meaning":"come, next, upcoming",
     "compounds":[
         {"word":"来年","reading":"らいねん","meaning":"next year","sentence":"来年、日本に留学する予定です。","sentence_en":"I plan to study in Japan next year."},
         {"word":"来週","reading":"らいしゅう","meaning":"next week","sentence":"来週から新しいプロジェクトが始まります。","sentence_en":"A new project starts next week."},
         {"word":"将来","reading":"しょうらい","meaning":"the future","sentence":"将来は医者になりたいです。","sentence_en":"I want to become a doctor in the future."},
         {"word":"外来","reading":"がいらい","meaning":"outpatient; foreign-derived","sentence":"外来語を日本語に取り入れた言葉があります。","sentence_en":"There are words borrowed into Japanese from foreign languages."}]},
    {"character":"料","onyomi":"リョウ","kunyomi":"","meaning":"fee, materials, charge, food",
     "compounds":[
         {"word":"料理","reading":"りょうり","meaning":"cooking; cuisine","sentence":"日本料理を習い始めました。","sentence_en":"I started learning Japanese cuisine."},
         {"word":"材料","reading":"ざいりょう","meaning":"ingredients; materials","sentence":"ケーキを作るための材料を買いました。","sentence_en":"I bought ingredients to make a cake."},
         {"word":"料金","reading":"りょうきん","meaning":"fee; charge","sentence":"入場料金はいくらですか。","sentence_en":"How much is the admission fee?"},
         {"word":"無料","reading":"むりょう","meaning":"free of charge","sentence":"このサービスは無料で利用できます。","sentence_en":"This service can be used free of charge."}]},
    {"character":"旅","onyomi":"リョ","kunyomi":"たび","meaning":"travel, journey, trip",
     "compounds":[
         {"word":"旅行","reading":"りょこう","meaning":"travel; trip","sentence":"来月、家族と沖縄へ旅行します。","sentence_en":"Next month, I will travel to Okinawa with my family."},
         {"word":"旅館","reading":"りょかん","meaning":"Japanese inn","sentence":"温泉旅館に泊まりました。","sentence_en":"I stayed at a hot spring inn."},
         {"word":"旅人","reading":"たびびと","meaning":"traveler; wanderer","sentence":"旅人が地図を持って歩いていました。","sentence_en":"A traveler was walking with a map."},
         {"word":"旅費","reading":"りょひ","meaning":"travel expenses","sentence":"旅費を節約するために安いホテルに泊まります。","sentence_en":"I stay at a cheap hotel to save on travel expenses."}]},
    {"character":"両","onyomi":"リョウ","kunyomi":"","meaning":"both, two, quantity",
     "compounds":[
         {"word":"両親","reading":"りょうしん","meaning":"both parents","sentence":"両親はとても優しいです。","sentence_en":"Both my parents are very kind."},
         {"word":"両方","reading":"りょうほう","meaning":"both sides","sentence":"両方の意見を聞いてから決めます。","sentence_en":"I will decide after hearing both opinions."},
         {"word":"両手","reading":"りょうて","meaning":"both hands","sentence":"両手で荷物を持ちました。","sentence_en":"I held the luggage with both hands."},
         {"word":"両替","reading":"りょうがえ","meaning":"money exchange","sentence":"空港で円をドルに両替しました。","sentence_en":"I exchanged yen for dollars at the airport."}]},
    {"character":"力","onyomi":"リョク、リキ","kunyomi":"ちから","meaning":"strength, power, force",
     "compounds":[
         {"word":"力","reading":"ちから","meaning":"strength; power","sentence":"力を合わせて問題を解決しました。","sentence_en":"We joined forces to solve the problem."},
         {"word":"努力","reading":"どりょく","meaning":"effort; endeavor","sentence":"努力することが成功の鍵です。","sentence_en":"Making effort is the key to success."},
         {"word":"体力","reading":"たいりょく","meaning":"physical strength; stamina","sentence":"体力をつけるために毎日運動します。","sentence_en":"I exercise every day to build physical strength."},
         {"word":"電力","reading":"でんりょく","meaning":"electric power","sentence":"再生可能エネルギーで電力を作ります。","sentence_en":"I produce electric power with renewable energy."}]},
    {"character":"練","onyomi":"レン","kunyomi":"ね・る","meaning":"practice, knead, train",
     "compounds":[
         {"word":"練習","reading":"れんしゅう","meaning":"practice; drill","sentence":"毎日ピアノを練習しています。","sentence_en":"I practice the piano every day."},
         {"word":"訓練","reading":"くんれん","meaning":"training; drill","sentence":"消防士は毎日訓練しています。","sentence_en":"Firefighters train every day."},
         {"word":"練る","reading":"ねる","meaning":"to knead; to refine","sentence":"パン生地を丁寧に練りました。","sentence_en":"I carefully kneaded the bread dough."},
         {"word":"洗練","reading":"せんれん","meaning":"refinement; polish","sentence":"洗練されたデザインが人気です。","sentence_en":"Refined design is popular."}]},
    {"character":"路","onyomi":"ロ","kunyomi":"じ、みち","meaning":"road, path, route",
     "compounds":[
         {"word":"道路","reading":"どうろ","meaning":"road; street","sentence":"道路工事で渋滞が起きています。","sentence_en":"Road construction is causing a traffic jam."},
         {"word":"線路","reading":"せんろ","meaning":"railroad track","sentence":"線路に物を落とさないでください。","sentence_en":"Please do not drop things onto the railroad tracks."},
         {"word":"通路","reading":"つうろ","meaning":"passage; aisle","sentence":"通路を塞がないでください。","sentence_en":"Please do not block the passage."},
         {"word":"迷路","reading":"めいろ","meaning":"maze; labyrinth","sentence":"迷路を楽しみながら出口を探しました。","sentence_en":"I enjoyed the maze while looking for the exit."}]},
    {"character":"和","onyomi":"ワ","kunyomi":"やわ・らぐ","meaning":"peace, harmony, Japan, gentle",
     "compounds":[
         {"word":"平和","reading":"へいわ","meaning":"peace","sentence":"平和な世界を作るために努力します。","sentence_en":"I work to create a peaceful world."},
         {"word":"調和","reading":"ちょうわ","meaning":"harmony; balance","sentence":"色の調和を考えてデザインしました。","sentence_en":"I designed with color harmony in mind."},
         {"word":"和食","reading":"わしょく","meaning":"Japanese food","sentence":"和食は世界中で人気があります。","sentence_en":"Japanese food is popular throughout the world."},
         {"word":"和解","reading":"わかい","meaning":"reconciliation; settlement","sentence":"対立していた二人が和解しました。","sentence_en":"The two who were in conflict reconciled."}]},
    {"character":"悪","onyomi":"アク、オ","kunyomi":"わる・い","meaning":"bad, evil, wrong",
     "compounds":[
         {"word":"悪い","reading":"わるい","meaning":"bad; wrong","sentence":"体の調子が悪いです。","sentence_en":"I am not feeling well."},
         {"word":"最悪","reading":"さいあく","meaning":"worst","sentence":"今日は最悪な一日でした。","sentence_en":"Today was the worst day."},
         {"word":"悪化","reading":"あっか","meaning":"deterioration; worsening","sentence":"天気が悪化してきました。","sentence_en":"The weather has gotten worse."},
         {"word":"善悪","reading":"ぜんあく","meaning":"good and evil","sentence":"子供に善悪を教えることが大切です。","sentence_en":"It is important to teach children good and evil."}]},
    {"character":"安","onyomi":"アン","kunyomi":"やす・い","meaning":"cheap, peaceful, secure",
     "compounds":[
         {"word":"安全","reading":"あんぜん","meaning":"safety","sentence":"交通の安全を確保することが大切です。","sentence_en":"It is important to ensure traffic safety."},
         {"word":"安心","reading":"あんしん","meaning":"peace of mind; relief","sentence":"試験に合格して安心しました。","sentence_en":"I felt relieved after passing the exam."},
         {"word":"安い","reading":"やすい","meaning":"cheap; inexpensive","sentence":"このお店は安くて美味しいです。","sentence_en":"This shop is cheap and delicious."},
         {"word":"不安","reading":"ふあん","meaning":"anxiety","sentence":"新しい仕事を始める前は不安でした。","sentence_en":"I was anxious before starting a new job."}]},
    {"character":"暗","onyomi":"アン","kunyomi":"くら・い","meaning":"dark, gloomy, dim",
     "compounds":[
         {"word":"暗い","reading":"くらい","meaning":"dark","sentence":"夜の道は暗くて怖いです。","sentence_en":"The road at night is dark and scary."},
         {"word":"暗記","reading":"あんき","meaning":"memorization","sentence":"単語を暗記するのは大変です。","sentence_en":"Memorizing vocabulary is tough."},
         {"word":"暗号","reading":"あんごう","meaning":"code; cipher","sentence":"暗号を解読しました。","sentence_en":"I decoded the cipher."},
         {"word":"明暗","reading":"めいあん","meaning":"light and dark; fate","sentence":"人生には明暗があります。","sentence_en":"Life has its light and dark sides."}]},
    {"character":"医","onyomi":"イ","kunyomi":"","meaning":"doctor, medicine",
     "compounds":[
         {"word":"医者","reading":"いしゃ","meaning":"doctor","sentence":"熱が出たので医者に診てもらいました。","sentence_en":"I had a fever so I went to see a doctor."},
         {"word":"医院","reading":"いいん","meaning":"clinic; doctor's office","sentence":"近所の医院に行きました。","sentence_en":"I went to the clinic in the neighborhood."},
         {"word":"医療","reading":"いりょう","meaning":"medical care","sentence":"最新の医療技術が発展しています。","sentence_en":"The latest medical technology is advancing."},
         {"word":"医学","reading":"いがく","meaning":"medicine (the field)","sentence":"医学を勉強するのは難しいです。","sentence_en":"Studying medicine is difficult."}]},
    {"character":"意","onyomi":"イ","kunyomi":"","meaning":"mind, will, meaning, intention",
     "compounds":[
         {"word":"注意","reading":"ちゅうい","meaning":"caution; attention","sentence":"足元に注意してください。","sentence_en":"Please watch your step."},
         {"word":"意見","reading":"いけん","meaning":"opinion","sentence":"あなたの意見を聞かせてください。","sentence_en":"Please let me hear your opinion."},
         {"word":"意味","reading":"いみ","meaning":"meaning","sentence":"この言葉の意味を教えてください。","sentence_en":"Please tell me the meaning of this word."},
         {"word":"同意","reading":"どうい","meaning":"agreement; consent","sentence":"その提案に同意します。","sentence_en":"I agree to that proposal."}]},
    {"character":"院","onyomi":"イン","kunyomi":"","meaning":"institution, temple, palace",
     "compounds":[
         {"word":"病院","reading":"びょういん","meaning":"hospital","sentence":"体が痛くて病院に行きました。","sentence_en":"My body ached so I went to the hospital."},
         {"word":"大学院","reading":"だいがくいん","meaning":"graduate school","sentence":"大学院で研究を続けています。","sentence_en":"I continue my research at graduate school."},
         {"word":"美容院","reading":"びよういん","meaning":"beauty salon","sentence":"美容院で髪を切りました。","sentence_en":"I had my hair cut at the beauty salon."},
         {"word":"院長","reading":"いんちょう","meaning":"director; head physician","sentence":"院長先生に相談しました。","sentence_en":"I consulted the head physician."}]},
    {"character":"飲","onyomi":"イン","kunyomi":"の・む","meaning":"drink, swallow",
     "compounds":[
         {"word":"飲む","reading":"のむ","meaning":"to drink","sentence":"毎朝コーヒーを飲みます。","sentence_en":"I drink coffee every morning."},
         {"word":"飲み物","reading":"のみもの","meaning":"beverage; drink","sentence":"好きな飲み物はお茶です。","sentence_en":"My favorite drink is tea."},
         {"word":"飲料","reading":"いんりょう","meaning":"beverage","sentence":"スポーツ飲料を飲んで水分補給しました。","sentence_en":"I drank a sports beverage to hydrate."},
         {"word":"飲酒","reading":"いんしゅ","meaning":"drinking alcohol","sentence":"飲酒運転は絶対にしてはいけません。","sentence_en":"Drunk driving must never be done."}]},
    {"character":"歌","onyomi":"カ","kunyomi":"うた","meaning":"song, sing",
     "compounds":[
         {"word":"歌手","reading":"かしゅ","meaning":"singer","sentence":"人気の歌手のコンサートに行きました。","sentence_en":"I went to a popular singer's concert."},
         {"word":"歌う","reading":"うたう","meaning":"to sing","sentence":"みんなで校歌を歌いました。","sentence_en":"We sang the school song together."},
         {"word":"国歌","reading":"こっか","meaning":"national anthem","sentence":"国歌を歌うときは起立します。","sentence_en":"We stand when singing the national anthem."},
         {"word":"演歌","reading":"えんか","meaning":"enka (Japanese ballad)","sentence":"演歌が好きな祖父のために歌いました。","sentence_en":"I sang for my grandfather who likes enka."}]},
    {"character":"海","onyomi":"カイ","kunyomi":"うみ","meaning":"sea, ocean",
     "compounds":[
         {"word":"海","reading":"うみ","meaning":"sea; ocean","sentence":"夏に家族と海に行きました。","sentence_en":"I went to the sea with my family in summer."},
         {"word":"海外","reading":"かいがい","meaning":"overseas; abroad","sentence":"海外旅行が夢です。","sentence_en":"Traveling abroad is my dream."},
         {"word":"海水","reading":"かいすい","meaning":"seawater","sentence":"海水には塩が含まれています。","sentence_en":"Seawater contains salt."},
         {"word":"日本海","reading":"にほんかい","meaning":"Sea of Japan","sentence":"日本海側では冬に雪が多い。","sentence_en":"On the Sea of Japan side, there is a lot of snow in winter."}]},
    {"character":"絵","onyomi":"エ、カイ","kunyomi":"","meaning":"picture, drawing, painting",
     "compounds":[
         {"word":"絵","reading":"え","meaning":"picture; drawing","sentence":"子供が絵を描いて見せてくれました。","sentence_en":"The child drew a picture and showed me."},
         {"word":"絵本","reading":"えほん","meaning":"picture book","sentence":"子供に毎晩絵本を読んであげます。","sentence_en":"I read a picture book to the child every night."},
         {"word":"絵画","reading":"かいが","meaning":"painting","sentence":"美術館で素晴らしい絵画を見ました。","sentence_en":"I saw wonderful paintings at the art museum."},
         {"word":"似顔絵","reading":"にがおえ","meaning":"portrait; caricature","sentence":"道で似顔絵を描いてもらいました。","sentence_en":"I had my portrait drawn on the street."}]},
    {"character":"階","onyomi":"カイ","kunyomi":"","meaning":"floor, staircase, story",
     "compounds":[
         {"word":"階段","reading":"かいだん","meaning":"staircase","sentence":"エレベーターが故障したので階段を使いました。","sentence_en":"The elevator broke down so I used the stairs."},
         {"word":"一階","reading":"いっかい","meaning":"first floor","sentence":"受付は一階にあります。","sentence_en":"The reception desk is on the first floor."},
         {"word":"四階","reading":"よんかい","meaning":"fourth floor","sentence":"彼のオフィスは四階です。","sentence_en":"His office is on the fourth floor."},
         {"word":"地下一階","reading":"ちかいっかい","meaning":"basement first floor","sentence":"駐車場は地下一階にあります。","sentence_en":"The parking lot is on the first basement floor."}]},
    {"character":"帰","onyomi":"キ","kunyomi":"かえ・る","meaning":"return, go home",
     "compounds":[
         {"word":"帰る","reading":"かえる","meaning":"to return; to go home","sentence":"仕事が終わったらすぐ帰ります。","sentence_en":"I will go home as soon as work ends."},
         {"word":"帰国","reading":"きこく","meaning":"returning to one's country","sentence":"留学を終えて帰国しました。","sentence_en":"I returned to my country after finishing my studies abroad."},
         {"word":"帰宅","reading":"きたく","meaning":"returning home","sentence":"毎晩9時ごろ帰宅します。","sentence_en":"I return home around 9 every evening."},
         {"word":"日帰り","reading":"ひがえり","meaning":"day trip","sentence":"富士山に日帰り旅行をしました。","sentence_en":"I took a day trip to Mt. Fuji."}]},
    {"character":"急","onyomi":"キュウ","kunyomi":"いそ・ぐ","meaning":"hurry, emergency, sudden",
     "compounds":[
         {"word":"急ぐ","reading":"いそぐ","meaning":"to hurry","sentence":"遅刻しそうなので急いでいます。","sentence_en":"I am hurrying because I might be late."},
         {"word":"急に","reading":"きゅうに","meaning":"suddenly","sentence":"急に雨が降り出しました。","sentence_en":"It suddenly started to rain."},
         {"word":"救急車","reading":"きゅうきゅうしゃ","meaning":"ambulance","sentence":"事故があって救急車を呼びました。","sentence_en":"There was an accident so I called an ambulance."},
         {"word":"急行","reading":"きゅうこう","meaning":"express (train)","sentence":"急行電車に乗って早く着きました。","sentence_en":"I took the express train and arrived quickly."}]},
    {"character":"去","onyomi":"キョ、コ","kunyomi":"さ・る","meaning":"leave, past",
     "compounds":[
         {"word":"去年","reading":"きょねん","meaning":"last year","sentence":"去年の夏は暑かった。","sentence_en":"Last summer was hot."},
         {"word":"過去","reading":"かこ","meaning":"past","sentence":"過去を振り返ることも大切です。","sentence_en":"It is also important to look back on the past."},
         {"word":"消去","reading":"しょうきょ","meaning":"erasure; deletion","sentence":"不要なデータを消去しました。","sentence_en":"I deleted unnecessary data."},
         {"word":"去る","reading":"さる","meaning":"to leave; to pass","sentence":"夏が去って秋が来ました。","sentence_en":"Summer passed and autumn came."}]},
    {"character":"兄","onyomi":"ケイ、キョウ","kunyomi":"あに","meaning":"older brother",
     "compounds":[
         {"word":"兄","reading":"あに","meaning":"older brother (own)","sentence":"兄は医者として働いています。","sentence_en":"My older brother works as a doctor."},
         {"word":"お兄さん","reading":"おにいさん","meaning":"older brother (someone else's)","sentence":"彼女のお兄さんは背が高いです。","sentence_en":"Her older brother is tall."},
         {"word":"兄弟","reading":"きょうだい","meaning":"siblings; brothers","sentence":"私には兄弟が三人います。","sentence_en":"I have three siblings."},
         {"word":"義兄","reading":"ぎけい","meaning":"brother-in-law","sentence":"義兄と一緒にゴルフをしました。","sentence_en":"I played golf together with my brother-in-law."}]},
    {"character":"形","onyomi":"ケイ、ギョウ","kunyomi":"かたち、かた","meaning":"form, shape, appearance",
     "compounds":[
         {"word":"形","reading":"かたち","meaning":"shape; form","sentence":"この彫刻は美しい形をしています。","sentence_en":"This sculpture has a beautiful shape."},
         {"word":"人形","reading":"にんぎょう","meaning":"doll","sentence":"祖母が人形を作ってくれました。","sentence_en":"My grandmother made a doll for me."},
         {"word":"図形","reading":"ずけい","meaning":"geometric figure","sentence":"図形の面積を計算しました。","sentence_en":"I calculated the area of geometric figures."},
         {"word":"変形","reading":"へんけい","meaning":"transformation; deformation","sentence":"熱で形が変形してしまいました。","sentence_en":"The shape deformed from the heat."}]},
    {"character":"験","onyomi":"ケン、ゲン","kunyomi":"ためす","meaning":"examine, test, effect",
     "compounds":[
         {"word":"試験","reading":"しけん","meaning":"examination; test","sentence":"来週、大事な試験があります。","sentence_en":"There is an important exam next week."},
         {"word":"経験","reading":"けいけん","meaning":"experience","sentence":"多くの経験が人を成長させます。","sentence_en":"Many experiences help people grow."},
         {"word":"実験","reading":"じっけん","meaning":"experiment","sentence":"化学の授業で実験をしました。","sentence_en":"I did an experiment in chemistry class."},
         {"word":"受験","reading":"じゅけん","meaning":"taking an exam","sentence":"大学受験のために一生懸命勉強しています。","sentence_en":"I am studying hard for the university entrance exam."}]},
    {"character":"言","onyomi":"ゲン、ゴン","kunyomi":"い・う","meaning":"say, word, speak",
     "compounds":[
         {"word":"言葉","reading":"ことば","meaning":"word; language","sentence":"正確な言葉を使って話しましょう。","sentence_en":"Let's speak using accurate words."},
         {"word":"言う","reading":"いう","meaning":"to say","sentence":"先生は大事なことを言いました。","sentence_en":"The teacher said something important."},
         {"word":"方言","reading":"ほうげん","meaning":"dialect","sentence":"地方の方言を学ぶのは楽しい。","sentence_en":"Learning regional dialects is fun."},
         {"word":"伝言","reading":"でんごん","meaning":"message","sentence":"彼に伝言を残しました。","sentence_en":"I left a message for him."}]},
    {"character":"戸","onyomi":"コ","kunyomi":"と","meaning":"door, house",
     "compounds":[
         {"word":"戸","reading":"と","meaning":"door; door panel","sentence":"部屋の戸を静かに開けました。","sentence_en":"I quietly opened the room door."},
         {"word":"戸締り","reading":"とじまり","meaning":"locking up; securing doors","sentence":"外出前に戸締りを確認しました。","sentence_en":"I checked the door locks before going out."},
         {"word":"江戸","reading":"えど","meaning":"Edo (old name of Tokyo)","sentence":"江戸時代の文化を学んでいます。","sentence_en":"I am studying the culture of the Edo period."},
         {"word":"戸惑い","reading":"とまどい","meaning":"confusion; bewilderment","sentence":"突然の変更に戸惑いました。","sentence_en":"I was confused by the sudden change."}]},
    {"character":"工","onyomi":"コウ、ク","kunyomi":"","meaning":"construction, craft",
     "compounds":[
         {"word":"工場","reading":"こうじょう","meaning":"factory","sentence":"この工場では毎日車を作っています。","sentence_en":"Cars are made at this factory every day."},
         {"word":"工事","reading":"こうじ","meaning":"construction","sentence":"道路工事で通れませんでした。","sentence_en":"I could not pass due to road construction."},
         {"word":"人工","reading":"じんこう","meaning":"artificial","sentence":"人工知能が私たちの生活を変えています。","sentence_en":"Artificial intelligence is changing our lives."},
         {"word":"工夫","reading":"くふう","meaning":"idea; device","sentence":"料理に工夫を加えました。","sentence_en":"I added some ideas to the cooking."}]},
    {"character":"港","onyomi":"コウ","kunyomi":"みなと","meaning":"harbor, port",
     "compounds":[
         {"word":"港","reading":"みなと","meaning":"port; harbor","sentence":"港から大きな船が出発しました。","sentence_en":"A large ship departed from the port."},
         {"word":"空港","reading":"くうこう","meaning":"airport","sentence":"空港で旧友に会いました。","sentence_en":"I met an old friend at the airport."},
         {"word":"港町","reading":"みなとまち","meaning":"port town","sentence":"港町には新鮮な魚料理があります。","sentence_en":"Port towns have fresh fish dishes."},
         {"word":"入港","reading":"にゅうこう","meaning":"entering port","sentence":"船が入港しました。","sentence_en":"The ship entered port."}]},
    {"character":"号","onyomi":"ゴウ","kunyomi":"","meaning":"number, signal",
     "compounds":[
         {"word":"信号","reading":"しんごう","meaning":"traffic signal","sentence":"信号が赤の時は止まらなければなりません。","sentence_en":"You must stop when the signal is red."},
         {"word":"番号","reading":"ばんごう","meaning":"number","sentence":"部屋番号を教えてください。","sentence_en":"Please tell me your room number."},
         {"word":"号泣","reading":"ごうきゅう","meaning":"wailing; sobbing","sentence":"感動的な映画を見て号泣しました。","sentence_en":"I sobbed watching the moving film."},
         {"word":"台風号","reading":"たいふうごう","meaning":"typhoon number","sentence":"台風〇号が接近しています。","sentence_en":"Typhoon No. __ is approaching."}]},
    {"character":"室","onyomi":"シツ","kunyomi":"むろ","meaning":"room, chamber",
     "compounds":[
         {"word":"教室","reading":"きょうしつ","meaning":"classroom","sentence":"教室で友達と話しました。","sentence_en":"I talked with friends in the classroom."},
         {"word":"寝室","reading":"しんしつ","meaning":"bedroom","sentence":"寝室をきれいに整えました。","sentence_en":"I tidied up the bedroom."},
         {"word":"洗面室","reading":"せんめんしつ","meaning":"washroom","sentence":"洗面室で手を洗います。","sentence_en":"I wash my hands in the washroom."},
         {"word":"会議室","reading":"かいぎしつ","meaning":"conference room","sentence":"会議室で打ち合わせをしました。","sentence_en":"I had a meeting in the conference room."}]},
    {"character":"社","onyomi":"シャ","kunyomi":"やしろ","meaning":"company, society, Shinto shrine",
     "compounds":[
         {"word":"会社","reading":"かいしゃ","meaning":"company","sentence":"彼は有名な会社に就職しました。","sentence_en":"He got a job at a famous company."},
         {"word":"社会","reading":"しゃかい","meaning":"society","sentence":"社会に貢献できる仕事をしたいです。","sentence_en":"I want to do work that contributes to society."},
         {"word":"社員","reading":"しゃいん","meaning":"company employee","sentence":"新しい社員が入りました。","sentence_en":"A new employee has joined."},
         {"word":"神社","reading":"じんじゃ","meaning":"Shinto shrine","sentence":"初詣で近くの神社へ行きました。","sentence_en":"I went to the nearby shrine for the New Year's first visit."}]},
    {"character":"重","onyomi":"ジュウ、チョウ","kunyomi":"おも・い、かさ・ねる","meaning":"heavy, important, pile up",
     "compounds":[
         {"word":"重い","reading":"おもい","meaning":"heavy","sentence":"この荷物はとても重いです。","sentence_en":"This luggage is very heavy."},
         {"word":"大重","reading":"たいじゅう","meaning":"body weight","sentence":"最近、体重が増えました。","sentence_en":"I have gained weight recently."},
         {"word":"重要","reading":"じゅうよう","meaning":"important","sentence":"この会議は重要な決定をする場です。","sentence_en":"This meeting is a place for making important decisions."},
         {"word":"二重","reading":"にじゅう","meaning":"double; twofold","sentence":"この袋は二重になっています。","sentence_en":"This bag has a double layer."}]},
    {"character":"週","onyomi":"シュウ","kunyomi":"","meaning":"week",
     "compounds":[
         {"word":"来週","reading":"らいしゅう","meaning":"next week","sentence":"来週から新しい授業が始まります。","sentence_en":"New classes begin next week."},
         {"word":"先週","reading":"せんしゅう","meaning":"last week","sentence":"先週の試験は難しかったです。","sentence_en":"Last week's exam was difficult."},
         {"word":"今週","reading":"こんしゅう","meaning":"this week","sentence":"今週は予定が多いです。","sentence_en":"I have many plans this week."},
         {"word":"隔週","reading":"かくしゅう","meaning":"every other week","sentence":"隔週でボランティア活動に参加しています。","sentence_en":"I participate in volunteer activities every other week."}]},
    {"character":"春","onyomi":"シュン","kunyomi":"はる","meaning":"spring",
     "compounds":[
         {"word":"春","reading":"はる","meaning":"spring","sentence":"春になると花がたくさん咲きます。","sentence_en":"Many flowers bloom when spring comes."},
         {"word":"春分","reading":"しゅんぶん","meaning":"spring equinox","sentence":"春分の日は国民の祝日です。","sentence_en":"The spring equinox is a national holiday."},
         {"word":"早春","reading":"そうしゅん","meaning":"early spring","sentence":"早春の風は冷たくて爽やかです。","sentence_en":"The early spring breeze is cold and refreshing."},
         {"word":"青春","reading":"せいしゅん","meaning":"youth","sentence":"青春の思い出は一生忘れません。","sentence_en":"I will never forget the memories of my youth."}]},
    {"character":"少","onyomi":"ショウ","kunyomi":"すく・ない、すこ・し","meaning":"few, little",
     "compounds":[
         {"word":"少し","reading":"すこし","meaning":"a little","sentence":"もう少し右に動いてください。","sentence_en":"Please move a little to the right."},
         {"word":"少年","reading":"しょうねん","meaning":"boy","sentence":"その少年は活発で元気です。","sentence_en":"That boy is lively and energetic."},
         {"word":"少女","reading":"しょうじょ","meaning":"girl","sentence":"少女が公園で遊んでいます。","sentence_en":"A girl is playing in the park."},
         {"word":"減少","reading":"げんしょう","meaning":"decrease; reduction","sentence":"人口の減少が問題になっています。","sentence_en":"Population decrease is becoming a problem."}]},
    {"character":"場","onyomi":"ジョウ","kunyomi":"ば","meaning":"place, spot, occasion",
     "compounds":[
         {"word":"場所","reading":"ばしょ","meaning":"place; location","sentence":"待ち合わせの場所はどこですか。","sentence_en":"Where is the meeting place?"},
         {"word":"駐車場","reading":"ちゅうしゃじょう","meaning":"parking lot","sentence":"駐車場に車を停めました。","sentence_en":"I parked the car in the parking lot."},
         {"word":"遊び場","reading":"あそびば","meaning":"playground","sentence":"子供たちが遊び場で楽しんでいます。","sentence_en":"Children are having fun at the playground."},
         {"word":"売り場","reading":"うりば","meaning":"sales floor; sales counter","sentence":"食品売り場で野菜を買いました。","sentence_en":"I bought vegetables at the food sales counter."}]},
    {"character":"色","onyomi":"ショク、シキ","kunyomi":"いろ","meaning":"color, appearance",
     "compounds":[
         {"word":"色","reading":"いろ","meaning":"color","sentence":"この花はきれいな色をしています。","sentence_en":"This flower has a beautiful color."},
         {"word":"顔色","reading":"かおいろ","meaning":"complexion","sentence":"顔色が青いですね、大丈夫ですか。","sentence_en":"You look pale. Are you okay?"},
         {"word":"景色","reading":"けしき","meaning":"scenery","sentence":"山の景色がとても美しかった。","sentence_en":"The mountain scenery was very beautiful."},
         {"word":"原色","reading":"げんしょく","meaning":"primary color","sentence":"原色を混ぜると新しい色ができます。","sentence_en":"Mixing primary colors creates new colors."}]},
    {"character":"心","onyomi":"シン","kunyomi":"こころ","meaning":"heart, mind",
     "compounds":[
         {"word":"心配","reading":"しんぱい","meaning":"worry","sentence":"彼の健康がとても心配です。","sentence_en":"I am very worried about his health."},
         {"word":"中心","reading":"ちゅうしん","meaning":"center","sentence":"東京は日本の政治の中心です。","sentence_en":"Tokyo is the political center of Japan."},
         {"word":"関心","reading":"かんしん","meaning":"interest","sentence":"政治に強い関心を持っています。","sentence_en":"I have strong interest in politics."},
         {"word":"核心","reading":"かくしん","meaning":"core; heart of the matter","sentence":"問題の核心に触れた発言でした。","sentence_en":"It was a remark that touched the heart of the matter."}]},
    {"character":"図","onyomi":"ズ、ト","kunyomi":"はかる","meaning":"diagram, map",
     "compounds":[
         {"word":"地図","reading":"ちず","meaning":"map","sentence":"スマホで地図を確認しました。","sentence_en":"I checked the map on my smartphone."},
         {"word":"図書館","reading":"としょかん","meaning":"library","sentence":"図書館で参考書を借りました。","sentence_en":"I borrowed a reference book from the library."},
         {"word":"図形","reading":"ずけい","meaning":"geometric shape","sentence":"算数の授業で図形を学びました。","sentence_en":"I studied geometric shapes in math class."},
         {"word":"図表","reading":"ずひょう","meaning":"graph; chart","sentence":"データを図表で示しました。","sentence_en":"I showed the data using a chart."}]},
    {"character":"台","onyomi":"ダイ、タイ","kunyomi":"","meaning":"platform, stand, counter for machines",
     "compounds":[
         {"word":"台所","reading":"だいどころ","meaning":"kitchen","sentence":"台所でスープを作っています。","sentence_en":"I am making soup in the kitchen."},
         {"word":"台風","reading":"たいふう","meaning":"typhoon","sentence":"台風が近づいているので気をつけてください。","sentence_en":"Please be careful as a typhoon is approaching."},
         {"word":"舞台","reading":"ぶたい","meaning":"stage; platform","sentence":"舞台に立つことが夢でした。","sentence_en":"Standing on stage was my dream."},
         {"word":"台数","reading":"だいすう","meaning":"number of machines/vehicles","sentence":"工場の機械の台数を数えました。","sentence_en":"I counted the number of machines in the factory."}]},
    {"character":"地","onyomi":"チ、ジ","kunyomi":"","meaning":"ground, earth, land, place",
     "compounds":[
         {"word":"地図","reading":"ちず","meaning":"map","sentence":"地図を見て目的地に向かいました。","sentence_en":"I looked at the map and headed to my destination."},
         {"word":"土地","reading":"とち","meaning":"land; plot","sentence":"農業用の土地を借りました。","sentence_en":"I rented land for farming."},
         {"word":"地球","reading":"ちきゅう","meaning":"the Earth","sentence":"地球を守るための努力が必要です。","sentence_en":"Efforts to protect the Earth are necessary."},
         {"word":"地下鉄","reading":"ちかてつ","meaning":"subway; underground railway","sentence":"地下鉄を使って移動しました。","sentence_en":"I traveled using the subway."}]},
    {"character":"池","onyomi":"チ","kunyomi":"いけ","meaning":"pond, pool",
     "compounds":[
         {"word":"池","reading":"いけ","meaning":"pond","sentence":"公園の池にきれいな金魚がいます。","sentence_en":"There are beautiful goldfish in the park pond."},
         {"word":"電池","reading":"でんち","meaning":"battery","sentence":"懐中電灯の電池を交換しました。","sentence_en":"I replaced the battery in the flashlight."},
         {"word":"貯水池","reading":"ちょすいち","meaning":"reservoir","sentence":"貯水池の水量が減っています。","sentence_en":"The water level in the reservoir is decreasing."},
         {"word":"池田","reading":"いけだ","meaning":"Ikeda (surname)","sentence":"池田さんは私のクラスメートです。","sentence_en":"Mr. Ikeda is my classmate."}]},
    {"character":"茶","onyomi":"チャ、サ","kunyomi":"","meaning":"tea, brown",
     "compounds":[
         {"word":"お茶","reading":"おちゃ","meaning":"tea","sentence":"お茶を飲みながら話しましょう。","sentence_en":"Let's talk while drinking tea."},
         {"word":"紅茶","reading":"こうちゃ","meaning":"black tea","sentence":"ケーキと一緒に紅茶を飲みました。","sentence_en":"I had black tea with cake."},
         {"word":"緑茶","reading":"りょくちゃ","meaning":"green tea","sentence":"食後に緑茶を飲む習慣があります。","sentence_en":"I have a habit of drinking green tea after meals."},
         {"word":"茶道","reading":"さどう、ちゃどう","meaning":"tea ceremony","sentence":"日本の茶道を体験しました。","sentence_en":"I experienced the Japanese tea ceremony."}]},
    {"character":"着","onyomi":"チャク","kunyomi":"き・る、つ・く","meaning":"wear, arrive",
     "compounds":[
         {"word":"着る","reading":"きる","meaning":"to wear","sentence":"寒いのでセーターを着ました。","sentence_en":"It is cold so I put on a sweater."},
         {"word":"着く","reading":"つく","meaning":"to arrive","sentence":"目的地に予定通り着きました。","sentence_en":"I arrived at the destination as planned."},
         {"word":"到着","reading":"とうちゃく","meaning":"arrival","sentence":"飛行機の到着時間を確認しました。","sentence_en":"I confirmed the arrival time of the airplane."},
         {"word":"着物","reading":"きもの","meaning":"kimono","sentence":"成人式に着物を着ました。","sentence_en":"I wore a kimono at the coming-of-age ceremony."}]},
    {"character":"注","onyomi":"チュウ","kunyomi":"そそぐ","meaning":"pour, focus, note",
     "compounds":[
         {"word":"注意","reading":"ちゅうい","meaning":"attention; warning","sentence":"工事中なので注意してください。","sentence_en":"Please be careful as construction is underway."},
         {"word":"注文","reading":"ちゅうもん","meaning":"order","sentence":"ピザを注文しました。","sentence_en":"I ordered a pizza."},
         {"word":"注目","reading":"ちゅうもく","meaning":"focus; notice","sentence":"彼女の発言が注目を集めました。","sentence_en":"Her remark attracted attention."},
         {"word":"注射","reading":"ちゅうしゃ","meaning":"injection","sentence":"病院で注射を打ちました。","sentence_en":"I received an injection at the hospital."}]},
    {"character":"転","onyomi":"テン","kunyomi":"ころぶ、ころがる","meaning":"roll, turn, change",
     "compounds":[
         {"word":"運転","reading":"うんてん","meaning":"driving","sentence":"安全運転を心がけましょう。","sentence_en":"Let's drive safely."},
         {"word":"転職","reading":"てんしょく","meaning":"job change","sentence":"来年転職する予定です。","sentence_en":"I plan to change jobs next year."},
         {"word":"転校","reading":"てんこう","meaning":"school transfer","sentence":"引越しで転校することになりました。","sentence_en":"Due to moving, I had to transfer schools."},
         {"word":"回転","reading":"かいてん","meaning":"rotation; revolution","sentence":"地球は24時間で一回転します。","sentence_en":"The Earth makes one rotation in 24 hours."}]},
    {"character":"島","onyomi":"トウ","kunyomi":"しま","meaning":"island",
     "compounds":[
         {"word":"島","reading":"しま","meaning":"island","sentence":"その島には珍しい動物が住んでいます。","sentence_en":"Rare animals live on that island."},
         {"word":"半島","reading":"はんとう","meaning":"peninsula","sentence":"伊豆半島は観光地として有名です。","sentence_en":"The Izu Peninsula is famous as a tourist destination."},
         {"word":"孤島","reading":"ことう","meaning":"isolated island","sentence":"嵐で孤島に取り残されました。","sentence_en":"I was stranded on an isolated island by the storm."},
         {"word":"島国","reading":"しまぐに","meaning":"island nation","sentence":"日本は島国です。","sentence_en":"Japan is an island nation."}]},
    {"character":"投","onyomi":"トウ","kunyomi":"な・げる","meaning":"throw, invest, vote",
     "compounds":[
         {"word":"投げる","reading":"なげる","meaning":"to throw","sentence":"ボールを遠くへ投げました。","sentence_en":"I threw the ball far."},
         {"word":"投票","reading":"とうひょう","meaning":"voting","sentence":"選挙で投票に行きました。","sentence_en":"I went to vote in the election."},
         {"word":"投資","reading":"とうし","meaning":"investment","sentence":"株に投資することにしました。","sentence_en":"I decided to invest in stocks."},
         {"word":"投稿","reading":"とうこう","meaning":"post; submission","sentence":"ブログに記事を投稿しました。","sentence_en":"I posted an article on my blog."}]},
    {"character":"当","onyomi":"トウ","kunyomi":"あ・たる、あ・てる","meaning":"hit, appropriate, that",
     "compounds":[
         {"word":"当たる","reading":"あたる","meaning":"to hit; to be correct","sentence":"くじが当たりました。","sentence_en":"I won the lottery."},
         {"word":"担当","reading":"たんとう","meaning":"person in charge","sentence":"担当の方に連絡してください。","sentence_en":"Please contact the person in charge."},
         {"word":"適当","reading":"てきとう","meaning":"suitable; appropriate","sentence":"適当な返事をしてしまいました。","sentence_en":"I gave an inappropriate reply."},
         {"word":"当然","reading":"とうぜん","meaning":"natural; of course","sentence":"彼が合格したのは当然です。","sentence_en":"It is natural that he passed."}]},
    {"character":"動","onyomi":"ドウ","kunyomi":"うご・く","meaning":"move, motion, change",
     "compounds":[
         {"word":"運動","reading":"うんどう","meaning":"exercise","sentence":"毎日運動して健康を保っています。","sentence_en":"I maintain my health by exercising every day."},
         {"word":"動く","reading":"うごく","meaning":"to move","sentence":"地震で家が動きました。","sentence_en":"The house moved during the earthquake."},
         {"word":"感動","reading":"かんどう","meaning":"deep emotion","sentence":"その映画には感動しました。","sentence_en":"I was deeply moved by that movie."},
         {"word":"自動車","reading":"じどうしゃ","meaning":"automobile; car","sentence":"新しい自動車を購入しました。","sentence_en":"I purchased a new automobile."}]},
    {"character":"道","onyomi":"ドウ","kunyomi":"みち","meaning":"road, way, path, doctrine",
     "compounds":[
         {"word":"道","reading":"みち","meaning":"road; way","sentence":"この道はとても込んでいます。","sentence_en":"This road is very crowded."},
         {"word":"道具","reading":"どうぐ","meaning":"tool","sentence":"料理に必要な道具をそろえました。","sentence_en":"I gathered the necessary tools for cooking."},
         {"word":"道路","reading":"どうろ","meaning":"road; street","sentence":"工事で道路が通れません。","sentence_en":"The road cannot be used due to construction."},
         {"word":"柔道","reading":"じゅうどう","meaning":"judo","sentence":"柔道は日本発祥の武道です。","sentence_en":"Judo is a martial art that originated in Japan."}]},
    {"character":"特","onyomi":"トク","kunyomi":"","meaning":"special, unique",
     "compounds":[
         {"word":"特別","reading":"とくべつ","meaning":"special","sentence":"今日は特別な日です。","sentence_en":"Today is a special day."},
         {"word":"特に","reading":"とくに","meaning":"especially","sentence":"この授業は特に面白いです。","sentence_en":"This class is especially interesting."},
         {"word":"特産品","reading":"とくさんひん","meaning":"local specialty","sentence":"その地方の特産品を買いました。","sentence_en":"I bought local specialties of the region."},
         {"word":"独特","reading":"どくとく","meaning":"unique; peculiar","sentence":"彼女は独特のファッションセンスがあります。","sentence_en":"She has a unique sense of fashion."}]},
    {"character":"肉","onyomi":"ニク","kunyomi":"","meaning":"meat, flesh",
     "compounds":[
         {"word":"牛肉","reading":"ぎゅうにく","meaning":"beef","sentence":"牛肉を使ったシチューを作りました。","sentence_en":"I made a stew using beef."},
         {"word":"豚肉","reading":"ぶたにく","meaning":"pork","sentence":"豚肉は炒め料理によく使います。","sentence_en":"Pork is often used in stir-fry dishes."},
         {"word":"筋肉","reading":"きんにく","meaning":"muscle","sentence":"筋肉トレーニングを始めました。","sentence_en":"I started muscle training."},
         {"word":"果肉","reading":"かにく","meaning":"flesh of a fruit","sentence":"マンゴーの果肉はとても甘いです。","sentence_en":"The flesh of a mango is very sweet."}]},
    {"character":"荷","onyomi":"カ","kunyomi":"に","meaning":"luggage, load",
     "compounds":[
         {"word":"手荷物","reading":"てにもつ","meaning":"hand luggage","sentence":"手荷物は機内に持ち込めます。","sentence_en":"You can bring hand luggage into the cabin."},
         {"word":"荷物","reading":"にもつ","meaning":"luggage","sentence":"旅行の荷物を整理しました。","sentence_en":"I organized the luggage for the trip."},
         {"word":"重荷","reading":"おもに","meaning":"heavy burden","sentence":"責任が重荷に感じることがあります。","sentence_en":"Responsibility can sometimes feel like a heavy burden."},
         {"word":"荷台","reading":"にだい","meaning":"truck bed","sentence":"荷台に材料を積みました。","sentence_en":"I loaded materials onto the truck bed."}]},
    {"character":"発","onyomi":"ハツ、ホツ","kunyomi":"","meaning":"depart, emit, start",
     "compounds":[
         {"word":"発見","reading":"はっけん","meaning":"discovery","sentence":"新しい星を発見しました。","sentence_en":"A new star was discovered."},
         {"word":"出発","reading":"しゅっぱつ","meaning":"departure","sentence":"8時に出発します。","sentence_en":"We depart at 8 o'clock."},
         {"word":"開発","reading":"かいはつ","meaning":"development","sentence":"新しいシステムを開発しています。","sentence_en":"We are developing a new system."},
         {"word":"爆発","reading":"ばくはつ","meaning":"explosion","sentence":"花火が爆発するように打ち上がりました。","sentence_en":"The fireworks burst like explosions."}]},
    {"character":"晩","onyomi":"バン","kunyomi":"","meaning":"evening, night, late",
     "compounds":[
         {"word":"今晩","reading":"こんばん","meaning":"this evening; tonight","sentence":"今晩は一人で夕食を食べます。","sentence_en":"I will eat dinner alone this evening."},
         {"word":"晩ご飯","reading":"ばんごはん","meaning":"dinner","sentence":"晩ご飯に寿司を食べました。","sentence_en":"I had sushi for dinner."},
         {"word":"毎晩","reading":"まいばん","meaning":"every evening","sentence":"毎晩読書をして寝ます。","sentence_en":"I read every evening before sleeping."},
         {"word":"晩年","reading":"ばんねん","meaning":"one's later years","sentence":"彼は晩年に自伝を書きました。","sentence_en":"He wrote his autobiography in his later years."}]},
    {"character":"美","onyomi":"ビ","kunyomi":"うつく・しい","meaning":"beautiful, fine",
     "compounds":[
         {"word":"美しい","reading":"うつくしい","meaning":"beautiful","sentence":"夕日がとても美しかったです。","sentence_en":"The sunset was very beautiful."},
         {"word":"美術","reading":"びじゅつ","meaning":"art; fine arts","sentence":"美術の授業で絵を描きました。","sentence_en":"I drew pictures in art class."},
         {"word":"美容","reading":"びよう","meaning":"beauty care; cosmetics","sentence":"美容に気を使っています。","sentence_en":"I take care of my beauty."},
         {"word":"審美","reading":"しんび","meaning":"aesthetics; beauty appreciation","sentence":"彼女は審美眼があります。","sentence_en":"She has an eye for beauty."}]},
    {"character":"秒","onyomi":"ビョウ","kunyomi":"","meaning":"second (time)",
     "compounds":[
         {"word":"秒","reading":"びょう","meaning":"second","sentence":"100メートル走を10秒で走りました。","sentence_en":"I ran 100 meters in 10 seconds."},
         {"word":"一秒","reading":"いちびょう","meaning":"one second","sentence":"一秒も無駄にしたくない。","sentence_en":"I do not want to waste even one second."},
         {"word":"秒速","reading":"びょうそく","meaning":"speed per second","sentence":"新幹線の秒速は大変速いです。","sentence_en":"The speed per second of the bullet train is very fast."},
         {"word":"寸秒","reading":"すんびょう","meaning":"a split second","sentence":"寸秒の差で負けてしまいました。","sentence_en":"I lost by a split second."}]},
    {"character":"不","onyomi":"フ、ブ","kunyomi":"","meaning":"not, negative",
     "compounds":[
         {"word":"不思議","reading":"ふしぎ","meaning":"mysterious","sentence":"不思議な体験をしました。","sentence_en":"I had a mysterious experience."},
         {"word":"不便","reading":"ふべん","meaning":"inconvenient","sentence":"電車がない地域は不便です。","sentence_en":"Areas without trains are inconvenient."},
         {"word":"不安","reading":"ふあん","meaning":"anxiety","sentence":"新しい場所への引越しは不安でした。","sentence_en":"I was anxious about moving to a new place."},
         {"word":"不満","reading":"ふまん","meaning":"dissatisfaction","sentence":"現状に不満を感じています。","sentence_en":"I feel dissatisfied with the current situation."}]},
    {"character":"部","onyomi":"ブ","kunyomi":"","meaning":"section, part, department, club",
     "compounds":[
         {"word":"部屋","reading":"へや","meaning":"room","sentence":"自分の部屋を片付けました。","sentence_en":"I tidied up my room."},
         {"word":"全部","reading":"ぜんぶ","meaning":"all; everything","sentence":"全部食べてしまいました。","sentence_en":"I ate everything."},
         {"word":"部活","reading":"ぶかつ","meaning":"club activity","sentence":"学校で部活に参加しています。","sentence_en":"I participate in club activities at school."},
         {"word":"一部","reading":"いちぶ","meaning":"part; a portion","sentence":"一部の人たちが反対しています。","sentence_en":"Some people are opposing it."}]},
    {"character":"服","onyomi":"フク","kunyomi":"","meaning":"clothing, dose, obey",
     "compounds":[
         {"word":"洋服","reading":"ようふく","meaning":"Western clothing","sentence":"デパートで洋服を買いました。","sentence_en":"I bought Western clothing at the department store."},
         {"word":"制服","reading":"せいふく","meaning":"uniform","sentence":"学校の制服を着ています。","sentence_en":"I am wearing the school uniform."},
         {"word":"服薬","reading":"ふくやく","meaning":"taking medicine","sentence":"定期的な服薬が必要です。","sentence_en":"Regular medication is necessary."},
         {"word":"礼服","reading":"れいふく","meaning":"formal clothing","sentence":"結婚式では礼服を着ました。","sentence_en":"I wore formal clothing to the wedding."}]},
    {"character":"文","onyomi":"ブン、モン","kunyomi":"ふみ","meaning":"sentence, writing, literature",
     "compounds":[
         {"word":"文章","reading":"ぶんしょう","meaning":"writing; text","sentence":"短くて分かりやすい文章を書きます。","sentence_en":"I write short and easy-to-understand sentences."},
         {"word":"文化","reading":"ぶんか","meaning":"culture","sentence":"世界各国の文化を学びたいです。","sentence_en":"I want to learn about cultures of countries around the world."},
         {"word":"作文","reading":"さくぶん","meaning":"composition","sentence":"夏休みの作文を書きました。","sentence_en":"I wrote a composition for summer vacation."},
         {"word":"文法","reading":"ぶんぽう","meaning":"grammar","sentence":"日本語の文法はとても興味深い。","sentence_en":"Japanese grammar is very interesting."}]},
    {"character":"別","onyomi":"ベツ","kunyomi":"わか・れる","meaning":"separate, another, different",
     "compounds":[
         {"word":"特別","reading":"とくべつ","meaning":"special","sentence":"特別な料理を作りました。","sentence_en":"I made a special dish."},
         {"word":"別れる","reading":"わかれる","meaning":"to part; to separate","sentence":"友達と駅で別れました。","sentence_en":"I parted with my friend at the station."},
         {"word":"区別","reading":"くべつ","meaning":"distinction; differentiation","sentence":"良いものと悪いものを区別することが大切です。","sentence_en":"It is important to distinguish between good and bad things."},
         {"word":"別々","reading":"べつべつ","meaning":"separately; apart","sentence":"代金は別々に払いましょう。","sentence_en":"Let's pay the bill separately."}]},
    {"character":"勉","onyomi":"ベン","kunyomi":"","meaning":"diligence, study hard",
     "compounds":[
         {"word":"勉強","reading":"べんきょう","meaning":"study","sentence":"毎日日本語を勉強しています。","sentence_en":"I study Japanese every day."},
         {"word":"勤勉","reading":"きんべん","meaning":"diligence; hardworking","sentence":"彼女は勤勉な学生として知られています。","sentence_en":"She is known as a diligent student."},
         {"word":"勉学","reading":"べんがく","meaning":"studies; learning","sentence":"将来のために勉学に励みましょう。","sentence_en":"Let's study hard for the future."},
         {"word":"不勉強","reading":"ふべんきょう","meaning":"lack of studying","sentence":"不勉強だったので試験に落ちました。","sentence_en":"I failed the exam due to lack of studying."}]},
    {"character":"方","onyomi":"ホウ","kunyomi":"かた","meaning":"direction, way, person",
     "compounds":[
         {"word":"方法","reading":"ほうほう","meaning":"method","sentence":"より良い方法を考えましょう。","sentence_en":"Let's think of a better method."},
         {"word":"方向","reading":"ほうこう","meaning":"direction","sentence":"目的地はどの方向ですか。","sentence_en":"In what direction is the destination?"},
         {"word":"両方","reading":"りょうほう","meaning":"both","sentence":"両方の案を検討しました。","sentence_en":"I examined both proposals."},
         {"word":"遠方","reading":"えんぽう","meaning":"distant place","sentence":"遠方から来てくれてありがとう。","sentence_en":"Thank you for coming from far away."}]},
    {"character":"末","onyomi":"マツ、バツ","kunyomi":"すえ","meaning":"end, tip",
     "compounds":[
         {"word":"週末","reading":"しゅうまつ","meaning":"weekend","sentence":"週末に家族でドライブします。","sentence_en":"I go for a drive with my family on the weekend."},
         {"word":"年末","reading":"ねんまつ","meaning":"year-end","sentence":"年末には大掃除をします。","sentence_en":"I do a big cleaning at year-end."},
         {"word":"月末","reading":"げつまつ","meaning":"end of the month","sentence":"月末にレポートを提出します。","sentence_en":"I submit the report at the end of the month."},
         {"word":"末っ子","reading":"すえっこ","meaning":"youngest child","sentence":"私は三人兄弟の末っ子です。","sentence_en":"I am the youngest of three siblings."}]},
    {"character":"明","onyomi":"メイ、ミョウ","kunyomi":"あかるい、あける","meaning":"bright, clear, next",
     "compounds":[
         {"word":"明日","reading":"あした","meaning":"tomorrow","sentence":"明日の天気はどうですか。","sentence_en":"What is the weather like tomorrow?"},
         {"word":"明るい","reading":"あかるい","meaning":"bright; cheerful","sentence":"笑顔が明るい人と話すのは楽しいです。","sentence_en":"It is enjoyable to talk with someone who has a bright smile."},
         {"word":"文明","reading":"ぶんめい","meaning":"civilization","sentence":"人類の文明は長い歴史があります。","sentence_en":"Human civilization has a long history."},
         {"word":"説明","reading":"せつめい","meaning":"explanation","sentence":"詳しく説明してもらいました。","sentence_en":"I had it explained in detail."}]},
    {"character":"毛","onyomi":"モウ","kunyomi":"け","meaning":"hair, fur, feather",
     "compounds":[
         {"word":"毛","reading":"け","meaning":"hair; fur","sentence":"犬の毛がソファーに付いています。","sentence_en":"Dog hair is on the sofa."},
         {"word":"毛布","reading":"もうふ","meaning":"blanket","sentence":"寒い夜に毛布をかけて寝ます。","sentence_en":"I sleep with a blanket on cold nights."},
         {"word":"羊毛","reading":"ようもう","meaning":"wool","sentence":"羊毛から作ったセーターは温かい。","sentence_en":"A sweater made from wool is warm."},
         {"word":"毛糸","reading":"けいと","meaning":"knitting yarn","sentence":"毛糸でマフラーを編みました。","sentence_en":"I knitted a scarf from yarn."}]},
    {"character":"門","onyomi":"モン","kunyomi":"かど","meaning":"gate, door",
     "compounds":[
         {"word":"門","reading":"もん","meaning":"gate","sentence":"学校の門の前で待っています。","sentence_en":"I am waiting in front of the school gate."},
         {"word":"専門","reading":"せんもん","meaning":"specialty","sentence":"彼の専門は物理学です。","sentence_en":"His specialty is physics."},
         {"word":"正門","reading":"せいもん","meaning":"main gate","sentence":"正門から入ってください。","sentence_en":"Please enter through the main gate."},
         {"word":"門限","reading":"もんげん","meaning":"curfew; gate closing time","sentence":"親から門限は10時と言われています。","sentence_en":"My parents told me my curfew is 10 o'clock."}]},
    {"character":"夜","onyomi":"ヤ","kunyomi":"よる","meaning":"night",
     "compounds":[
         {"word":"夜","reading":"よる","meaning":"night","sentence":"夜に読書をするのが好きです。","sentence_en":"I like reading at night."},
         {"word":"夜中","reading":"よなか","meaning":"midnight","sentence":"夜中に物音がしました。","sentence_en":"There was a sound in the middle of the night."},
         {"word":"今夜","reading":"こんや","meaning":"tonight","sentence":"今夜は早く寝ます。","sentence_en":"I will go to bed early tonight."},
         {"word":"夜空","reading":"よぞら","meaning":"night sky","sentence":"夜空の星がとてもきれいでした。","sentence_en":"The stars in the night sky were very beautiful."}]},
    {"character":"有","onyomi":"ユウ","kunyomi":"ある","meaning":"have, exist",
     "compounds":[
         {"word":"有名","reading":"ゆうめい","meaning":"famous","sentence":"世界的に有名な芸術家に会いました。","sentence_en":"I met a world-famous artist."},
         {"word":"有利","reading":"ゆうり","meaning":"advantageous","sentence":"交渉で有利な立場に立てました。","sentence_en":"I was able to take an advantageous position in the negotiation."},
         {"word":"有効","reading":"ゆうこう","meaning":"valid; effective","sentence":"このパスポートは5年間有効です。","sentence_en":"This passport is valid for 5 years."},
         {"word":"固有","reading":"こゆう","meaning":"unique; inherent","sentence":"日本固有の文化を大切にしたい。","sentence_en":"I want to cherish the culture unique to Japan."}]},
    {"character":"用","onyomi":"ヨウ","kunyomi":"もちいる","meaning":"use, purpose, business",
     "compounds":[
         {"word":"使用","reading":"しよう","meaning":"use; utilization","sentence":"この施設は無料で使用できます。","sentence_en":"This facility can be used for free."},
         {"word":"用意","reading":"ようい","meaning":"preparation","sentence":"パーティーの準備が用意できました。","sentence_en":"The preparations for the party are ready."},
         {"word":"費用","reading":"ひよう","meaning":"cost; expense","sentence":"リフォームの費用を見積もりました。","sentence_en":"I estimated the cost of the renovation."},
         {"word":"専用","reading":"せんよう","meaning":"exclusive use","sentence":"このエレベーターは荷物専用です。","sentence_en":"This elevator is exclusively for luggage."}]},
    {"character":"来","onyomi":"ライ","kunyomi":"くる","meaning":"come, next",
     "compounds":[
         {"word":"将来","reading":"しょうらい","meaning":"future","sentence":"将来は世界で活躍したいです。","sentence_en":"I want to be active on the world stage in the future."},
         {"word":"来月","reading":"らいげつ","meaning":"next month","sentence":"来月から新しい授業が始まります。","sentence_en":"New classes begin next month."},
         {"word":"外来語","reading":"がいらいご","meaning":"loanword","sentence":"日本語には多くの外来語があります。","sentence_en":"There are many loanwords in Japanese."},
         {"word":"来場","reading":"らいじょう","meaning":"visit; attendance","sentence":"多くの方にご来場いただきました。","sentence_en":"Many people attended."}]},
    {"character":"両","onyomi":"リョウ","kunyomi":"","meaning":"both, two",
     "compounds":[
         {"word":"両親","reading":"りょうしん","meaning":"parents","sentence":"両親はいつも私を支えてくれます。","sentence_en":"My parents always support me."},
         {"word":"両方","reading":"りょうほう","meaning":"both sides","sentence":"両方の意見を尊重します。","sentence_en":"I respect both sides' opinions."},
         {"word":"両手","reading":"りょうて","meaning":"both hands","sentence":"両手で大事に持ちました。","sentence_en":"I held it carefully with both hands."},
         {"word":"両替","reading":"りょうがえ","meaning":"currency exchange","sentence":"円をユーロに両替しました。","sentence_en":"I exchanged yen for euros."}]},
    {"character":"料","onyomi":"リョウ","kunyomi":"","meaning":"fee, materials, food",
     "compounds":[
         {"word":"料理","reading":"りょうり","meaning":"cooking","sentence":"日本料理が大好きです。","sentence_en":"I love Japanese cooking."},
         {"word":"材料","reading":"ざいりょう","meaning":"ingredients","sentence":"スープの材料を買いました。","sentence_en":"I bought ingredients for the soup."},
         {"word":"料金","reading":"りょうきん","meaning":"fee; charge","sentence":"サービス料金を確認しました。","sentence_en":"I confirmed the service fee."},
         {"word":"送料","reading":"そうりょう","meaning":"postage; shipping fee","sentence":"送料込みで注文しました。","sentence_en":"I ordered including shipping fees."}]},
    {"character":"旅","onyomi":"リョ","kunyomi":"たび","meaning":"travel, journey",
     "compounds":[
         {"word":"旅行","reading":"りょこう","meaning":"travel","sentence":"来月、海外旅行をします。","sentence_en":"I will travel abroad next month."},
         {"word":"旅館","reading":"りょかん","meaning":"Japanese inn","sentence":"伝統的な旅館に泊まりました。","sentence_en":"I stayed at a traditional Japanese inn."},
         {"word":"一人旅","reading":"ひとりたび","meaning":"solo travel","sentence":"初めて一人旅をして自信がつきました。","sentence_en":"I gained confidence from my first solo trip."},
         {"word":"旅費","reading":"りょひ","meaning":"travel expenses","sentence":"旅費を節約するために安い交通手段を使いました。","sentence_en":"I used cheap transportation to save on travel expenses."}]},
    {"character":"練","onyomi":"レン","kunyomi":"ねる","meaning":"practice, train",
     "compounds":[
         {"word":"練習","reading":"れんしゅう","meaning":"practice","sentence":"毎日練習することが大切です。","sentence_en":"It is important to practice every day."},
         {"word":"訓練","reading":"くんれん","meaning":"training","sentence":"定期的な訓練が必要です。","sentence_en":"Regular training is necessary."},
         {"word":"練る","reading":"ねる","meaning":"to knead; to refine","sentence":"アイデアを練りました。","sentence_en":"I refined my ideas."},
         {"word":"洗練","reading":"せんれん","meaning":"sophistication","sentence":"洗練された文体で書きました。","sentence_en":"I wrote in a sophisticated style."}]},
    {"character":"路","onyomi":"ロ","kunyomi":"みち","meaning":"road, path",
     "compounds":[
         {"word":"道路","reading":"どうろ","meaning":"road","sentence":"新しい道路が完成しました。","sentence_en":"A new road was completed."},
         {"word":"線路","reading":"せんろ","meaning":"railroad track","sentence":"線路工事で電車が止まっています。","sentence_en":"Trains are stopped due to railroad track construction."},
         {"word":"通路","reading":"つうろ","meaning":"passage; corridor","sentence":"通路の真ん中は歩かないでください。","sentence_en":"Please do not walk in the middle of the corridor."},
         {"word":"迷路","reading":"めいろ","meaning":"maze","sentence":"迷路のように複雑な道を通りました。","sentence_en":"I passed through a maze-like complex road."}]},
    {"character":"和","onyomi":"ワ","kunyomi":"やわらぐ","meaning":"peace, harmony, Japan",
     "compounds":[
         {"word":"和食","reading":"わしょく","meaning":"Japanese food","sentence":"和食は世界中で人気があります。","sentence_en":"Japanese food is popular throughout the world."},
         {"word":"平和","reading":"へいわ","meaning":"peace","sentence":"平和な世界を築くために努力します。","sentence_en":"I work to build a peaceful world."},
         {"word":"調和","reading":"ちょうわ","meaning":"harmony","sentence":"音の調和が美しい曲です。","sentence_en":"It is a song with beautiful harmonic sounds."},
         {"word":"和解","reading":"わかい","meaning":"reconciliation","sentence":"話し合いの末に和解できました。","sentence_en":"We were able to reconcile after discussion."}]},
    {"character":"工","onyomi":"コウ","kunyomi":"","meaning":"craft, work",
     "compounds":[
         {"word":"工業","reading":"こうぎょう","meaning":"industry","sentence":"この国の工業は発展しています。","sentence_en":"Industry in this country is developing."},
         {"word":"木工","reading":"もっこう","meaning":"woodworking","sentence":"木工で椅子を作りました。","sentence_en":"I made a chair by woodworking."},
         {"word":"工芸","reading":"こうげい","meaning":"crafts; handicrafts","sentence":"伝統的な工芸品を作っています。","sentence_en":"I make traditional handicrafts."},
         {"word":"細工","reading":"さいく","meaning":"craftsmanship; handiwork","sentence":"精巧な細工が施された宝石箱です。","sentence_en":"It is a jewelry box with elaborate craftsmanship."}]},
    {"character":"秋","onyomi":"シュウ","kunyomi":"あき","meaning":"autumn, fall",
     "compounds":[
         {"word":"秋","reading":"あき","meaning":"autumn","sentence":"秋になると葉が赤く色づきます。","sentence_en":"In autumn, the leaves turn red."},
         {"word":"秋分","reading":"しゅうぶん","meaning":"autumn equinox","sentence":"秋分の日は昼と夜の長さが同じです。","sentence_en":"On the autumn equinox, the day and night are equal in length."},
         {"word":"晩秋","reading":"ばんしゅう","meaning":"late autumn","sentence":"晩秋になると気温が急に下がります。","sentence_en":"When late autumn comes, the temperature drops sharply."},
         {"word":"秋風","reading":"あきかぜ","meaning":"autumn breeze","sentence":"秋風が吹いてとても涼しいです。","sentence_en":"An autumn breeze is blowing and it is very cool."}]},
    {"character":"音","onyomi":"オン、イン","kunyomi":"おと、ね","meaning":"sound, noise",
     "compounds":[
         {"word":"音楽","reading":"おんがく","meaning":"music","sentence":"音楽を聴くと心が落ち着きます。","sentence_en":"Listening to music calms my mind."},
         {"word":"雑音","reading":"ざつおん","meaning":"noise; static","sentence":"電話に雑音が入っていました。","sentence_en":"There was noise on the phone."},
         {"word":"発音","reading":"はつおん","meaning":"pronunciation","sentence":"正しい発音を練習しています。","sentence_en":"I am practicing correct pronunciation."},
         {"word":"音読","reading":"おんどく","meaning":"reading aloud","sentence":"教科書を音読して覚えます。","sentence_en":"I read the textbook aloud to memorize it."}]},
    {"character":"荷","onyomi":"カ","kunyomi":"に","meaning":"load, cargo",
     "compounds":[
         {"word":"荷役","reading":"にやく","meaning":"cargo handling","sentence":"港で荷役の仕事をしています。","sentence_en":"I work in cargo handling at the port."},
         {"word":"集荷","reading":"しゅうか","meaning":"collection of goods","sentence":"明日集荷に来てもらいます。","sentence_en":"I will have them come to collect the goods tomorrow."},
         {"word":"到着荷物","reading":"とうちゃくにもつ","meaning":"arriving luggage","sentence":"空港で到着荷物を受け取りました。","sentence_en":"I picked up the arriving luggage at the airport."},
         {"word":"危険物","reading":"きけんぶつ","meaning":"hazardous material","sentence":"危険物は適切に処理してください。","sentence_en":"Please handle hazardous materials properly."}]},
]

def patch():
    import re
    
    with open('seed_data.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Build the new N4 kanji block as Python string
    import json
    
    # Find the N4 kanji section and replace it
    # We'll locate "    \"N4\": [" that is inside SEED_KANJI (after line 172)
    # and replace up to the closing "]," before "    \"N3\":"
    
    # Serialize kanji list to Python-compatible string
    lines = []
    lines.append('    "N4": [')
    for i, k in enumerate(N4_KANJI):
        lines.append('        {')
        lines.append(f'            "character": {json.dumps(k["character"], ensure_ascii=False)},')
        lines.append(f'            "onyomi": {json.dumps(k["onyomi"], ensure_ascii=False)},')
        lines.append(f'            "kunyomi": {json.dumps(k["kunyomi"], ensure_ascii=False)},')
        lines.append(f'            "meaning": {json.dumps(k["meaning"], ensure_ascii=False)},')
        lines.append('            "compounds": [')
        for j, c in enumerate(k['compounds']):
            lines.append('                {')
            lines.append(f'                    "word": {json.dumps(c["word"], ensure_ascii=False)},')
            lines.append(f'                    "reading": {json.dumps(c["reading"], ensure_ascii=False)},')
            lines.append(f'                    "meaning": {json.dumps(c["meaning"], ensure_ascii=False)},')
            lines.append(f'                    "sentence": {json.dumps(c["sentence"], ensure_ascii=False)},')
            lines.append(f'                    "sentence_en": {json.dumps(c["sentence_en"], ensure_ascii=False)}')
            if j < len(k['compounds']) - 1:
                lines.append('                },')
            else:
                lines.append('                }')
        lines.append('            ]')
        if i < len(N4_KANJI) - 1:
            lines.append('        },')
        else:
            lines.append('        }')
    lines.append('    ],')
    
    new_block = '\n'.join(lines)
    
    # Find start and end markers in content
    # Start: first occurrence of '    "N4": [' after SEED_KANJI
    kanji_pos = content.index('SEED_KANJI')
    n4_start = content.index('    "N4": [', kanji_pos)
    # End: find '    "N3": [' after n4_start
    n3_start = content.index('    "N3": [', n4_start)
    # The block to replace: from n4_start to n3_start (exclusive, i.e. keep "    \"N3\": [")
    old_block = content[n4_start:n3_start]
    
    new_content = content[:n4_start] + new_block + '\n    ' + content[n3_start:]
    
    with open('seed_data.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"Replaced N4 kanji block. Old length: {len(old_block)}, New length: {len(new_block)}")
    print(f"Number of kanji written: {len(N4_KANJI)}")

if __name__ == '__main__':
    patch()
