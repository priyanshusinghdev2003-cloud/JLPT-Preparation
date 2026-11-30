"""
Patches seed_data.py with all 252 unique kanji from:
JLPT N4 + Basic Kanji Book (101-250) - Combined Kanji List.
"""
import json

# Format: (character, onyomi, kunyomi, meaning, [(word, reading, meaning, sentence, sentence_en), ...])
KANJI_252 = [
    # Part 1: JLPT N4 Kanji (1-167)
    ("会", "カイ", "あ(う)", "meeting; meet", [
        ("会社", "かいしゃ", "company", "父は東京の会社で働いています。", "My father works at a company in Tokyo."),
        ("会う", "あう", "to meet", "明日、駅で友達に会います。", "I will meet my friend at the station tomorrow."),
        ("会議", "かいぎ", "meeting; conference", "午後から大切な会議があります。", "There is an important meeting in the afternoon.")
    ]),
    ("同", "ドウ", "おな(じ)", "same, agree, equal", [
        ("同じ", "おなじ", "same", "私たちは同じ大学に通っています。", "We attend the same university."),
        ("同時", "どうじ", "same time", "二人は同時に部屋を出ました。", "The two left the room at the same time."),
        ("同僚", "どうりょう", "colleague", "同僚と昼ご飯を食べました。", "I ate lunch with my colleague.")
    ]),
    ("事", "ジ", "こと", "matter, thing, fact, business, reason", [
        ("仕事", "しごと", "work, job", "毎日楽しく仕事をしています。", "I enjoy doing my job every day."),
        ("大事", "だいじ", "important", "健康が一番大事です。", "Health is the most important thing."),
        ("食事", "しょくじ", "meal", "家族と一緒に食事をしました。", "I had a meal with my family.")
    ]),
    ("自", "ジ、シ", "みずか(ら)", "oneself", [
        ("自分", "じぶん", "oneself", "自分のことは自分でします。", "I do my own things by myself."),
        ("自転車", "じてんしゃ", "bicycle", "自転車で学校へ行きます。", "I go to school by bicycle."),
        ("自然", "しぜん", "nature", "山には美しい自然が残っています。", "Beautiful nature remains in the mountains.")
    ]),
    ("社", "シャ", "やしろ", "company, firm, office, association, shrine", [
        ("社会", "しゃかい", "society", "社会のルールを守ることが大切です。", "It is important to follow society's rules."),
        ("会社", "かいしゃ", "company", "兄は大きな会社に勤めています。", "My older brother works at a big company."),
        ("神社", "じんじゃ", "Shinto shrine", "お正月に神社へ行きました。", "I went to a shrine for New Year's.")
    ]),
    ("発", "ハツ、ホツ", "", "departure, discharge, emit, start from", [
        ("出発", "しゅっぱつ", "departure", "電車は9時に出発します。", "The train departs at 9 o'clock."),
        ("発音", "はつおん", "pronunciation", "日本語の発音を毎日練習しています。", "I practice Japanese pronunciation every day."),
        ("発表", "はっぴょう", "presentation; announcement", "クラスの前で意見を発表しました。", "I presented my opinion in front of the class.")
    ]),
    ("者", "シャ", "もの", "someone, person", [
        ("学者", "がくしゃ", "scholar", "彼は有名な歴史の学者です。", "He is a famous history scholar."),
        ("医者", "いしゃ", "doctor", "熱が出たので医者に診てもらいました。", "I had a fever, so I saw a doctor."),
        ("若者", "わかもの", "young person", "この音楽は若者に人気があります。", "This music is popular among young people.")
    ]),
    ("地", "チ、ジ", "", "ground, earth", [
        ("地図", "ちず", "map", "地図を見ながら駅を探しました。", "I looked for the station while looking at a map."),
        ("地下鉄", "ちかてつ", "subway", "地下鉄で会社まで行きます。", "I go to the company by subway."),
        ("地球", "ちきゅう", "the Earth", "地球の環境を守りましょう。", "Let's protect the Earth's environment.")
    ]),
    ("業", "ギョウ", "わざ", "business, vocation, arts, performance", [
        ("授業", "じゅぎょう", "class, lesson", "今日の日本語の授業は面白かったです。", "Today's Japanese class was interesting."),
        ("卒業", "そつぎょう", "graduation", "来年の春に大学を卒業します。", "I will graduate from university next spring."),
        ("産業", "さんぎょう", "industry", "この町は農業が主な産業です。", "Agriculture is the main industry of this town.")
    ]),
    ("方", "ホウ", "かた", "direction, person, alternative", [
        ("方法", "ほうほう", "method", "良い勉強の方法を教えてください。", "Please tell me a good study method."),
        ("夕方", "ゆうがた", "evening", "夕方になると少し涼しくなります。", "It gets a little cooler in the evening."),
        ("読み方", "よみかた", "way of reading", "この漢字の読み方が分かりません。", "I don't know how to read this kanji.")
    ]),
    ("新", "シン", "あたら(しい)、あら(た)", "new", [
        ("新聞", "しんぶん", "newspaper", "父は毎朝新聞を読みます。", "My father reads the newspaper every morning."),
        ("新しい", "あたらしい", "new", "新しい靴を買いました。", "I bought new shoes."),
        ("新幹線", "しんかんせん", "bullet train", "新幹線で大阪へ行きました。", "I went to Osaka by bullet train.")
    ]),
    ("場", "ジョウ", "ば", "location, place", [
        ("場所", "ばしょ", "place", "待ち合わせの場所は駅の前です。", "The meeting place is in front of the station."),
        ("工場", "こうじょう", "factory", "この工場で車を作っています。", "They make cars at this factory."),
        ("駐車場", "ちゅうしゃじょう", "parking lot", "スーパーの駐車場は広いです。", "The supermarket parking lot is spacious.")
    ]),
    ("員", "イン", "", "employee, member, number, the one in charge", [
        ("店員", "てんいん", "store clerk", "店員さんにサイズを聞きました。", "I asked the store clerk for the size."),
        ("会社員", "かいしゃいん", "office worker", "姉は東京で会社員をしています。", "My older sister is an office worker in Tokyo."),
        ("全員", "ぜんいん", "everyone; all members", "全員で写真を撮りました。", "Everyone took a photo together.")
    ]),
    ("立", "リツ", "た(つ)", "stand up, rise", [
        ("国立", "こくりつ", "national", "ここは有名な国立大学です。", "This is a famous national university."),
        ("立つ", "たつ", "to stand", "電車の中でずっと立っていました。", "I was standing the whole time on the train."),
        ("役立つ", "やくだつ", "to be useful", "この辞書はとても役に立ちます。", "This dictionary is very useful.")
    ]),
    ("開", "カイ", "ひら(く)、あ(ける)", "open, unfold, unseal", [
        ("開ける", "あける", "to open", "暑いので窓を開けましょう。", "It's hot, so let's open the window."),
        ("開く", "ひらく", "to open; to hold (an event)", "来週パーティーを開きます。", "We will hold a party next week."),
        ("開始", "かいし", "start", "試験の開始時間は9時です。", "The exam start time is 9 o'clock.")
    ]),
    ("手", "シュ", "て", "hand", [
        ("上手", "じょうず", "skillful", "彼女は日本語がとても上手です。", "She is very good at Japanese."),
        ("手紙", "てがみ", "letter", "母に手紙を書きました。", "I wrote a letter to my mother."),
        ("選手", "せんしゅ", "athlete; player", "彼は有名なサッカー選手です。", "He is a famous soccer player.")
    ]),
    ("力", "リョク、リキ", "ちから", "power, strength, strong, strain, exert", [
        ("努力", "どりょく", "effort", "毎日努力すれば上手になります。", "If you make an effort every day, you will improve."),
        ("力", "ちから", "strength; power", "力を合わせて荷物を運びました。", "We combined our strength to carry the luggage."),
        ("体力", "たいりょく", "physical strength", "運動をして体力をつけたいです。", "I want to exercise and build stamina.")
    ]),
    ("問", "モン", "と(う)", "question, ask, problem", [
        ("問題", "もんだい", "problem", "この問題はとても難しいです。", "This problem is very difficult."),
        ("質問", "しつもん", "question", "先生に質問をしました。", "I asked the teacher a question."),
        ("問う", "とう", "to ask; to question", "意味を問う問題が出ました。", "A question asking the meaning appeared.")
    ]),
    ("代", "ダイ", "か(わり)", "substitute, change, convert, replace, period", [
        ("時代", "じだい", "era", "江戸時代の文化に興味があります。", "I am interested in Edo period culture."),
        ("代わり", "かわり", "substitute; instead", "兄の代わりに私が会議に出ました。", "I attended the meeting instead of my brother."),
        ("電気代", "でんきだい", "electricity bill", "今月は電気代が高かったです。", "The electricity bill was high this month.")
    ]),
    ("明", "メイ、ミョウ", "あか(るい)", "bright, light", [
        ("説明", "せつめい", "explanation", "先生が分かりやすく説明してくれました。", "The teacher explained it clearly."),
        ("明るい", "あかるい", "bright", "この部屋はとても明るいです。", "This room is very bright."),
        ("明日", "あした", "tomorrow", "明日は晴れるでしょう。", "It will probably be sunny tomorrow.")
    ]),
    ("動", "ドウ", "うご(く)", "move, motion, change", [
        ("動物", "どうぶつ", "animal", "動物園でいろいろな動物を見ました。", "I saw various animals at the zoo."),
        ("動く", "うごく", "to move", "この時計はもう動きません。", "This clock doesn't work anymore."),
        ("運動", "うんどう", "exercise", "健康のために毎日運動します。", "I exercise every day for my health.")
    ]),
    ("京", "キョウ、ケイ、キン", "みやこ", "capital", [
        ("東京", "とうきょう", "Tokyo", "東京は日本の首都です。", "Tokyo is the capital of Japan."),
        ("京都", "きょうと", "Kyoto", "秋に京都へ紅葉を見に行きます。", "I will go to Kyoto to see autumn leaves in fall."),
        ("上京", "じょうきょう", "going to the capital", "大学入学のために上京しました。", "I moved to Tokyo to enter university.")
    ]),
    ("目", "モク、ボク", "め", "eye, class, look, insight, experience", [
        ("目", "め", "eye", "パソコンを使いすぎて目が疲れました。", "My eyes got tired from using the PC too much."),
        ("目的", "もくてき", "purpose", "日本へ来た目的は日本語の勉強です。", "My purpose for coming to Japan is to study Japanese."),
        ("一番目", "いちばんめ", "first", "一番目の角を右に曲がってください。", "Please turn right at the first corner.")
    ]),
    ("通", "ツウ", "とお(る)、かよ(う)", "traffic, pass through, avenue, commute", [
        ("交通", "こうつう", "traffic", "ここは交通がとても便利です。", "The traffic/transportation here is very convenient."),
        ("通う", "かよう", "to commute", "電車で大学に通っています。", "I commute to university by train."),
        ("通る", "とおる", "to pass through", "毎朝この道を通ります。", "I pass through this road every morning.")
    ]),
    ("言", "ゲン、ゴン", "い(う)、こと", "say, word", [
        ("言葉", "ことば", "word, language", "丁寧な言葉を使うようにしています。", "I try to use polite words."),
        ("言う", "いう", "to say", "もう一度ゆっくり言ってください。", "Please say it slowly one more time."),
        ("方言", "ほうげん", "dialect", "地方によって方言が違います。", "Dialects differ depending on the region.")
    ]),
    ("理", "リ", "", "logic, arrangement, reason, justice, truth", [
        ("理由", "りゆう", "reason", "遅刻した理由を教えてください。", "Please tell me the reason you were late."),
        ("料理", "りょうり", "cooking", "母は料理がとても上手です。", "My mother is very good at cooking."),
        ("無理", "むり", "impossible; unreasonable", "体を壊すので無理をしないでください。", "Please don't overdo it, as you'll hurt your health.")
    ]),
    ("体", "タイ", "からだ", "body, substance, object, reality", [
        ("体", "からだ", "body", "体に気をつけてお過ごしください。", "Please take care of your body."),
        ("体育", "たいいく", "physical education", "体育の時間にバスケットボールをしました。", "We played basketball during PE class."),
        ("体験", "たいけん", "experience", "日本で茶道を体験しました。", "I experienced tea ceremony in Japan.")
    ]),
    ("田", "デン", "た", "rice field, rice paddy", [
        ("山田", "やまだ", "Yamada (surname)", "山田さんは私の日本語の先生です。", "Mr. Yamada is my Japanese teacher."),
        ("田舎", "いなか", "countryside", "夏休みに田舎の祖父母の家へ行きます。", "I go to my grandparents' house in the countryside during summer break."),
        ("水田", "すいでん", "paddy field", "春になると水田に水が張られます。", "In spring, the paddy fields are filled with water.")
    ]),
    ("主", "シュ", "ぬし、おも", "lord, chief, master, main thing, principal", [
        ("主人", "しゅじん", "husband, master", "主人は今出張で大阪にいます。", "My husband is currently in Osaka on a business trip."),
        ("主に", "おもに", "mainly", "この店では主に野菜を売っています。", "This shop mainly sells vegetables."),
        ("持ち主", "もちぬし", "owner", "財布の持ち主が見つかりました。", "The owner of the wallet was found.")
    ]),
    ("題", "ダイ", "", "topic, subject", [
        ("宿題", "しゅくだい", "homework", "家に帰ってからすぐ宿題をしました。", "I did my homework right after getting home."),
        ("問題", "もんだい", "problem", "テストの問題を全部解きました。", "I solved all the test problems."),
        ("話題", "わだい", "topic of conversation", "その映画が今クラスで話題です。", "That movie is a hot topic in class right now.")
    ]),
    ("意", "イ", "", "idea, mind, heart, taste, thought", [
        ("意見", "いけん", "opinion", "会議で自分の意見を言いました。", "I stated my opinion at the meeting."),
        ("意味", "いみ", "meaning", "この漢字の意味を調べてください。", "Please look up the meaning of this kanji."),
        ("注意", "ちゅうい", "caution; attention", "車に注意して道を渡ってください。", "Please cross the road carefully watching for cars.")
    ]),
    ("不", "フ、ブ", "", "negative, non-, bad", [
        ("不便", "ふべん", "inconvenient", "駅が遠いので少し不便です。", "It is a bit inconvenient because the station is far."),
        ("不安", "ふあん", "anxiety; uneasy", "試験の前はいつも不安になります。", "I always feel anxious before an exam."),
        ("不親切", "ふしんせつ", "unkind", "あの店員は少し不親切でした。", "That clerk was a bit unkind.")
    ]),
    ("作", "サク、サ", "つく(る)", "make, production, prepare, build", [
        ("作文", "さくぶん", "composition", "日本語で短い作文を書きました。", "I wrote a short composition in Japanese."),
        ("作る", "つくる", "to make", "夕飯にカレーを作りました。", "I made curry for dinner."),
        ("作品", "さくひん", "work of art", "美術館で有名な作品を見ました。", "I saw famous works at the art museum.")
    ]),
    ("用", "ヨウ", "もち(いる)", "utilize, business, service, use, employ", [
        ("利用", "りよう", "use", "図書館のパソコンを利用しました。", "I used the library computer."),
        ("用意", "ようい", "preparation", "旅行の用意はもうできましたか。", "Have you finished preparing for the trip?"),
        ("用事", "ようじ", "errand; business", "午後は銀行に行く用事があります。", "I have an errand to go to the bank in the afternoon.")
    ]),
    ("度", "ド、タク", "たび、た(い)", "degrees, occurrence, time, counter for occurrences", [
        ("温度", "おんど", "temperature", "部屋の温度を少し上げましょう。", "Let's raise the room temperature a little."),
        ("今度", "こんど", "next time; this time", "今度一緒に映画を見に行きませんか。", "Won't you go see a movie together next time?"),
        ("一度", "いちど", "once", "一度日本へ行ってみたいです。", "I want to go to Japan once.")
    ]),
    ("強", "キョウ、ゴウ", "つよ(い)", "strong", [
        ("強い", "つよい", "strong", "今日は風がとても強いですね。", "The wind is very strong today."),
        ("勉強", "べんきょう", "study", "毎日図書館で勉強しています。", "I study at the library every day."),
        ("強力", "きょうりょく", "powerful", "強力な接着剤を買いました。", "I bought a powerful glue.")
    ]),
    ("公", "コウ", "", "public, prince, official, governmental", [
        ("公園", "こうえん", "park", "週末は公園を散歩します。", "I take a walk in the park on weekends."),
        ("公衆電話", "こうしゅうでんわ", "public phone", "駅の近くに公衆電話があります。", "There is a public phone near the station."),
        ("公式", "こうしき", "official", "公式ホームページを確認してください。", "Please check the official homepage.")
    ]),
    ("持", "ジ", "も(つ)", "hold, have", [
        ("気持ち", "きもち", "feeling", "今の気持ちを言葉で表すのは難しいです。", "It is hard to express my current feelings in words."),
        ("持つ", "もつ", "to hold; to have", "傘を持って出かけました。", "I went out carrying an umbrella."),
        ("持ち物", "もちもの", "belongings", "試験の持ち物を確認しました。", "I checked the belongings needed for the exam.")
    ]),
    ("野", "ヤ", "の", "plains, field, rustic, civilian life", [
        ("野菜", "やさい", "vegetables", "毎日新鮮な野菜を食べています。", "I eat fresh vegetables every day."),
        ("野球", "やきゅう", "baseball", "弟は学校の野球部に入っています。", "My younger brother is in the school baseball club."),
        ("分野", "ぶんや", "field; area", "いろいろな分野の本を読みます。", "I read books from various fields.")
    ]),
    ("以", "イ", "もっ(て)", "by means of, because, in view of, compared with", [
        ("以上", "いじょう", "more than", "10人以上の学生が参加しました。", "More than 10 students participated."),
        ("以下", "いか", "less than; below", "18歳以下は無料です。", "Under 18 is free."),
        ("以前", "いぜん", "before; previously", "以前ここに来たことがあります。", "I have been here before.")
    ]),
    ("思", "シ", "おも(う)", "think", [
        ("思う", "おもう", "to think", "明日は雨が降ると思います。", "I think it will rain tomorrow."),
        ("思い出す", "おもいだす", "to recall; to remember", "その歌を聴くと高校時代を思い出します。", "Listening to that song reminds me of high school."),
        ("意思", "いし", "intention; will", "自分の意思をはっきり伝えました。", "I clearly conveyed my intention.")
    ]),
    ("家", "カ", "いえ、や、うち", "house, home, family, professional, expert", [
        ("家族", "かぞく", "family", "家族みんなで旅行に行きました。", "The whole family went on a trip."),
        ("家", "いえ", "house", "駅から家まで歩いて10分です。", "It is a 10-minute walk from the station to my house."),
        ("作家", "さっか", "author; writer", "彼女は有名な小説家です。", "She is a famous novelist.")
    ]),
    ("世", "セイ、セ", "よ", "generation, world, society, public", [
        ("世話", "せわ", "care, help", "先生にはいつもお世話になっています。", "I am always grateful for my teacher's help."),
        ("世界", "せかい", "world", "世界中を旅してみたいです。", "I want to travel around the world."),
        ("世紀", "せいき", "century", "21世紀は情報の時代です。", "The 21st century is the age of information.")
    ]),
    ("多", "タ", "おお(い)", "many, frequent, much", [
        ("多い", "おおい", "many", "東京は人がとても多いです。", "There are very many people in Tokyo."),
        ("多分", "たぶん", "probably", "彼は多分もう帰ったと思います。", "I think he has probably already gone home."),
        ("多少", "たしょう", "more or less; a little", "日本語が少しなら分かります。", "I understand a little Japanese.")
    ]),
    ("正", "セイ、ショウ", "ただ(しい)、まさ(に)", "correct, justice, righteous", [
        ("正しい", "ただしい", "correct", "正しい答えに丸をつけてください。", "Please circle the correct answer."),
        ("お正月", "おしょうがつ", "New Year", "お正月は実家に帰ります。", "I go back to my parents' home for New Year's."),
        ("正直", "しょうじき", "honest", "正直に話してくれてありがとう。", "Thank you for speaking honestly.")
    ]),
    ("安", "アン", "やす(い)", "safe, peaceful, cheap", [
        ("安い", "やすい", "cheap", "このスーパーは野菜が安いです。", "Vegetables are cheap at this supermarket."),
        ("安心", "あんしん", "relief", "連絡をもらって安心しました。", "I felt relieved after hearing from you."),
        ("安全", "あんぜん", "safety", "安全な場所へ移動してください。", "Please move to a safe place.")
    ]),
    ("院", "イン", "", "institution, temple, mansion, school", [
        ("病院", "びょういん", "hospital", "風邪をひいたので病院へ行きました。", "I caught a cold so I went to the hospital."),
        ("大学院", "だいがくいん", "graduate school", "卒業後は大学院に進みます。", "After graduation I will advance to graduate school."),
        ("入院", "にゅういん", "hospitalization", "祖父が先週入院しました。", "My grandfather was hospitalized last week.")
    ]),
    ("心", "シン", "こころ", "heart, mind, spirit", [
        ("心配", "しんぱい", "worry", "試験の結果が心配です。", "I am worried about the exam results."),
        ("心", "こころ", "heart; mind", "優しい心を持つことが大切です。", "It is important to have a kind heart."),
        ("中心", "ちゅうしん", "center", "町の中心に大きな駅があります。", "There is a big station in the center of town.")
    ]),
    ("界", "カイ", "", "world, boundary", [
        ("世界", "せかい", "world", "世界にはいろいろな言葉があります。", "There are various languages in the world."),
        ("自然界", "しぜんかい", "natural world", "自然界の動物を観察しました。", "I observed animals in the natural world."),
        ("業界", "ぎょうかい", "industry", "アニメ業界で働きたいです。", "I want to work in the anime industry.")
    ]),
    ("教", "キョウ", "おし(える)、おそ(わる)", "teach, faith, doctrine", [
        ("教室", "きょうしつ", "classroom", "教室で友達と話しました。", "I talked with my friend in the classroom."),
        ("教える", "おしえる", "to teach", "先生は漢字を優しく教えてくれます。", "The teacher kindly teaches us kanji."),
        ("教会", "きょうかい", "church", "日曜日に教会へ行きます。", "I go to church on Sunday.")
    ]),
    ("文", "ブン、モン", "ふみ", "sentence, literature, style, art", [
        ("文化", "ぶんか", "culture", "日本の伝統文化が好きです。", "I like traditional Japanese culture."),
        ("文", "ぶん", "sentence", "この文の意味が分かりません。", "I don't understand the meaning of this sentence."),
        ("文学", "ぶんがく", "literature", "大学で日本文学を学んでいます。", "I study Japanese literature at university.")
    ]),
    ("元", "ゲン、ガン", "もと", "beginning, former time, origin", [
        ("元気", "げんき", "healthy", "お元気ですか。はい、元気です。", "How are you? Yes, I am well."),
        ("元日", "がんじつ", "New Year's Day", "元日に初詣に行きました。", "I went to a shrine on New Year's Day."),
        ("地元", "じもと", "hometown; local area", "地元の祭りに参加しました。", "I participated in a local festival.")
    ]),
    ("重", "ジュウ、チョウ", "おも(い)、かさ(ねる)", "heavy, important, esteem, respect", [
        ("重い", "おもい", "heavy", "この荷物はとても重いです。", "This luggage is very heavy."),
        ("重要", "じゅうよう", "important", "これはとても重要な書類です。", "This is a very important document."),
        ("体重", "たいじゅう", "body weight", "最近少し体重が増えました。", "My weight has increased a little recently.")
    ]),
    ("近", "キン", "ちか(い)", "near, early, akin, tantamount", [
        ("近く", "ちかく", "nearby", "駅の近くに美味しいラーメン屋があります。", "There is a delicious ramen shop near the station."),
        ("最近", "さいきん", "recently", "最近、忙しくて寝る時間がありません。", "Recently I am busy and don't have time to sleep."),
        ("近所", "きんじょ", "neighborhood", "近所の人と挨拶をしました。", "I greeted my neighbors.")
    ]),
    ("考", "コウ", "かんが(える)", "consider, think over", [
        ("考える", "かんがえる", "to think", "将来のことについてよく考えます。", "I think carefully about the future."),
        ("考え方", "かんがえかた", "way of thinking", "人によって考え方が違います。", "Ways of thinking differ depending on the person."),
        ("参考", "さんこう", "reference", "この本を参考にしてレポートを書きました。", "I wrote the report referring to this book.")
    ]),
    ("画", "ガ、カク", "かく(する)", "brush-stroke, picture", [
        ("映画", "えいが", "movie", "週末に友達と映画を見ました。", "I watched a movie with a friend on the weekend."),
        ("計画", "けいかく", "plan", "夏休みの旅行の計画を立てています。", "I am making plans for summer vacation travel."),
        ("画家", "がか", "painter", "有名な画家の展覧会に行きました。", "I went to a famous painter's exhibition.")
    ]),
    ("海", "カイ", "うみ", "sea, ocean", [
        ("海", "うみ", "sea", "夏は海で泳ぐのが楽しいです。", "Swimming in the sea in summer is fun."),
        ("海外", "かいがい", "overseas", "来年海外へ留学したいです。", "I want to study abroad next year."),
        ("海岸", "かいがん", "coast; beach", "海岸を散歩しながら夕日を見ました。", "I watched the sunset while walking along the coast.")
    ]),
    ("売", "バイ", "う(る)", "sell", [
        ("売る", "うる", "to sell", "この店では安い服を売っています。", "This shop sells cheap clothes."),
        ("売り場", "うりば", "sales counter", "靴売り場は3階にあります。", "The shoe department is on the 3rd floor."),
        ("発売", "はつばい", "release for sale", "新しいゲームが来月発売されます。", "The new game will be released next month.")
    ]),
    ("知", "チ", "し(る)", "know, wisdom", [
        ("知る", "しる", "to know", "彼の電話番号を知っていますか。", "Do you know his phone number?"),
        ("お知らせ", "おしらせ", "notice; announcement", "学校から大切なお知らせがあります。", "There is an important notice from the school."),
        ("知識", "ちしき", "knowledge", "本を読んで知識を増やしたいです。", "I want to read books and increase my knowledge.")
    ]),
    ("道", "ドウ", "みち", "road-way, street, district, journey, course", [
        ("道", "みち", "road", "この道をまっすぐ行ってください。", "Please go straight down this road."),
        ("道具", "どうぐ", "tool", "料理の道具を買い揃えました。", "I bought a set of cooking tools."),
        ("水道", "すいどう", "water supply", "日本の水道水はそのまま飲めます。", "Japanese tap water can be drunk as is.")
    ]),
    ("集", "シュウ", "あつ(める)", "gather, meet", [
        ("集める", "あつめる", "to collect", "世界の切手を集めるのが趣味です。", "My hobby is collecting stamps from around the world."),
        ("集まる", "あつまる", "to gather", "駅前にたくさんの人が集まっています。", "Many people are gathering in front of the station."),
        ("集合", "しゅうごう", "gathering; meeting up", "朝8時に学校に集合してください。", "Please gather at school at 8 a.m.")
    ]),
    ("別", "ベツ", "わか(れる)、わ(ける)", "separate, branch off, diverge", [
        ("特別", "とくべつ", "special", "今日は特別な日なのでケーキを食べます。", "Today is a special day, so we will eat cake."),
        ("別れる", "わかれる", "to part; to separate", "駅で友達と別れました。", "I parted with my friend at the station."),
        ("別に", "べつに", "not particularly", "今は別に欲しいものはありません。", "There isn't anything I particularly want right now.")
    ]),
    ("物", "ブツ、モツ", "もの", "thing, object, matter", [
        ("荷物", "にもつ", "luggage", "重い荷物を持ってくれてありがとう。", "Thank you for carrying the heavy luggage."),
        ("食べ物", "たべもの", "food", "一番好きな食べ物はお寿司です。", "My favorite food is sushi."),
        ("買い物", "かいもの", "shopping", "デパートへ買い物に行きました。", "I went shopping at the department store.")
    ]),
    ("使", "シ", "つか(う)", "use, order, messenger, ambassador", [
        ("使う", "つかう", "to use", "箸を使ってご飯を食べます。", "I eat rice using chopsticks."),
        ("大使館", "たいしかん", "embassy", "ビザをもらうために大使館へ行きました。", "I went to the embassy to get a visa."),
        ("使用", "しよう", "use; usage", "ここは使用禁止です。", "Use is prohibited here.")
    ]),
    ("品", "ヒン", "しな", "goods, refinement, dignity, article", [
        ("作品", "さくひん", "a work (of art)", "学生たちの作品が展示されています。", "The students' works are on display."),
        ("品物", "しなもの", "goods; article", "この店の品物は質が良いです。", "The goods in this shop are of good quality."),
        ("食品", "しょくひん", "food products", "地下に食品売り場があります。", "There is a food section in the basement.")
    ]),
    ("計", "ケイ", "はか(る)", "plot, plan, scheme, measure", [
        ("時計", "とけい", "clock, watch", "新しい腕時計を買いました。", "I bought a new wristwatch."),
        ("計画", "けいかく", "plan", "旅行の計画を立てるのは楽しいです。", "Making travel plans is fun."),
        ("計算", "けいさん", "calculation", "電卓を使って計算しました。", "I calculated using a calculator.")
    ]),
    ("死", "シ", "し(ぬ)", "death, die", [
        ("死ぬ", "しぬ", "to die", "ペットの犬が去年死にました。", "My pet dog died last year."),
        ("必死", "ひっし", "desperate; frantic", "合格するために必死で勉強しました。", "I studied desperately in order to pass."),
        ("死亡", "しぼう", "death", "事故で死亡する人が減りました。", "The number of people dying in accidents has decreased.")
    ]),
    ("特", "トク", "", "special", [
        ("特急", "とっきゅう", "limited express", "特急電車に乗れば1時間で着きます。", "If you take the limited express train, you'll arrive in 1 hour."),
        ("特に", "とくに", "especially", "日本料理の中で特に天ぷらが好きです。", "Among Japanese foods, I especially like tempura."),
        ("特別", "とくべつ", "special", "誕生日に特別なプレゼントをもらいました。", "I received a special present for my birthday.")
    ]),
    ("私", "シ", "わたくし、わたし", "private, I, me", [
        ("私", "わたし", "I, me", "私の名前は田中です。", "My name is Tanaka."),
        ("私立", "しりつ", "private (institution)", "妹は私立の高校に通っています。", "My younger sister attends a private high school."),
        ("私生活", "しせいかつ", "private life", "仕事と私生活を分けています。", "I separate work and private life.")
    ]),
    ("始", "シ", "はじ(める)", "commence, begin", [
        ("始める", "はじめる", "to begin", "来月から日本語の勉強を始めます。", "I will start studying Japanese next month."),
        ("始まる", "はじまる", "to start (intransitive)", "授業は9時に始まります。", "Class starts at 9 o'clock."),
        ("開始", "かいし", "start", "会議を開始します。", "We will start the meeting.")
    ]),
    ("朝", "チョウ", "あさ", "morning", [
        ("朝", "あさ", "morning", "朝早く起きて散歩をしました。", "I woke up early in the morning and took a walk."),
        ("朝ご飯", "あさごはん", "breakfast", "毎朝7時に朝ご飯を食べます。", "I eat breakfast at 7 every morning."),
        ("今朝", "けさ", "this morning", "今朝はとても寒かったですね。", "It was very cold this morning, wasn't it?")
    ]),
    ("運", "ウン", "はこ(ぶ)", "carry, luck, destiny, fate, transport", [
        ("運動", "うんどう", "exercise", "健康のために運動をしています。", "I exercise for my health."),
        ("運転", "うんてん", "driving", "父は車の運転が上手です。", "My father is good at driving a car."),
        ("運ぶ", "はこぶ", "to carry", "机を隣の部屋へ運びました。", "I carried the desk to the next room.")
    ]),
    ("終", "シュウ", "お(わる)", "end, finish", [
        ("終わる", "おわる", "to end", "仕事は5時に終わります。", "Work finishes at 5 o'clock."),
        ("終点", "しゅうてん", "last stop; terminus", "この電車は東京が終点です。", "Tokyo is the final stop for this train."),
        ("最終", "さいしゅう", "last; final", "最終電車に乗り遅れました。", "I missed the last train.")
    ]),
    ("台", "ダイ、タイ", "うてな", "pedestal, a stand, counter for machines and vehicles", [
        ("台所", "だいどころ", "kitchen", "母が台所で料理を作っています。", "My mother is cooking in the kitchen."),
        ("台風", "たいふう", "typhoon", "大きな台風が近づいています。", "A big typhoon is approaching."),
        ("一台", "いちだい", "one (machine/vehicle)", "自転車を一台買いました。", "I bought one bicycle.")
    ]),
    ("広", "コウ", "ひろ(い)", "wide, broad, spacious", [
        ("広い", "ひろい", "wide", "この部屋はとても広くてきれいです。", "This room is very spacious and clean."),
        ("広場", "ひろば", "plaza; open square", "駅前の広場でお祭りがあります。", "There is a festival at the plaza in front of the station."),
        ("広がる", "ひろがる", "to spread", "美しい景色が目の前に広がっています。", "A beautiful view spreads out before my eyes.")
    ]),
    ("住", "ジュウ、チュウ", "す(む)", "dwell, reside, live, inhabit", [
        ("住所", "じゅうしょ", "address", "紙にあなたの住所を書いてください。", "Please write your address on the paper."),
        ("住む", "すむ", "to live", "私は大阪に住んでいます。", "I live in Osaka."),
        ("住民", "じゅうみん", "residents", "町の住民が公園を掃除しました。", "The town residents cleaned the park.")
    ]),
    ("無", "ム、ブ", "な(い)", "nothingness, none, nothing, nil, not", [
        ("無理", "むり", "impossible", "今日は仕事が多くて行くのは無理です。", "I have a lot of work today so it's impossible to go."),
        ("無料", "むりょう", "free of charge", "この美術館は学生は無料です。", "This art museum is free for students."),
        ("無い", "ない", "not exist; none", "時間が全くありません。", "I have no time at all.")
    ]),
    ("真", "シン", "ま、まこと", "true, reality, Buddhist sect", [
        ("写真", "しゃしん", "photograph", "旅行でたくさん写真を撮りました。", "I took many photos on my trip."),
        ("真ん中", "まんなか", "middle; center", "机の真ん中に花を置きました。", "I put flowers in the middle of the desk."),
        ("真冬", "まふゆ", "midwinter", "真冬はとても寒くなります。", "It gets very cold in midwinter.")
    ]),
    ("有", "ユウ、ウ", "あ(る)", "possess, have, exist, happen", [
        ("有名", "ゆうめい", "famous", "富士山は世界中で有名です。", "Mt. Fuji is famous around the world."),
        ("有料", "ゆうりょう", "paid; fee-charging", "この駐車場は有料です。", "This parking lot requires a fee."),
        ("有する", "ゆうする", "to possess", "豊かな自然を有しています。", "It possesses rich nature.")
    ]),
    ("口", "コウ", "くち", "mouth", [
        ("出口", "でぐち", "exit", "東の出口で待ち合わせましょう。", "Let's meet at the east exit."),
        ("入口", "いりぐち", "entrance", "入口の近くに傘立てがあります。", "There is an umbrella stand near the entrance."),
        ("人口", "じんこう", "population", "日本の人口は減少しています。", "Japan's population is decreasing.")
    ]),
    ("少", "ショウ", "すく(ない)、すこ(し)", "few, little", [
        ("少し", "すこし", "a little", "日本語が少し話せます。", "I can speak a little Japanese."),
        ("少ない", "すくない", "few", "今日はお客さんが少ないです。", "There are few customers today."),
        ("少年", "しょうねん", "boy", "公園で少年がサッカーをしています。", "A boy is playing soccer in the park.")
    ]),
    ("町", "チョウ", "まち", "town, village, block, street", [
        ("町", "まち", "town", "私の町はとても静かです。", "My town is very quiet."),
        ("町長", "ちょうちょう", "town mayor", "町長が新しい計画を発表しました。", "The town mayor announced a new plan."),
        ("下町", "したまち", "downtown; old town", "東京の下町を散歩しました。", "I walked around Tokyo's old town.")
    ]),
    ("料", "リョウ", "", "fee, materials", [
        ("料金", "りょうきん", "fee", "入場料金は500円です。", "The admission fee is 500 yen."),
        ("料理", "りょうり", "cooking", "日本料理の中で寿司が好きです。", "Among Japanese dishes, I like sushi."),
        ("材料", "ざいりょう", "ingredients", "スーパーで料理の材料を買いました。", "I bought cooking ingredients at the supermarket.")
    ]),
    ("工", "コウ、ク、グ", "", "craft, construction", [
        ("工場", "こうじょう", "factory", "兄は自動車工場で働いています。", "My older brother works at an automobile factory."),
        ("工事", "こうじ", "construction", "家の前で道路工事をしています。", "There is road construction in front of my house."),
        ("大工", "だいく", "carpenter", "大工さんが家を建てています。", "The carpenter is building a house.")
    ]),
    ("建", "ケン、コン", "た(てる)", "build", [
        ("建物", "たてもの", "building", "駅前に高い建物が増えました。", "Tall buildings have increased in front of the station."),
        ("建てる", "たてる", "to build", "来年新しい家を建てる予定です。", "I plan to build a new house next year."),
        ("建築", "けんちく", "architecture", "大学で建築を勉強しています。", "I am studying architecture at university.")
    ]),
    ("空", "クウ", "そら、から、あ(く)、す(く)、むな(しい)", "empty, sky, void, vacant, vacuum", [
        ("空港", "くうこう", "airport", "友達を空港まで迎えに行きました。", "I went to pick up my friend at the airport."),
        ("空", "そら", "sky", "今日の空はとても青いです。", "Today's sky is very blue."),
        ("空気", "くうき", "air", "山の空気はおいしいです。", "The mountain air is fresh.")
    ]),
    ("急", "キュウ", "いそ(ぐ)", "hurry, emergency, sudden, steep", [
        ("急ぐ", "いそぐ", "to hurry", "時間がないので急いでください。", "There is no time, so please hurry."),
        ("急に", "きゅうに", "suddenly", "急に雨が降り始めました。", "It suddenly started raining."),
        ("急行", "きゅうこう", "express train", "急行電車に乗りました。", "I rode the express train.")
    ]),
    ("止", "シ", "と(まる)、とど(まる)、や(める)、よ(す)", "stop, halt", [
        ("止まる", "とまる", "to stop", "この電車は次の駅に止まります。", "This train stops at the next station."),
        ("止める", "とめる", "to stop (something)", "駐車場に車を止めました。", "I parked the car in the parking lot."),
        ("中止", "ちゅうし", "cancellation", "雨のため試合は中止になりました。", "The match was cancelled due to rain.")
    ]),
    ("送", "ソウ", "おく(る)", "escort, send", [
        ("送る", "おくる", "to send", "友達にメールを送りました。", "I sent an email to my friend."),
        ("見送る", "みおくる", "to see off", "空港で家族を見送りました。", "I saw my family off at the airport."),
        ("送料", "そうりょう", "shipping fee", "この商品は送料が無料です。", "Shipping is free for this product.")
    ]),
    ("切", "セツ、サイ", "き(る)", "cut, cutoff, be sharp", [
        ("大切", "たいせつ", "important", "家族との時間はとても大切です。", "Time with family is very important."),
        ("切る", "きる", "to cut", "はさみで紙を切りました。", "I cut the paper with scissors."),
        ("切手", "きって", "postage stamp", "郵便局で切手を買いました。", "I bought stamps at the post office.")
    ]),
    ("転", "テン", "ころ(がる)", "revolve, turn around, change", [
        ("運転", "うんてん", "driving", "毎日車を運転して通勤します。", "I drive a car to commute every day."),
        ("自転車", "じてんしゃ", "bicycle", "駅の前に自転車を止めました。", "I parked my bicycle in front of the station."),
        ("転ぶ", "ころぶ", "to fall down", "雪で滑って転んでしまいました。", "I slipped on the snow and fell down.")
    ]),
    ("研", "ケン", "と(ぐ)", "polish, study of, sharpen", [
        ("研究", "けんきゅう", "research", "大学で日本の歴史を研究しています。", "I am researching Japanese history at university."),
        ("研修", "けんしゅう", "training", "来週から新入社員の研修があります。", "New employee training starts next week."),
        ("研ぐ", "とぐ", "to sharpen; to wash (rice)", "夕飯のためにお米を研ぎました。", "I washed the rice for dinner.")
    ]),
    ("足", "ソク", "あし、た(りる)", "leg, foot, be sufficient", [
        ("足", "あし", "foot, leg", "たくさん歩いたので足が痛いです。", "My feet hurt because I walked a lot."),
        ("足りる", "たりる", "to be sufficient", "お金が足りるかどうか心配です。", "I am worried whether the money will be enough."),
        ("遠足", "えんそく", "excursion; field trip", "来週、小学校の遠足があります。", "There is an elementary school field trip next week.")
    ]),
    ("究", "キュウ", "", "research, study", [
        ("研究所", "けんきゅうじょ", "research institute", "父は科学研究所で働いています。", "My father works at a science research institute."),
        ("研究", "けんきゅう", "research", "毎日実験をして研究を進めています。", "I conduct experiments every day to advance my research."),
        ("研究者", "けんきゅうしゃ", "researcher", "将来は医学の研究者になりたいです。", "In the future, I want to become a medical researcher.")
    ]),
    ("楽", "ガク、ラク", "たの(しい)", "music, comfort, ease", [
        ("楽しい", "たのしい", "fun", "友達と過ごす時間はとても楽しいです。", "Time spent with friends is very fun."),
        ("音楽", "おんがく", "music", "寝る前に静かな音楽を聴きます。", "I listen to quiet music before sleeping."),
        ("楽", "らく", "comfortable; easy", "この靴は軽くて歩くのが楽です。", "These shoes are light and comfortable to walk in.")
    ]),
    ("起", "キ", "お(きる)、おこ(す)", "wake up, get up; rouse", [
        ("起きる", "おきる", "to get up", "毎朝6時半に起きます。", "I wake up at 6:30 every morning."),
        ("起こす", "おこす", "to wake someone up", "7時に私を起こしてください。", "Please wake me up at 7 o'clock."),
        ("起こる", "おこる", "to happen", "昨日駅の近くで事故が起こりました。", "An accident happened near the station yesterday.")
    ]),
    ("着", "チャク", "き(る)、つ(く)", "arrive, wear, counter for suits of clothing", [
        ("着く", "つく", "to arrive", "飛行機は午後3時に東京に着きます。", "The airplane arrives in Tokyo at 3 p.m."),
        ("着る", "きる", "to wear", "寒いのでコートを着て出かけます。", "It's cold, so I will put on a coat and go out."),
        ("着物", "きもの", "kimono", "お正月に着物を着ました。", "I wore a kimono on New Year's.")
    ]),
    ("店", "テン", "みせ", "store, shop", [
        ("店", "みせ", "shop", "この店のパンはとても美味しいです。", "The bread at this shop is very delicious."),
        ("店員", "てんいん", "shop clerk", "店員さんが親切に教えてくれました。", "The shop clerk kindly showed me."),
        ("喫茶店", "きっさてん", "coffee shop", "駅前の喫茶店でコーヒーを飲みました。", "I drank coffee at a coffee shop in front of the station.")
    ]),
    ("病", "ビョウ", "や(む)", "ill, sick", [
        ("病気", "びょうき", "sickness", "病気にならないように気をつけています。", "I am careful not to get sick."),
        ("病院", "びょういん", "hospital", "病院に行って薬をもらいました。", "I went to the hospital and got medicine."),
        ("重病", "じゅうびょう", "serious illness", "祖父は重病でしたが元気になりました。", "My grandfather had a serious illness, but he recovered.")
    ]),
    ("質", "シツ、シチ", "たち、ただ(す)", "substance, quality, matter, temperament", [
        ("質問", "しつもん", "question", "分からないことがあれば質問してください。", "If there is anything you don't understand, please ask."),
        ("品質", "ひんしつ", "quality", "日本の製品は品質が良いです。", "Japanese products have good quality."),
        ("素質", "そしつ", "talent; aptitude", "彼には音楽の素質があります。", "He has talent for music.")
    ]),
    ("待", "タイ", "ま(つ)", "wait", [
        ("待つ", "まつ", "to wait", "駅の改札の前で待っています。", "I am waiting in front of the station ticket gate."),
        ("待合室", "まちあいしつ", "waiting room", "病院の待合室で本を読みました。", "I read a book in the hospital waiting room."),
        ("招待", "しょうたい", "invitation", "友達の結婚式に招待されました。", "I was invited to my friend's wedding.")
    ]),
    ("試", "シ", "こころ(みる)、ため(す)", "try, attempt, test, experiment", [
        ("試験", "しけん", "exam", "来月JLPTの試験を受けます。", "I will take the JLPT exam next month."),
        ("試す", "ためす", "to try", "新しい方法を試してみました。", "I tried a new method."),
        ("試合", "しあい", "match; game", "日曜日にサッカーの試合があります。", "There is a soccer match on Sunday.")
    ]),
    ("族", "ゾク", "", "family, tribe", [
        ("家族", "かぞく", "family", "私の家族は4人です。", "There are 4 people in my family."),
        ("民族", "みんぞく", "ethnic group", "いろいろな民族の文化を学びたいです。", "I want to learn about cultures of various ethnic groups."),
        ("水族館", "すいぞくかん", "aquarium", "週末に水族館へイルカを見に行きます。", "I will go to the aquarium to see dolphins on the weekend.")
    ]),
    ("銀", "ギン", "", "silver", [
        ("銀行", "ぎんこう", "bank", "銀行でお金を下ろしました。", "I withdrew money at the bank."),
        ("銀色", "ぎんいろ", "silver color", "銀色の時計を買いました。", "I bought a silver-colored watch."),
        ("水銀", "すいぎん", "mercury", "古い体温計には水銀が使われていました。", "Mercury was used in old thermometers.")
    ]),
    ("早", "ソウ、サッ", "はや(い)、はや(まる)、はや(める)", "early, quick, fast, speedy", [
        ("早い", "はやい", "early", "明日は朝早いのでもう寝ます。", "I have an early morning tomorrow, so I'm going to sleep now."),
        ("早起き", "はやおき", "early rising", "早起きは三文の徳と言います。", "They say the early bird catches the worm."),
        ("早速", "さっそく", "immediately; right away", "家に帰ったら早速やってみます。", "I will try it right away when I get home.")
    ]),
    ("映", "エイ", "うつ(る)、は(える)", "reflect, projection (as in 映画 movie)", [
        ("映画", "えいが", "movie", "昨夜面白い映画を見ました。", "I watched an interesting movie last night."),
        ("映画館", "えいがかん", "movie theater", "駅の近くに新しい映画館ができました。", "A new movie theater opened near the station."),
        ("映る", "うつる", "to be reflected", "湖にきれいな山が映っています。", "The beautiful mountain is reflected in the lake.")
    ]),
    ("親", "シン", "おや、した(しい)、した(しむ)", "parent, intimate", [
        ("親切", "しんせつ", "kind", "日本人はとても親切だと思います。", "I think Japanese people are very kind."),
        ("両親", "りょうしん", "parents", "両親は今、北海道に住んでいます。", "My parents currently live in Hokkaido."),
        ("親しい", "したしい", "close; intimate", "親しい友達と食事に行きました。", "I went out for a meal with a close friend.")
    ]),
    ("験", "ケン、ゲン", "", "effect, testing, verification, experience", [
        ("経験", "けいけん", "experience", "日本での生活はとても良い経験になりました。", "Living in Japan was a very good experience."),
        ("試験", "しけん", "examination", "明日は大切な試験の日です。", "Tomorrow is an important exam day."),
        ("実験", "じっけん", "experiment", "理科室で楽しい実験をしました。", "We did a fun experiment in the science room.")
    ]),
    ("英", "エイ", "", "distinguished, outstanding, English, United Kingdom", [
        ("英語", "えいご", "English", "英語と日本語を話すことができます。", "I can speak English and Japanese."),
        ("英国", "えいこく", "United Kingdom", "姉は英国に留学しています。", "My older sister is studying abroad in the UK."),
        ("英会話", "えいかいわ", "English conversation", "毎週英会話のクラスに通っています。", "I attend an English conversation class every week.")
    ]),
    ("医", "イ", "", "medicine, doctor, cure", [
        ("医者", "いしゃ", "doctor", "お医者さんに薬を出してもらいました。", "I had the doctor prescribe medicine."),
        ("医学", "いがく", "medical science", "彼は大学で医学を勉強しています。", "He is studying medicine at university."),
        ("医院", "いいん", "clinic", "家の近くに小さな医院があります。", "There is a small clinic near my house.")
    ]),
    ("仕", "シ、ジ", "つか(える)", "serve, attend, be present at", [
        ("仕事", "しごと", "work", "新しい仕事はとてもやりがいがあります。", "The new job is very rewarding."),
        ("仕方", "しかた", "way; method", "この料理の仕方を教えてください。", "Please teach me how to cook this dish."),
        ("仕える", "つかえる", "to serve", "昔、武士は殿様に仕えていました。", "Long ago, samurai served their lords.")
    ]),
    ("去", "キョ、コ", "さ(る)", "leave, go away", [
        ("去年", "きょねん", "last year", "去年の冬はとても雪が多かったです。", "Last winter there was a lot of snow."),
        ("過去", "かこ", "past", "過去の失敗から多くのことを学びました。", "I learned a lot from past mistakes."),
        ("去る", "さる", "to leave", "夏が去り、涼しい秋がやって来ました。", "Summer passed and cool autumn arrived.")
    ]),
    ("味", "ミ", "あじ、あじ(わう)", "taste, flavor", [
        ("意味", "いみ", "meaning", "この言葉の意味が分かりますか。", "Do you understand the meaning of this word?"),
        ("味", "あじ", "taste; flavor", "このスープは少し味が薄いですね。", "This soup tastes a bit mild."),
        ("趣味", "しゅみ", "hobby", "私の趣味は写真を撮ることです。", "My hobby is taking photographs.")
    ]),
    ("写", "シャ", "うつ(す)、うつ(る)", "copy, transcribe", [
        ("写真", "しゃしん", "photograph", "家族みんなで記念写真を撮りました。", "The whole family took a commemorative photo."),
        ("写す", "うつす", "to copy", "黒板の字をノートに写しました。", "I copied the letters from the blackboard into my notebook."),
        ("写る", "うつる", "to appear in a photo", "この写真には全員がきれいに写っています。", "Everyone appears nicely in this photo.")
    ]),
    ("字", "ジ", "あざ", "character, letter", [
        ("漢字", "かんじ", "kanji", "毎日漢字を10個覚えています。", "I memorize 10 kanji every day."),
        ("字", "じ", "character; handwriting", "彼女は字がとてもきれいです。", "Her handwriting is very neat."),
        ("文字", "もじ", "letter; character", "小さい文字が読みにくいです。", "Small letters are hard to read.")
    ]),
    ("答", "トウ", "こた(える)", "answer", [
        ("答える", "こたえる", "to answer", "先生の質問に大きな声で答えました。", "I answered the teacher's question in a loud voice."),
        ("答え", "こたえ", "answer", "問題の答えをノートに書きました。", "I wrote the answer to the problem in my notebook."),
        ("回答", "かいとう", "reply; answer", "アンケートに回答をお願いします。", "Please answer the questionnaire.")
    ]),
    ("夜", "ヤ", "よ、よる", "night, evening", [
        ("夜", "よる", "night", "夜は静かで勉強しやすいです。", "Night is quiet and easy to study."),
        ("今夜", "こんや", "tonight", "今夜は星がとてもきれいに見えます。", "The stars look very beautiful tonight."),
        ("夜中", "よなか", "midnight", "夜中に大きな音がして目が覚めました。", "I woke up at midnight because of a loud noise.")
    ]),
    ("音", "イン、オン", "おと、ね", "sound", [
        ("音楽", "おんがく", "music", "日本の音楽をよく聴きます。", "I often listen to Japanese music."),
        ("音", "おと", "sound", "外から変な音が聞こえます。", "A strange sound can be heard from outside."),
        ("発音", "はつおん", "pronunciation", "正しい発音を身につけたいです。", "I want to acquire correct pronunciation.")
    ]),
    ("注", "チュウ", "そそ(ぐ)、さ(す)、つ(ぐ)", "pour, concentrate on, annotate", [
        ("注意", "ちゅうい", "caution", "冬の道は滑りやすいので注意してください。", "Winter roads are slippery, so please be careful."),
        ("注文", "ちゅうもん", "order", "レストランでカレーを注文しました。", "I ordered curry at the restaurant."),
        ("注ぐ", "そそぐ", "to pour", "コップに冷たいお茶を注ぎました。", "I poured cold tea into the glass.")
    ]),
    ("帰", "キ", "かえ(る)、かえ(す)", "return, go back, come back", [
        ("帰る", "かえる", "to return", "午後6時に家へ帰ります。", "I go home at 6 p.m."),
        ("帰国", "きこく", "returning to one's country", "来週、国へ帰国する予定です。", "I plan to return to my country next week."),
        ("帰り", "かえり", "return trip", "学校の帰りに本屋に寄りました。", "I stopped by the bookstore on the way home from school.")
    ]),
    ("古", "コ", "ふる(い)、ふる(す)", "old, ancient", [
        ("古い", "ふるい", "old", "京都には古いお寺がたくさんあります。", "There are many old temples in Kyoto."),
        ("中古", "ちゅうこ", "secondhand", "中古の自転車を安く買いました。", "I bought a secondhand bicycle cheaply."),
        ("古代", "こだい", "ancient times", "古代の歴史に興味があります。", "I am interested in ancient history.")
    ]),
    ("歌", "カ", "うた、うた(う)", "song, sing", [
        ("歌", "うた", "song", "この日本の歌が大好きです。", "I love this Japanese song."),
        ("歌う", "うたう", "to sing", "カラオケで楽しく歌いました。", "I had fun singing at karaoke."),
        ("歌手", "かしゅ", "singer", "有名な歌手のライブに行きました。", "I went to a famous singer's live concert.")
    ]),
    ("買", "バイ", "か(う)", "buy", [
        ("買う", "かう", "to buy", "新しいパソコンを買いたいです。", "I want to buy a new computer."),
        ("買い物", "かいもの", "shopping", "週末は母と買い物に行きます。", "I go shopping with my mother on weekends."),
        ("売買", "ばいばい", "buying and selling", "インターネットで本の売買をしています。", "I buy and sell books on the internet.")
    ]),
    ("悪", "アク、オ", "わる(い)", "bad, evil", [
        ("悪い", "わるい", "bad", "今日は天気が悪いですね。", "The weather is bad today, isn't it?"),
        ("気分が悪い", "きぶんがわるい", "feeling sick", "少し気分が悪いので休みます。", "I feel a little sick, so I'll rest."),
        ("最悪", "さいあく", "worst", "傘を忘れて最悪でした。", "I forgot my umbrella, which was the worst.")
    ]),
    ("図", "ズ、ト", "はか(る)", "drawing, chart, map, diagram", [
        ("図書館", "としょかん", "library", "図書館で静かに本を読みました。", "I quietly read a book in the library."),
        ("地図", "ちず", "map", "新しい地図アプリを使っています。", "I am using a new map app."),
        ("合図", "あいず", "signal", "先生の合図で走り始めました。", "We started running at the teacher's signal.")
    ]),
    ("週", "シュウ", "", "week", [
        ("来週", "らいしゅう", "next week", "来週から新しい授業が始まります。", "New classes start next week."),
        ("今週", "こんしゅう", "this week", "今週はとても忙しいです。", "This week is very busy."),
        ("先週", "せんしゅう", "last week", "先週友達と映画を見ました。", "I watched a movie with a friend last week.")
    ]),
    ("室", "シツ", "むろ", "room, cellar", [
        ("教室", "きょうしつ", "classroom", "教室の窓を開けて空気を入れ替えました。", "I opened the classroom window to air out the room."),
        ("会議室", "かいぎしつ", "conference room", "3階の会議室に集まってください。", "Please gather in the 3rd-floor conference room."),
        ("室内", "しつない", "indoors", "雨の日は室内で遊びます。", "On rainy days we play indoors.")
    ]),
    ("歩", "フ、ホ、ブ", "ある(く)、あゆ(む)", "walk, counter for steps", [
        ("散歩", "さんぽ", "a walk", "毎朝犬と公園を散歩します。", "I walk the dog in the park every morning."),
        ("歩く", "あるく", "to walk", "駅から家まで15分歩きます。", "I walk 15 minutes from the station to my house."),
        ("歩道", "ほどう", "sidewalk", "自転車は歩道を走らないでください。", "Please do not ride bicycles on the sidewalk.")
    ]),
    ("風", "フウ、フ", "かぜ、かざ-", "wind", [
        ("風", "かぜ", "wind", "今日は涼しい風が吹いています。", "A cool wind is blowing today."),
        ("台風", "たいふう", "typhoon", "台風のため学校が休みになりました。", "School was cancelled due to the typhoon."),
        ("風邪", "かぜ", "cold (illness)", "風邪をひいて熱が出ました。", "I caught a cold and got a fever.")
    ]),
    ("紙", "シ", "かみ", "paper", [
        ("紙", "かみ", "paper", "この紙に名前を書いてください。", "Please write your name on this paper."),
        ("手紙", "てがみ", "letter", "友達から長い手紙が届きました。", "A long letter arrived from my friend."),
        ("折り紙", "おりがみ", "origami", "子供に折り紙の折り方を教えました。", "I taught the child how to fold origami.")
    ]),
    ("黒", "コク", "くろ", "black", [
        ("黒い", "くろい", "black", "黒い猫が庭に座っています。", "A black cat is sitting in the garden."),
        ("黒板", "こくばん", "blackboard", "先生が黒板に漢字を書きました。", "The teacher wrote kanji on the blackboard."),
        ("白黒", "しろくろ", "black and white", "昔は白黒のテレビしかありませんでした。", "In the past there were only black and white TVs.")
    ]),
    ("花", "カ、ケ", "はな", "flower", [
        ("花", "はな", "flower", "庭にきれいな花が咲いています。", "Beautiful flowers are blooming in the garden."),
        ("花見", "はなみ", "cherry blossom viewing", "春にみんなでお花見をしました。", "Everyone went cherry blossom viewing in spring."),
        ("花火", "はなび", "fireworks", "夏祭りで大きな花火を見ました。", "I saw big fireworks at the summer festival.")
    ]),
    ("春", "シュン", "はる", "spring", [
        ("春", "はる", "spring", "春になると桜が咲きます。", "Cherry blossoms bloom when spring comes."),
        ("春休み", "はるやすみ", "spring break", "春休みに京都へ行くつもりです。", "I intend to go to Kyoto during spring break."),
        ("青春", "せいしゅん", "youth", "高校の仲間と青春を過ごしました。", "I spent my youth with high school friends.")
    ]),
    ("赤", "セキ、シャク", "あか(い)", "red", [
        ("赤い", "あかい", "red", "赤いりんごを3つ買いました。", "I bought three red apples."),
        ("赤ちゃん", "あかちゃん", "baby", "姉に可愛い赤ちゃんが生まれました。", "My older sister had a cute baby."),
        ("赤道", "せきどう", "equator", "赤道の近くは一年中暑いです。", "Near the equator it is hot all year round.")
    ]),
    ("青", "セイ、ショウ", "あお(い)", "blue", [
        ("青い", "あおい", "blue", "今日は雲がなくて青い空です。", "Today there are no clouds and the sky is blue."),
        ("青信号", "あおしんごう", "green traffic light", "青信号になったら渡りましょう。", "Let's cross when the light turns green."),
        ("青年", "せいねん", "youth; young man", "礼儀正しい青年が道を教えてくれました。", "A polite young man showed me the way.")
    ]),
    ("館", "カン", "やかた", "building, mansion", [
        ("大使館", "たいしかん", "embassy", "大使館へ書類を取りに行きました。", "I went to the embassy to pick up documents."),
        ("図書館", "としょかん", "library", "図書館は月曜日が休みです。", "The library is closed on Mondays."),
        ("美術館", "びじゅつかん", "art museum", "有名な美術館に行きました。", "I went to a famous art museum.")
    ]),
    ("屋", "オク", "や", "roof, house, shop, dealer, seller", [
        ("本屋", "ほんや", "bookshop", "駅前の本屋で雑誌を買いました。", "I bought a magazine at the bookstore in front of the station."),
        ("部屋", "へや", "room", "自分の部屋を毎日掃除します。", "I clean my room every day."),
        ("屋上", "おくじょう", "rooftop", "デパートの屋上から町が見えます。", "You can see the town from the department store rooftop.")
    ]),
    ("色", "ショク、シキ", "いろ", "color", [
        ("色", "いろ", "color", "どんな色が一番好きですか。", "What color do you like best?"),
        ("いろいろ", "いろいろ", "various", "日本にはいろいろな祭りがあります。", "There are various festivals in Japan."),
        ("景色", "けしき", "scenery", "山の上からの景色は最高でした。", "The scenery from the top of the mountain was wonderful.")
    ]),
    ("走", "ソウ", "はし(る)", "run", [
        ("走る", "はしる", "to run", "毎朝公園の中を走っています。", "I run in the park every morning."),
        ("競走", "きょうそう", "race", "運動会でリレーの競走をしました。", "We ran a relay race at the sports day."),
        ("ご馳走", "ごちそう", "feast", "祖母が美味しいご馳走を作ってくれました。", "My grandmother made a delicious feast.")
    ]),
    ("秋", "シュウ", "あき", "autumn, fall", [
        ("秋", "あき", "autumn", "秋は食べ物がおいしい季節です。", "Autumn is the season when food is delicious."),
        ("秋分", "しゅうぶん", "autumnal equinox", "秋分の日は祝日です。", "Autumnal Equinox Day is a holiday."),
        ("秋風", "あきかぜ", "autumn breeze", "涼しい秋風が吹いています。", "A cool autumn breeze is blowing.")
    ]),
    ("夏", "カ、ゲ", "なつ", "summer", [
        ("夏", "なつ", "summer", "夏は海や山へ行くのが楽しみです。", "In summer I look forward to going to the sea or mountains."),
        ("夏休み", "なつやすみ", "summer vacation", "夏休みに国へ帰ります。", "I will return to my country during summer vacation."),
        ("真夏", "まなつ", "midsummer", "真夏の太陽はとても眩しいです。", "The midsummer sun is very bright.")
    ]),
    ("習", "シュウ", "なら(う)", "learn", [
        ("習う", "ならう", "to learn", "子供のころからピアノを習っています。", "I have been learning piano since I was a child."),
        ("練習", "れんしゅう", "practice", "毎日漢字を書く練習をしています。", "I practice writing kanji every day."),
        ("復習", "ふくしゅう", "review", "家に帰ってから今日の授業を復習します。", "I review today's lesson after getting home.")
    ]),
    ("駅", "エキ", "", "station", [
        ("駅", "えき", "station", "次の駅で電車を降ります。", "I will get off the train at the next station."),
        ("駅前", "えきまえ", "in front of the station", "駅前に新しいカフェがオープンしました。", "A new cafe opened in front of the station."),
        ("駅員", "えきいん", "station staff", "駅員さんに切符のことを聞きました。", "I asked the station staff about the ticket.")
    ]),
    ("洋", "ヨウ", "", "ocean, sea, Western style", [
        ("洋服", "ようふく", "Western clothes", "休日に洋服を買いに行きました。", "I went to buy Western clothes on my day off."),
        ("西洋", "せいよう", "the West", "西洋の絵画も日本の絵画も好きです。", "I like both Western and Japanese paintings."),
        ("太平洋", "たいへいよう", "Pacific Ocean", "日本の東には太平洋があります。", "To the east of Japan is the Pacific Ocean.")
    ]),
    ("旅", "リョ", "たび", "travel, trip, journey", [
        ("旅行", "りょこう", "trip", "夏休みに北海道へ旅行します。", "I will travel to Hokkaido during summer break."),
        ("旅館", "りょかん", "Japanese inn", "温泉のある旅館に泊まりました。", "I stayed at a Japanese inn with a hot spring."),
        ("一人旅", "ひとりたび", "solo travel", "いつか一人旅をしてみたいです。", "I want to try traveling alone someday.")
    ]),
    ("服", "フク", "", "clothing, admit, obey", [
        ("制服", "せいふく", "uniform", "この高校の制服はとてもおしゃれです。", "This high school's uniform is very stylish."),
        ("服", "ふく", "clothes", "季節に合わせて服を選びます。", "I choose clothes according to the season."),
        ("洋服", "ようふく", "Western-style clothing", "デパートで素敵な洋服を見つけました。", "I found lovely clothes at the department store.")
    ]),
    ("夕", "セキ", "ゆう", "evening", [
        ("夕方", "ゆうがた", "evening", "夕方6時に晩ご飯を食べます。", "I eat dinner at 6 in the evening."),
        ("夕日", "ゆうひ", "setting sun", "海に見える夕日がとてもきれいです。", "The setting sun visible over the sea is very beautiful."),
        ("夕食", "ゆうしょく", "dinner", "今日の夕食は魚料理です。", "Today's dinner is a fish dish.")
    ]),
    ("借", "シャク", "か(りる)", "borrow, rent", [
        ("借りる", "かりる", "to borrow", "図書館で日本の小説を借りました。", "I borrowed a Japanese novel from the library."),
        ("借金", "しゃっきん", "debt", "借金をせずに生活したいです。", "I want to live without debt."),
        ("借家", "しゃくや", "rented house", "駅から近い借家に住んでいます。", "I live in a rented house near the station.")
    ]),
    ("曜", "ヨウ", "", "weekday", [
        ("日曜日", "にちようび", "Sunday", "日曜日はゆっくり休みます。", "I rest well on Sunday."),
        ("何曜日", "なんようび", "what day of the week", "今日は何曜日ですか。", "What day of the week is it today?"),
        ("月曜日", "げつようび", "Monday", "月曜日の朝はいつも眠いです。", "I am always sleepy on Monday mornings.")
    ]),
    ("飲", "イン", "の(む)", "drink", [
        ("飲む", "のむ", "to drink", "朝起きたらまず水を飲みます。", "First thing when I wake up, I drink water."),
        ("飲み物", "のみもの", "beverage; drink", "何か冷たい飲み物をください。", "Please give me something cold to drink."),
        ("飲酒", "いんしゅ", "drinking alcohol", "20歳未満の飲酒は禁止されています。", "Drinking under age 20 is prohibited.")
    ]),
    ("肉", "ニク", "", "meat, flesh", [
        ("牛肉", "ぎゅうにく", "beef", "すき焼きには美味しい牛肉を使います。", "Delicious beef is used for sukiyaki."),
        ("豚肉", "ぶたにく", "pork", "豚肉と野菜を炒めました。", "I stir-fried pork and vegetables."),
        ("肉", "にく", "meat", "魚より肉の方が好きです。", "I like meat better than fish.")
    ]),
    ("貸", "タイ", "か(す)、かし", "lend, loan", [
        ("貸す", "かす", "to lend", "友達にペンを貸してあげました。", "I lent my pen to my friend."),
        ("貸し出し", "かしだし", "lending; rental", "この本は貸し出し中です。", "This book is currently checked out."),
        ("貸家", "かしや", "house for rent", "駅の近くに貸家があります。", "There is a house for rent near the station.")
    ]),
    ("堂", "ドウ", "", "hall", [
        ("食堂", "しょくどう", "cafeteria", "昼休みは学生食堂で食べます。", "During lunch break I eat at the student cafeteria."),
        ("講堂", "こうどう", "auditorium", "講堂で入学式が行われました。", "The entrance ceremony was held in the auditorium."),
        ("堂々と", "どうどうと", "confidently", "みんなの前で堂々と話しました。", "I spoke confidently in front of everyone.")
    ]),
    ("鳥", "チョウ", "とり", "bird, chicken", [
        ("鳥", "とり", "bird", "空を白い鳥が飛んでいます。", "A white bird is flying in the sky."),
        ("鶏肉", "とりにく", "chicken meat", "鳥肉を使って唐揚げを作りました。", "I made fried chicken using chicken meat."),
        ("小鳥", "ことり", "small bird", "毎朝、小鳥の声で目が覚めます。", "Every morning I wake up to the sound of little birds.")
    ]),
    ("飯", "ハン", "めし", "meal, boiled rice, cooked rice", [
        ("ご飯", "ごはん", "cooked rice, meal", "朝ご飯はしっかり食べましょう。", "Let's eat a good breakfast."),
        ("昼ご飯", "ひるごはん", "lunch", "12時に昼ご飯を食べました。", "I ate lunch at 12 o'clock."),
        ("晩ご飯", "ばんごはん", "dinner", "今夜の晩ご飯は何ですか。", "What is for dinner tonight?")
    ]),
    ("勉", "ベン", "つと(める)", "make efforts, endeavor, study", [
        ("勉強", "べんきょう", "study", "毎日2時間日本語を勉強しています。", "I study Japanese for 2 hours every day."),
        ("勤勉", "きんべん", "diligent", "彼はとても勤勉な学生です。", "He is a very diligent student."),
        ("勉学", "べんがく", "studies", "勉学に励んで良い成績を取りたいです。", "I want to study hard and get good grades.")
    ]),
    ("冬", "トウ", "ふゆ", "winter", [
        ("冬", "ふゆ", "winter", "冬はスキーをするのが楽しいです。", "Skiing in winter is fun."),
        ("冬休み", "ふゆやすみ", "winter vacation", "冬休みは家族と過ごします。", "I spend winter vacation with my family."),
        ("真冬", "まふゆ", "midwinter", "真冬でも部屋の中は暖かいです。", "Even in midwinter, it is warm inside the room.")
    ]),
    ("昼", "チュウ", "ひる", "daytime, noon", [
        ("昼", "ひる", "noon, daytime", "昼は学校で勉強し、夜は働きます。", "I study at school during the day and work at night."),
        ("昼休み", "ひるやすみ", "lunch break", "昼休みに友達とおしゃべりをしました。", "I chatted with friends during lunch break."),
        ("昼寝", "ひるね", "nap", "休日の午後に昼寝をしました。", "I took a nap on my day off afternoon.")
    ]),
    ("茶", "チャ、サ", "", "tea, brown", [
        ("お茶", "おちゃ", "tea", "食後に温かいお茶を飲みます。", "I drink warm tea after meals."),
        ("茶色", "ちゃいろ", "brown", "茶色い犬を飼っています。", "I have a brown dog."),
        ("喫茶店", "きっさてん", "cafe", "喫茶店でケーキと紅茶を食べました。", "I had cake and black tea at the cafe.")
    ]),
    ("弟", "テイ、ダイ、デ", "おとうと", "younger brother, brother", [
        ("弟", "おとうと", "younger brother", "弟は今年中学生になりました。", "My younger brother became a junior high student this year."),
        ("兄弟", "きょうだい", "siblings", "私は三人兄弟の一番上です。", "I am the oldest of three siblings."),
        ("弟子", "でし", "apprentice; disciple", "有名な料理人の弟子になりました。", "I became an apprentice to a famous chef.")
    ]),
    ("牛", "ギュウ", "うし", "cow", [
        ("牛", "うし", "cow", "牧場でたくさんの牛を見ました。", "I saw many cows at the farm."),
        ("牛乳", "ぎゅうにゅう", "milk", "毎朝コップ一杯の牛乳を飲みます。", "I drink a glass of milk every morning."),
        ("牛肉", "ぎゅうにく", "beef", "この店は牛肉が美味しいです。", "The beef at this restaurant is delicious.")
    ]),
    ("魚", "ギョ", "うお、さかな", "fish", [
        ("魚", "さかな", "fish", "スーパーで新鮮な魚を買いました。", "I bought fresh fish at the supermarket."),
        ("金魚", "きんぎょ", "goldfish", "お祭りで金魚すくいをしました。", "I scooped goldfish at the festival."),
        ("焼き魚", "やきざかな", "grilled fish", "日本の朝ご飯は焼き魚が多いです。", "Japanese breakfasts often feature grilled fish.")
    ]),
    ("兄", "キョウ、ケイ", "あに", "elder brother", [
        ("兄", "あに", "elder brother", "兄は東京の大学に通っています。", "My older brother attends a university in Tokyo."),
        ("お兄さん", "おにいさん", "older brother (polite)", "お兄さんはお元気ですか。", "Is your older brother doing well?"),
        ("兄弟", "きょうだい", "siblings", "兄弟で仲良く遊んでいます。", "The siblings are playing nicely together.")
    ]),
    ("犬", "ケン", "いぬ", "dog", [
        ("犬", "いぬ", "dog", "白い犬を公園で見かけました。", "I saw a white dog in the park."),
        ("子犬", "こいぬ", "puppy", "とても可愛い子犬がいます。", "There is a very cute puppy."),
        ("番犬", "ばんけん", "watchdog", "この犬は家を守る立派な番犬です。", "This dog is a fine watchdog protecting the house.")
    ]),
    ("妹", "マイ", "いもうと", "younger sister", [
        ("妹", "いもうと", "younger sister", "妹は絵を描くのが大好きです。", "My younger sister loves drawing pictures."),
        ("姉妹", "しまい", "sisters", "彼女たちはとても仲の良い姉妹です。", "They are very close sisters."),
        ("妹さん", "いもうとさん", "someone's younger sister", "妹さんは何歳ですか。", "How old is your younger sister?")
    ]),
    ("姉", "シ", "あね", "elder sister", [
        ("姉", "あね", "elder sister", "姉は看護師として働いています。", "My older sister works as a nurse."),
        ("お姉さん", "おねえさん", "older sister (polite)", "お姉さんは料理が上手ですね。", "Your older sister is good at cooking, isn't she?"),
        ("姉妹", "しまい", "sisters", "姉妹で同じ服を着ています。", "The sisters are wearing the same clothes.")
    ]),
    ("漢", "カン", "", "China, kanji, Chinese character (漢字)", [
        ("漢字", "かんじ", "kanji", "漢字の練習はとても大切です。", "Practicing kanji is very important."),
        ("漢和辞典", "かんわじてん", "kanji dictionary", "漢和辞典で難しい字を調べました。", "I looked up a difficult character in a kanji dictionary."),
        ("漢方薬", "かんぽうやく", "Chinese herbal medicine", "漢方薬を飲んで体調が良くなりました。", "I took Chinese herbal medicine and felt better.")
    ]),

    # Part 2: Extra kanji from Basic Kanji Book (168-252)
    ("晩", "バン", "", "night", [
        ("今晩", "こんばん", "tonight", "今晩は一緒にご飯を食べませんか。", "Won't you eat dinner together tonight?"),
        ("晩ご飯", "ばんごはん", "dinner", "7時に晩ご飯を食べます。", "I eat dinner at 7 o'clock."),
        ("毎晩", "まいばん", "every night", "毎晩寝る前に日記を書きます。", "I write in my diary every night before bed.")
    ]),
    ("午", "ゴ", "", "noon", [
        ("午前", "ごぜん", "morning, a.m.", "午前中は図書館で勉強しました。", "I studied in the library during the morning."),
        ("午後", "ごご", "afternoon, p.m.", "午後は友達とテニスの練習をします。", "I will practice tennis with my friend in the afternoon."),
        ("正午", "しょうご", "noon", "正午に会議が始まります。", "The meeting starts at noon.")
    ]),
    ("前", "ゼン", "まえ", "before, front, previous", [
        ("前半", "ぜんはん", "the first half", "映画の前半はとても面白かったです。", "The first half of the movie was very interesting."),
        ("名前", "なまえ", "name", "ここにお名前を書いてください。", "Please write your name here."),
        ("前", "まえ", "front; before", "駅の前で待ち合わせましょう。", "Let's meet in front of the station.")
    ]),
    ("後", "ゴ、コウ", "あと、のち、うしろ", "after, later; back, behind", [
        ("午後", "ごご", "afternoon, p.m.", "午後3時に病院へ行きます。", "I will go to the hospital at 3 p.m."),
        ("後ろ", "うしろ", "behind; back", "私の後ろに田中さんが座っています。", "Mr. Tanaka is sitting behind me."),
        ("最後", "さいご", "last; end", "最後まで諦めないで頑張りましょう。", "Let's keep trying until the end without giving up.")
    ]),
    ("毎", "マイ", "", "every", [
        ("毎日", "まいにち", "every day", "毎日朝6時に起きます。", "I wake up at 6 a.m. every day."),
        ("毎週", "まいしゅう", "every week", "毎週土曜日に日本語のクラスがあります。", "There is a Japanese class every Saturday."),
        ("毎年", "まいとし", "every year", "毎年夏に海へ行きます。", "I go to the sea every summer.")
    ]),
    ("泳", "エイ", "およ(ぐ)", "swim", [
        ("水泳", "すいえい", "swimming", "水泳は体にとても良いスポーツです。", "Swimming is a sport that is very good for the body."),
        ("泳ぐ", "およぐ", "to swim", "プールで500メートル泳ぎました。", "I swam 500 meters in the pool."),
        ("遠泳", "えんえい", "long-distance swim", "夏休みに海で遠泳の練習をしました。", "I practiced long-distance swimming in the sea during summer break.")
    ]),
    ("油", "ユ", "あぶら", "oil", [
        ("石油", "せきゆ", "petroleum", "石油は日本にとって重要な資源です。", "Petroleum is an important resource for Japan."),
        ("油", "あぶら", "oil", "フライパンに少し油を引きました。", "I put a little oil in the frying pan."),
        ("醤油", "しょうゆ", "soy sauce", "お刺身に醤油をつけて食べます。", "I eat sashimi with soy sauce.")
    ]),
    ("酒", "シュ", "さけ", "rice wine, liquor", [
        ("日本酒", "にほんしゅ", "Japanese sake", "お父さんは日本酒が好きです。", "My father likes Japanese sake."),
        ("お酒", "おさけ", "alcohol; liquor", "お酒は20歳になってから飲みましょう。", "Let's drink alcohol after turning 20."),
        ("居酒屋", "いざかや", "Japanese pub", "金曜日の夜に友達と居酒屋へ行きました。", "I went to an izakaya with friends on Friday night.")
    ]),
    ("校", "コウ", "", "school", [
        ("学校", "がっこう", "school", "学校へ歩いて通っています。", "I walk to school."),
        ("高校", "こうこう", "high school", "妹は来年高校に入学します。", "My younger sister will enter high school next year."),
        ("校長", "こうちょう", "school principal", "校長先生が朝礼で話をしました。", "The principal gave a talk at the morning assembly.")
    ]),
    ("時", "ジ", "とき", "time, hour", [
        ("一時間", "いちじかん", "one hour", "毎日一時間読書をします。", "I read books for one hour every day."),
        ("時間", "じかん", "time", "約束の時間に遅れないでください。", "Please don't be late for the appointed time."),
        ("時計", "とけい", "watch; clock", "壁に大きな時計がかかっています。", "A big clock is hanging on the wall.")
    ]),
    ("語", "ゴ", "かた(る)", "word, language", [
        ("日本語", "にほんご", "Japanese language", "日本語の勉強はとても楽しいです。", "Studying Japanese is very fun."),
        ("英語", "えいご", "English", "英語の歌を歌うのが好きです。", "I like singing English songs."),
        ("語る", "かたる", "to talk; to tell", "将来の夢について語り合いました。", "We talked about our future dreams.")
    ]),
    ("宅", "タク", "", "house, home, residence", [
        ("自宅", "じたく", "my house", "今日は自宅で仕事をする日です。", "Today is a day I work from home."),
        ("お宅", "おたく", "someone's home", "先生のお宅を訪問しました。", "I visited the teacher's home."),
        ("帰宅", "きたく", "returning home", "いつも7時ごろに帰宅します。", "I usually return home around 7 o'clock.")
    ]),
    ("客", "キャク", "", "guest, customer", [
        ("乗客", "じょうきゃく", "passenger", "電車にはたくさんの乗客が乗っていました。", "Many passengers were riding the train."),
        ("お客さん", "おきゃくさん", "customer; guest", "店にお客さんがたくさん来ました。", "Many customers came to the shop."),
        ("観客", "かんきゃく", "spectator; audience", "試合会場は観客でいっぱいでした。", "The stadium was full of spectators.")
    ]),
    ("薬", "ヤク", "くすり", "medicine", [
        ("薬局", "やっきょく", "pharmacy", "薬局で風邪薬を買いました。", "I bought cold medicine at the pharmacy."),
        ("薬", "くすり", "medicine", "食後にこの薬を飲んでください。", "Please take this medicine after meals."),
        ("目薬", "めぐすり", "eye drops", "目が疲れたので目薬をさしました。", "My eyes were tired so I used eye drops.")
    ]),
    ("今", "コン", "いま", "now, present", [
        ("今月", "こんげつ", "this month", "今月はテストがたくさんあります。", "There are many tests this month."),
        ("今日", "きょう", "today", "今日はとても良い天気ですね。", "The weather is very nice today."),
        ("今", "いま", "now", "今ちょうど家に着いたところです。", "I have just arrived home right now.")
    ]),
    ("雪", "セツ", "ゆき", "snow", [
        ("雪国", "ゆきぐに", "snowy country", "新潟は有名な雪国です。", "Niigata is a famous snowy region."),
        ("雪", "ゆき", "snow", "朝からずっと雪が降っています。", "It has been snowing since morning."),
        ("大雪", "おおゆき", "heavy snow", "大雪で電車が止まってしまいました。", "The trains stopped because of heavy snow.")
    ]),
    ("雲", "ウン", "くも", "cloud", [
        ("雲", "くも", "a cloud", "空に白い雲が浮かんでいます。", "White clouds are floating in the sky."),
        ("雨雲", "あまぐも", "rain cloud", "暗い雨雲が近づいてきました。", "Dark rain clouds are approaching."),
        ("雲海", "うんかい", "sea of clouds", "山の頂上からきれいな雲海が見えました。", "A beautiful sea of clouds was visible from the mountain peak.")
    ]),
    ("電", "デン", "", "electricity", [
        ("電話", "でんわ", "telephone", "母に電話をかけました。", "I called my mother on the phone."),
        ("電車", "でんしゃ", "train", "毎朝電車に乗って学校へ行きます。", "I take the train to school every morning."),
        ("電気", "でんき", "electricity; light", "部屋を出るときは電気を消してください。", "Please turn off the light when leaving the room.")
    ]),
    ("疲", "ヒ", "つか(れる)", "fatigue, worn out", [
        ("疲れる", "つかれる", "to be tired", "一日中歩いたのでとても疲れました。", "I got very tired from walking all day."),
        ("疲れ", "つかれ", "fatigue", "温泉に入って疲れを取りたいです。", "I want to soak in a hot spring to relieve my fatigue."),
        ("疲労", "ひろう", "exhaustion", "疲労がたまっているのでよく寝ます。", "Exhaustion has built up, so I will sleep well.")
    ]),
    ("痛", "ツウ", "いた(い)、いた(む)", "pain", [
        ("頭痛", "ずつう", "headache", "朝から頭痛がしてつらいです。", "I have had a headache since morning and it's tough."),
        ("痛い", "いたい", "painful", "昨日転んで膝が痛いです。", "I fell yesterday and my knee hurts."),
        ("腹痛", "ふくつう", "stomachache", "冷たいものを飲みすぎて腹痛になりました。", "I drank too much cold stuff and got a stomachache.")
    ]),
    ("国", "コク", "くに", "country", [
        ("外国人", "がいこくじん", "foreigner", "最近この町に外国人が増えました。", "Recently the number of foreigners in this town has increased."),
        ("国", "くに", "country", "来年自分の国へ帰ります。", "I will return to my country next year."),
        ("国際", "こくさい", "international", "国際交流のイベントに参加しました。", "I participated in an international exchange event.")
    ]),
    ("回", "カイ", "まわ(る)、まわ(す)", "turn, round", [
        ("一回", "いっかい", "once", "一日に一回は外を散歩します。", "I take a walk outside at least once a day."),
        ("回る", "まわる", "to turn; to go around", "地球は太陽の周りを回っています。", "The Earth revolves around the Sun."),
        ("今回", "こんかい", "this time", "今回の旅行はとても楽しかったです。", "This trip was very enjoyable.")
    ]),
    ("困", "コン", "こま(る)", "trouble", [
        ("困難", "こんなん", "difficult", "困難な状況でも諦めません。", "Even in difficult situations, I won't give up."),
        ("困る", "こまる", "to be troubled", "道が分からなくて困っています。", "I am in trouble because I don't know the way."),
        ("困窮", "こんきゅう", "hardship", "困窮している人々を助けたいです。", "I want to help people in hardship.")
    ]),
    ("閉", "ヘイ", "し(まる)、し(める)、と(じる)", "close", [
        ("閉店", "へいてん", "closing a store", "この店は夜9時に閉店します。", "This store closes at 9 p.m."),
        ("閉める", "しめる", "to close (something)", "寒いのでドアを閉めてください。", "It's cold, so please close the door."),
        ("閉じる", "とじる", "to shut; to close (eyes/book)", "目を閉じて深呼吸をしましょう。", "Let's close our eyes and take a deep breath.")
    ]),
    ("遠", "エン", "とお(い)", "far, remote", [
        ("遠足", "えんそく", "a picnic; field trip", "晴れたら公園へ遠足に行きます。", "If it's sunny, we'll go on a field trip to the park."),
        ("遠い", "とおい", "far", "駅はここから少し遠いです。", "The station is a little far from here."),
        ("遠慮", "えんりょ", "hesitation; restraint", "遠慮しないでたくさん食べてください。", "Please don't hold back and eat a lot.")
    ]),
    ("速", "ソク", "はや(い)", "speedy", [
        ("速度", "そくど", "speed", "車の速度を落としてください。", "Please reduce the car's speed."),
        ("速い", "はやい", "fast", "新幹線はとても速いです。", "The bullet train is very fast."),
        ("高速道路", "こうそくどうろ", "expressway", "高速道路を使って大阪へ行きました。", "I went to Osaka using the expressway.")
    ]),
    ("遅", "チ", "おそ(い)、おく(れる)", "slow, late", [
        ("遅刻", "ちこく", "being late", "寝坊して学校に遅刻しました。", "I overslept and was late for school."),
        ("遅い", "おそい", "slow; late", "今日は帰るのが遅くなりました。", "I got home late today."),
        ("遅れる", "おくれる", "to be late; delayed", "雪で電車が10分遅れています。", "The train is delayed by 10 minutes due to snow.")
    ]),
    ("晴", "セイ", "は(れる)、は(れ)", "fine, clear up", [
        ("晴天", "せいてん", "fine weather", "今日は雲一つない晴天です。", "Today is fine weather without a single cloud."),
        ("晴れる", "はれる", "to clear up", "明日は晴れるといいですね。", "I hope it clears up tomorrow."),
        ("晴れ", "はれ", "sunny weather", "天気予報によると明日は晴れです。", "According to the weather forecast, tomorrow will be sunny.")
    ]),
    ("静", "セイ", "しず(か)", "silent, still", [
        ("静止", "せいし", "standing still", "カメラの前で静止してください。", "Please stand still in front of the camera."),
        ("静か", "しずか", "quiet", "図書館の中はとても静かです。", "It is very quiet inside the library."),
        ("静まる", "しずまる", "to calm down", "夜になると町が静まります。", "When night falls, the town becomes quiet.")
    ]),
    ("寺", "ジ", "てら", "temple", [
        ("東大寺", "とうだいじ", "Todaiji Temple", "奈良の東大寺へ観光に行きました。", "I went sightseeing at Todaiji Temple in Nara."),
        ("お寺", "おてら", "temple", "京都には古いお寺がたくさんあります。", "There are many old temples in Kyoto."),
        ("寺院", "じいん", "temples", "歴史ある寺院を見学しました。", "I visited historical temples.")
    ]),
    ("荷", "カ", "に", "load", [
        ("荷物", "にもつ", "luggage", "荷物をロッカーに預けました。", "I left my luggage in a locker."),
        ("重荷", "おもに", "heavy burden", "心の重荷が下りました。", "A heavy burden was lifted from my heart."),
        ("出荷", "しゅっか", "shipment", "新鮮な野菜を朝出荷します。", "Fresh vegetables are shipped in the morning.")
    ]),
    ("友", "ユウ", "とも", "friend", [
        ("友人", "ゆうじん", "a friend", "週末に友人とカフェで会いました。", "I met a friend at a cafe on the weekend."),
        ("友達", "ともだち", "friend", "日本の友達とよく電話で話します。", "I often talk on the phone with my Japanese friend."),
        ("親友", "しんゆう", "best friend", "高校時代からの親友がいます。", "I have a best friend from high school.")
    ]),
    ("父", "フ", "ちち", "father", [
        ("父母", "ふぼ", "parents", "父母に感謝の気持ちを伝えました。", "I expressed my gratitude to my parents."),
        ("父", "ちち", "father (own)", "父は毎朝新聞を読みます。", "My father reads the newspaper every morning."),
        ("お父さん", "おとうさん", "father (polite)", "お父さんのお仕事は何ですか。", "What is your father's job?")
    ]),
    ("母", "ボ", "はは", "mother", [
        ("母国", "ぼこく", "one's motherland", "いつか母国で働きたいです。", "I want to work in my homeland someday."),
        ("母", "はは", "mother (own)", "母は料理がとても上手です。", "My mother is very good at cooking."),
        ("お母さん", "おかあさん", "mother (polite)", "お母さんによろしくお伝えください。", "Please give my regards to your mother.")
    ]),
    ("夫", "フ、フウ", "おっと", "husband", [
        ("夫人", "ふじん", "Mrs., madam", "社長夫人もパーティーに出席しました。", "The president's wife also attended the party."),
        ("夫", "おっと", "husband", "夫と一緒に夕食を作りました。", "I made dinner together with my husband."),
        ("丈夫", "じょうぶ", "strong; sturdy", "この靴はとても丈夫で長持ちします。", "These shoes are very sturdy and long-lasting.")
    ]),
    ("妻", "サイ", "つま", "wife", [
        ("夫妻", "ふさい", "husband and wife", "田中夫妻を夕食に招きました。", "We invited Mr. and Mrs. Tanaka to dinner."),
        ("妻", "つま", "wife", "妻はピアノの先生をしています。", "My wife is a piano teacher."),
        ("夫婦", "ふうふ", "married couple", "仲の良い夫婦ですね。", "They are a happy married couple.")
    ]),
    ("彼", "ヒ", "かれ、かの-", "he", [
        ("彼女", "かのじょ", "she, girlfriend", "彼女は英語とフランス語が話せます。", "She can speak English and French."),
        ("彼", "かれ", "he; boyfriend", "彼はとても親切な人です。", "He is a very kind person."),
        ("彼ら", "かれら", "they", "彼らは同じクラスの学生です。", "They are students in the same class.")
    ]),
    ("奥", "オウ", "おく", "deep, inside, interior", [
        ("奥さん", "おくさん", "someone's wife", "佐藤さんの奥さんはとても優しいです。", "Mr. Sato's wife is very kind."),
        ("奥", "おく", "inner part; back", "部屋の奥に本棚があります。", "There is a bookshelf at the back of the room."),
        ("奥深い", "おくぶかい", "profound; deep", "日本の茶道はとても奥深いです。", "Japanese tea ceremony is very profound.")
    ]),
    ("気", "キ", "", "spirit, mind, air, atmosphere", [
        ("天気", "てんき", "weather", "今日はいい天気ですね。", "Today is nice weather, isn't it?"),
        ("元気", "げんき", "healthy; energetic", "いつも元気でいてください。", "Please always stay healthy."),
        ("気持ち", "きもち", "feeling", "新しい朝は気持ちがいいです。", "A new morning feels refreshing.")
    ]),
    ("名", "メイ、ミョウ", "な", "name, famous, members", [
        ("名前", "なまえ", "a name", "お名前は何ですか。", "What is your name?"),
        ("有名", "ゆうめい", "famous", "ここは有名な観光地です。", "This is a famous tourist spot."),
        ("名刺", "めいし", "business card", "会議の前に名刺を交換しました。", "We exchanged business cards before the meeting.")
    ]),
    ("便", "ベン、ビン", "たよ(り)", "current, traffic, convenience", [
        ("便利", "べんり", "convenient", "駅の近くに住むととても便利です。", "Living near the station is very convenient."),
        ("不便", "ふべん", "inconvenient", "バスが一時間に一本しかなくて不便です。", "It's inconvenient because the bus only comes once an hour."),
        ("郵便局", "ゆうびんきょく", "post office", "郵便局で荷物を送りました。", "I sent a package at the post office.")
    ]),
    ("利", "リ", "き(く)", "profit, proficient", [
        ("利用", "りよう", "use", "毎日電車を利用しています。", "I use the train every day."),
        ("便利", "べんり", "convenient", "スマホはとても便利な道具です。", "A smartphone is a very convenient tool."),
        ("有利", "ゆうり", "advantageous", "英語ができると就職に有利です。", "Being able to speak English is advantageous for getting a job.")
    ]),
    ("若", "ジャク", "わか(い)", "young", [
        ("若者", "わかもの", "young person", "若者の間でこの服が流行っています。", "These clothes are trendy among young people."),
        ("若い", "わかい", "young", "先生はとても若く見えます。", "The teacher looks very young."),
        ("若干", "じゃっかん", "slightly; somewhat", "予定が若干変更になりました。", "The schedule changed slightly.")
    ]),
    ("忙", "ボウ", "いそが(しい)", "busy", [
        ("多忙", "たぼう", "very busy", "彼は多忙な毎日を送っています。", "He leads a very busy daily life."),
        ("忙しい", "いそがしい", "busy", "今週は仕事がとても忙しいです。", "Work is very busy this week."),
        ("忙しさ", "いそがしさ", "busyness", "忙しさのあまり昼ご飯を忘れました。", "I was so busy that I forgot lunch.")
    ]),
    ("出", "シュツ、シュッ", "で(る)、だ(す)", "come out, go out", [
        ("出口", "でぐち", "exit", "改札を出て右が出口です。", "Go through the ticket gate and the exit is on the right."),
        ("出る", "でる", "to leave; go out", "朝8時に家を出ます。", "I leave home at 8 a.m."),
        ("出す", "だす", "to take out; submit", "来週までにレポートを出してください。", "Please submit the report by next week.")
    ]),
    ("入", "ニュウ", "はい(る)、い(れる)", "enter, put in", [
        ("入学", "にゅうがく", "entering a school", "4月に日本の大学に入学しました。", "I entered a Japanese university in April."),
        ("入る", "はいる", "to enter", "どうぞ中に入ってください。", "Please come inside."),
        ("入れる", "いれる", "to put in", "コーヒーに砂糖を入れますか。", "Do you put sugar in your coffee?")
    ]),
    ("乗", "ジョウ", "の(る)、の(せる)", "ride", [
        ("乗車", "じょうしゃ", "boarding a train", "乗車券を買ってからホームへ行きます。", "I buy a boarding ticket and then go to the platform."),
        ("乗る", "のる", "to ride", "電車に乗って東京へ行きます。", "I ride the train to Tokyo."),
        ("乗り換え", "のりかえ", "transfer (trains)", "新宿駅で山手線に乗り換えます。", "I transfer to the Yamanote Line at Shinjuku Station.")
    ]),
    ("降", "コウ", "お(りる)、ふ(る)、お(ろす)", "descend", [
        ("降りる", "おりる", "to get off", "次の駅で電車を降ります。", "I will get off the train at the next station."),
        ("降る", "ふる", "to fall (rain/snow)", "午後から雨が降るそうです。", "They say it will rain from the afternoon."),
        ("降車", "こうしゃ", "alighting; getting off", "降車口は前の方にあります。", "The exit door is toward the front.")
    ]),
    ("渡", "ト", "わた(る)、わた(す)", "cross", [
        ("渡米", "とべい", "visit to the U.S.A.", "来年研究のために渡米します。", "Next year I will go to the U.S. for research."),
        ("渡る", "わたる", "to cross", "横断歩道を渡って学校へ行きます。", "I cross the crosswalk to go to school."),
        ("渡す", "わたす", "to hand over", "先生に宿題を渡しました。", "I handed my homework to the teacher.")
    ]),
    ("働", "ドウ", "はたら(く)", "work", [
        ("労働", "ろうどう", "labor", "労働時間を短くする工夫をしています。", "They are making efforts to shorten working hours."),
        ("働く", "はたらく", "to work", "将来は日本の会社で働きたいです。", "In the future, I want to work at a Japanese company."),
        ("共働き", "ともばたらき", "dual-income household", "両親は共働きで忙しいです。", "Both of my parents work and are busy.")
    ]),
    ("右", "ウ、ユウ", "みぎ", "right", [
        ("右手", "みぎて", "right hand", "右手でペンを持って書きます。", "I hold the pen and write with my right hand."),
        ("右", "みぎ", "right", "次の角を右に曲がってください。", "Please turn right at the next corner."),
        ("左右", "さゆう", "left and right", "道を渡る前に左右をよく見ましょう。", "Let's look carefully left and right before crossing the street.")
    ]),
    ("左", "サ", "ひだり", "left", [
        ("左手", "ひだりて", "left hand", "左手に時計をしています。", "I wear my watch on my left hand."),
        ("左", "ひだり", "left", "銀行は郵便局の左隣にあります。", "The bank is to the left of the post office."),
        ("左側", "ひだりがわ", "left side", "道路の左側を歩いてください。", "Please walk on the left side of the road.")
    ]),
    ("東", "トウ", "ひがし", "east", [
        ("東口", "ひがしぐち", "east gate", "駅の東口で待ち合わせしましょう。", "Let's meet at the east exit of the station."),
        ("東", "ひがし", "east", "太陽は東から昇ります。", "The sun rises in the east."),
        ("東京", "とうきょう", "Tokyo", "東京にはたくさんの観光地があります。", "There are many sightseeing spots in Tokyo.")
    ]),
    ("西", "セイ、サイ", "にし", "west", [
        ("西口", "にしぐち", "west gate", "西口を出るとすぐにバス停があります。", "There is a bus stop right outside the west exit."),
        ("西", "にし", "west", "太陽は西に沈みます。", "The sun sets in the west."),
        ("関西", "かんさい", "Kansai region", "来月関西地方へ旅行に行きます。", "I will travel to the Kansai region next month.")
    ]),
    ("北", "ホク、ホッ", "きた", "north", [
        ("北海道", "ほっかいどう", "Hokkaido", "冬に北海道でスキーをしました。", "I skied in Hokkaido in winter."),
        ("北", "きた", "north", "北の地方は冬がとても寒いです。", "The northern regions are very cold in winter."),
        ("北口", "きたぐち", "north exit", "北口の近くに本屋があります。", "There is a bookstore near the north exit.")
    ]),
    ("南", "ナン", "みなみ", "south", [
        ("南米", "なんべい", "South America", "いつか南米を旅行してみたいです。", "I want to travel to South America someday."),
        ("南", "みなみ", "south", "この部屋は南向きで暖かいです。", "This room faces south and is warm."),
        ("南口", "みなみぐち", "south exit", "南口から出てください。", "Please exit from the south exit.")
    ]),
    ("外", "ガイ、ゲ", "そと、ほか、はず(す)、はず(れる)", "out, outer, other, foreign", [
        ("外国", "がいこく", "foreign country", "外国の文化を知ることは楽しいです。", "Learning about foreign cultures is fun."),
        ("外", "そと", "outside", "天気がいいので外で遊びましょう。", "The weather is nice, so let's play outside."),
        ("海外", "かいがい", "overseas", "海外で働くのが夢です。", "Working overseas is my dream.")
    ]),
    ("内", "ナイ", "うち", "inner, within, inside", [
        ("国内", "こくない", "domestic", "夏休みは国内旅行をする予定です。", "I plan to travel domestically during summer vacation."),
        ("案内", "あんない", "guidance", "京都の有名な場所を案内しました。", "I guided them around famous places in Kyoto."),
        ("以内", "いない", "within", "駅から歩いて10分以内です。", "It is within a 10-minute walk from the station.")
    ]),
    ("部", "ブ", "", "department, part, section, club", [
        ("部分", "ぶぶん", "a part", "この文章の大切な部分に線を引きました。", "I underlined the important part of this sentence."),
        ("部屋", "へや", "room", "部屋がきれいになりました。", "The room became clean."),
        ("全部", "ぜんぶ", "all", "宿題は全部終わりました。", "All the homework is finished.")
    ]),
    ("鉄", "テツ", "", "iron", [
        ("地下鉄", "ちかてつ", "subway", "東京は地下鉄がとても便利です。", "The subway in Tokyo is very convenient."),
        ("鉄道", "てつどう", "railroad", "日本の鉄道は時間に正確です。", "Japanese railroads are punctual."),
        ("鉄", "てつ", "iron", "この橋は鉄で作られています。", "This bridge is made of iron.")
    ]),
    ("園", "エン", "その", "garden", [
        ("公園", "こうえん", "park", "日曜日に公園でピクニックをしました。", "I had a picnic in the park on Sunday."),
        ("動物園", "どうぶつえん", "zoo", "子供と動物園に行ってパンダを見ました。", "I went to the zoo with my child and saw pandas."),
        ("幼稚園", "ようちえん", "kindergarten", "弟は毎朝幼稚園に通っています。", "My younger brother attends kindergarten every morning.")
    ]),
    ("所", "ショ、ジョ", "ところ", "place, that which", [
        ("住所", "じゅうしょ", "address", "新しい住所を教えてください。", "Please tell me your new address."),
        ("場所", "ばしょ", "place", "静かな場所で勉強したいです。", "I want to study in a quiet place."),
        ("台所", "だいどころ", "kitchen", "台所からいい匂いがします。", "There is a nice smell coming from the kitchen.")
    ]),
    ("番", "バン", "", "number, order", [
        ("番号", "ばんごう", "number", "電話番号を教えてもらえますか。", "Could you tell me your phone number?"),
        ("一番", "いちばん", "number one; best", "クラスで一番背が高いです。", "I am the tallest in the class."),
        ("交番", "こうばん", "police box", "交番で道案内をしてもらいました。", "I got directions at the police box.")
    ]),
    ("号", "ゴウ", "", "call, naming, order", [
        ("信号", "しんごう", "traffic light", "赤信号では必ず止まりましょう。", "Always stop at a red traffic light."),
        ("番号", "ばんごう", "number", "座席番号を確認してください。", "Please check your seat number."),
        ("号車", "ごうしゃ", "train car number", "3号車に乗ってください。", "Please board car number 3.")
    ]),
    ("市", "シ", "いち", "city, market", [
        ("市民", "しみん", "citizen", "市民の意見を集めています。", "We are gathering citizens' opinions."),
        ("市役所", "しやくしょ", "city hall", "市役所へ書類を出しに行きました。", "I went to city hall to submit documents."),
        ("市場", "いちば", "market", "朝早く魚市場に行きました。", "I went to the fish market early in the morning.")
    ]),
    ("村", "ソン", "むら", "village", [
        ("村", "むら", "a village", "山の中に小さな村があります。", "There is a small village in the mountains."),
        ("村長", "そんちょう", "village mayor", "村長さんが挨拶をしました。", "The village mayor gave a greeting."),
        ("農村", "のうそん", "farming village", "静かな農村で過ごしたいです。", "I want to spend time in a quiet farming village.")
    ]),
    ("区", "ク", "", "division, section, ward", [
        ("区役所", "くやくしょ", "ward office", "引越しの手続きで区役所へ行きました。", "I went to the ward office for moving procedures."),
        ("区別", "くべつ", "distinction", "二つの言葉の使い方を区別しましょう。", "Let's distinguish how to use the two words."),
        ("地区", "ちく", "district", "この地区はとても安全です。", "This district is very safe.")
    ]),
    ("都", "ト", "みやこ", "capital, big city, Tokyo", [
        ("東京都", "とうきょうと", "Tokyo metropolis", "東京都にはたくさんの人が住んでいます。", "Many people live in Tokyo Metropolis."),
        ("都合", "つごう", "convenience; schedule", "今週の土曜日は都合が悪いです。", "This Saturday is not convenient for me."),
        ("都市", "とし", "city", "大きな都市には高いビルが多いです。", "Big cities have many tall buildings.")
    ]),
    ("府", "フ", "", "administrative prefecture", [
        ("大阪府", "おおさかふ", "Osaka Prefecture", "来月、大阪府へ出張に行きます。", "Next month I will go on a business trip to Osaka Prefecture."),
        ("京都府", "きょうとふ", "Kyoto Prefecture", "京都府は歴史的な建物が多いです。", "Kyoto Prefecture has many historical buildings."),
        ("政府", "せいふ", "government", "政府が新しい法律を作りました。", "The government created a new law.")
    ]),
    ("県", "ケン", "", "prefecture", [
        ("県庁", "けんちょう", "prefectural office", "県庁の前をバスが通ります。", "A bus passes in front of the prefectural office."),
        ("沖縄県", "おきなわけん", "Okinawa Prefecture", "沖縄県の海はとてもきれいです。", "The sea in Okinawa Prefecture is very beautiful."),
        ("県内", "けんない", "within the prefecture", "県内の観光地を旅行しました。", "I traveled to tourist spots within the prefecture.")
    ]),
    ("島", "トウ", "しま", "island", [
        ("半島", "はんとう", "peninsula", "週末に伊豆半島へドライブに行きました。", "I went for a drive to the Izu Peninsula on the weekend."),
        ("島", "しま", "island", "船に乗って小さな島へ渡りました。", "I took a boat to a small island."),
        ("島国", "しまぐに", "island country", "日本は海に囲まれた島国です。", "Japan is an island nation surrounded by the sea.")
    ]),
    ("様", "ヨウ", "さま", "appearance, Mr./Mrs./Miss", [
        ("様子", "ようす", "appearance", "友達の様子が少し変でした。", "My friend seemed a little unusual."),
        ("お客様", "おきゃくさま", "customer; guest", "お客様をご案内いたします。", "I will guide the guest."),
        ("様々", "さまざま", "various", "日本には様々な文化があります。", "Japan has various cultures.")
    ]),
    ("練", "レン", "ね(る)", "knead", [
        ("練習", "れんしゅう", "practice", "毎日ピアノの練習をしています。", "I practice the piano every day."),
        ("訓練", "くんれん", "training; drill", "学校で地震の避難訓練をしました。", "We did an earthquake evacuation drill at school."),
        ("練る", "ねる", "to knead; to refine", "新しい計画をよく練りました。", "I carefully refined the new plan.")
    ]),
    ("留", "リュウ", "と(まる)、と(める)", "stay, detain", [
        ("留学", "りゅうがく", "study abroad", "来年、日本へ留学する予定です。", "I plan to study abroad in Japan next year."),
        ("留学生", "りゅうがくせい", "exchange student", "クラスにたくさんの留学生がいます。", "There are many exchange students in the class."),
        ("留守", "るす", "absence from home", "昨日は留守にしていてすみませんでした。", "Sorry for being away from home yesterday.")
    ]),
    ("宿", "シュク", "やど", "lodging, dwelling", [
        ("宿題", "しゅくだい", "homework", "今日の宿題は漢字の練習です。", "Today's homework is kanji practice."),
        ("宿泊", "しゅくはく", "lodging; staying", "京都のホテルに宿泊しました。", "I stayed at a hotel in Kyoto."),
        ("宿", "やど", "inn; lodging", "温泉の宿を予約しました。", "I reserved a hot spring inn.")
    ]),
    ("政", "セイ", "", "administration", [
        ("政治", "せいじ", "politics", "ニュースで日本の政治について見ました。", "I watched news about Japanese politics."),
        ("政府", "せいふ", "government", "政府の発表を聞きました。", "I heard the government's announcement."),
        ("行政", "ぎょうせい", "administration", "行政のサービスが便利になりました。", "Administrative services have become convenient.")
    ]),
    ("治", "ジ、チ", "おさ(まる)、おさ(める)、なお(る)、なお(す)", "govern", [
        ("明治", "めいじ", "Meiji era", "明治時代の建物を保存しています。", "Buildings from the Meiji era are preserved."),
        ("治る", "なおる", "to heal; be cured", "風邪がやっと治りました。", "My cold finally got better."),
        ("政治", "せいじ", "politics", "政治に関心を持っています。", "I am interested in politics.")
    ]),
    ("経", "ケイ", "へ(る)", "control, pass through", [
        ("経済", "けいざい", "economy", "大学で経済学を専攻しています。", "I major in economics at university."),
        ("経験", "けいけん", "experience", "アルバイトの経験が役に立ちました。", "My part-time job experience was useful."),
        ("経つ", "たつ", "to pass (time)", "日本に来てからもう一年が経ちました。", "One year has already passed since I came to Japan.")
    ]),
    ("済", "サイ、ザイ", "す(む)、す(ます)", "finish, save", [
        ("済む", "すむ", "to finish", "仕事が済んだら買い物に行きます。", "When work is finished, I will go shopping."),
        ("経済", "けいざい", "economy", "世界の経済について勉強しています。", "I am studying about the world economy."),
        ("返済", "へんさい", "repayment", "借りたお金を全部返済しました。", "I repaid all the money I borrowed.")
    ]),
    ("歴", "レキ", "", "career", [
        ("歴史", "れきし", "history", "日本の歴史の本を読むのが好きです。", "I like reading books on Japanese history."),
        ("履歴書", "りれきしょ", "resume; CV", "アルバイトのために履歴書を書きました。", "I wrote a resume for a part-time job."),
        ("学歴", "がくれき", "academic background", "学歴より実力が大切だと思います。", "I think actual ability is more important than academic background.")
    ]),
    ("史", "シ", "", "history", [
        ("日本史", "にほんし", "Japanese history", "高校で日本史を勉強しました。", "I studied Japanese history in high school."),
        ("世界史", "せかいし", "world history", "世界史のテストで良い点を取りました。", "I got a good score on the world history test."),
        ("歴史", "れきし", "history", "この町には長い歴史があります。", "This town has a long history.")
    ]),
    ("育", "イク", "そだ(つ)、そだ(てる)", "breed, raise", [
        ("教育", "きょういく", "education", "子供の教育はとても重要です。", "Children's education is very important."),
        ("育てる", "そだてる", "to raise", "ベランダでトマトを育てています。", "I am growing tomatoes on the balcony."),
        ("体育", "たいいく", "physical education", "体育の授業が一番好きです。", "I like PE class the most.")
    ]),
    ("化", "カ", "ば(ける)", "change, -ization", [
        ("文化", "ぶんか", "culture", "いろいろな国の文化を学ぶのは楽しいです。", "Learning about cultures of different countries is fun."),
        ("化学", "かがく", "chemistry", "実験をしながら化学を勉強しています。", "I study chemistry while doing experiments."),
        ("変化", "へんか", "change", "季節の変化を感じます。", "I feel the change of seasons.")
    ]),
    ("科", "カ", "", "branch, division", [
        ("科学", "かがく", "science", "科学技術は毎日進歩しています。", "Science and technology advance every day."),
        ("教科書", "きょうかしょ", "textbook", "新しい教科書を買いました。", "I bought a new textbook."),
        ("内科", "ないか", "internal medicine", "お腹が痛いので内科に行きました。", "My stomach hurt, so I went to internal medicine.")
    ]),
    ("数", "スウ", "かず、かぞ(える)", "number, some, several", [
        ("数学", "すうがく", "mathematics", "私は数学があまり得意ではありません。", "I am not very good at mathematics."),
        ("数える", "かぞえる", "to count", "1から100まで日本語で数えました。", "I counted from 1 to 100 in Japanese."),
        ("人数", "にんずう", "number of people", "参加者の人数を数えています。", "I am counting the number of participants.")
    ])
]

assert len(KANJI_252) == 252, f"Expected 252 kanji, got {len(KANJI_252)}"
chars = [x[0] for x in KANJI_252]
assert len(set(chars)) == 252, f"Duplicate kanji found! Unique: {len(set(chars))}"

def patch():
    with open("seed_data.py", "r", encoding="utf-8") as f:
        content = f.read()

    lines = ['    "N4": [']
    for i, (ch, ony, kun, mean, comps) in enumerate(KANJI_252):
        lines.append("        {")
        lines.append(f'            "character": {json.dumps(ch, ensure_ascii=False)},')
        lines.append(f'            "onyomi": {json.dumps(ony, ensure_ascii=False)},')
        lines.append(f'            "kunyomi": {json.dumps(kun, ensure_ascii=False)},')
        lines.append(f'            "meaning": {json.dumps(mean, ensure_ascii=False)},')
        lines.append('            "compounds": [')
        for j, (w, r, m, s, se) in enumerate(comps):
            lines.append("                {")
            lines.append(f'                    "word": {json.dumps(w, ensure_ascii=False)},')
            lines.append(f'                    "reading": {json.dumps(r, ensure_ascii=False)},')
            lines.append(f'                    "meaning": {json.dumps(m, ensure_ascii=False)},')
            lines.append(f'                    "sentence": {json.dumps(s, ensure_ascii=False)},')
            lines.append(f'                    "sentence_en": {json.dumps(se, ensure_ascii=False)}')
            lines.append("                }," if j < len(comps) - 1 else "                }")
        lines.append("            ]")
        lines.append("        }," if i < len(KANJI_252) - 1 else "        }")
    lines.append("    ],")

    new_block = "\n".join(lines)

    kanji_pos = content.index("SEED_KANJI")
    n4_start = content.index('    "N4": [', kanji_pos)
    n3_start = content.index('    "N3": [', n4_start)

    new_content = content[:n4_start] + new_block + "\n" + content[n3_start:]
    with open("seed_data.py", "w", encoding="utf-8") as f:
        f.write(new_content)

    print(f"Successfully patched seed_data.py with {len(KANJI_252)} unique N4 kanji!")

if __name__ == "__main__":
    patch()
