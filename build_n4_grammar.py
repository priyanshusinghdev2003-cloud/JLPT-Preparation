"""
Patches seed_data.py with all N4 grammar points (Lessons 26-50 from Syllabus).
Each entry includes title, structure (formula/how to use), meaning, and 2-3 example sentences.
"""
import json

N4_GRAMMAR = [
    {
        "title": "〜たことがある",
        "structure": "Verb [た-form (past)] + ことがある",
        "meaning": "Have the experience of doing...",
        "sentences": [
            {"japanese": "富士山に登ったことがありますか。", "reading": "ふじさんに のぼったことが ありますか。", "english": "Have you ever climbed Mt. Fuji?"},
            {"japanese": "日本のアニメを字幕なしで見たことがあります。", "reading": "にほんの アニメを じまくなしで みたことが あります。", "english": "I have watched Japanese anime without subtitles."},
            {"japanese": "一度も寿司を食べたことがありません。", "reading": "いちども すしを たべたことが ありません。", "english": "I have never eaten sushi even once."}
        ]
    },
    {
        "title": "〜なければならない",
        "structure": "Verb [ない-stem] + なければならない / なければいけません",
        "meaning": "Must do / Have to do (obligation)",
        "sentences": [
            {"japanese": "明日までに宿題を出さなければなりません。", "reading": "あしたまでに しゅくだいを ださなければなりません。", "english": "I must submit my homework by tomorrow."},
            {"japanese": "薬を食後に飲まなければなりません。", "reading": "くすりを しょくごに のまなければなりません。", "english": "You must take the medicine after meals."}
        ]
    },
    # Lesson 26
    {
        "title": "〜んです／〜のです",
        "structure": "Plain form (Verb/い-Adj + んです, な-Adj/Noun + なんです)",
        "meaning": "Explanatory tone: giving a reason, background, or emphasizing an explanation",
        "sentences": [
            {"japanese": "昨日、熱があって会社を休んだんです。", "reading": "きのう、ねつが あって かいしゃを やすんだんです。", "english": "I took a day off work yesterday because I had a fever."},
            {"japanese": "日本語の勉強はとても面白いんです。", "reading": "にほんごの べんきょうは とても おもしろいんです。", "english": "Studying Japanese is very interesting (you see)."}
        ]
    },
    {
        "title": "〜んですか",
        "structure": "Plain form (Verb/い-Adj + んですか, な-Adj/Noun + んですか)",
        "meaning": "Asking for an explanation or confirming what you see/hear",
        "sentences": [
            {"japanese": "どうして遅刻したんですか。", "reading": "どうして ちこくしたんですか。", "english": "Why were you late?"},
            {"japanese": "日本へ旅行に行くんですか。", "reading": "にほんへ りょこうに いくんですか。", "english": "Are you going on a trip to Japan?"}
        ]
    },
    {
        "title": "〜んですが",
        "structure": "Plain form + んですが + [Request / Question]",
        "meaning": "Softly introducing a situation before making a request or asking a question",
        "sentences": [
            {"japanese": "駅へ行きたいんですが、道を教えていただけませんか。", "reading": "えきへ いきたいんですが、みちを おしえて いただけませんか。", "english": "I'd like to go to the station; could you tell me the way?"},
            {"japanese": "すみません、ちょっと聞きたいことがあるんですが。", "reading": "すみません、ちょっと ききたいことが あるんですが。", "english": "Excuse me, I have something I'd like to ask."}
        ]
    },
    {
        "title": "〜ていただけませんか",
        "structure": "Verb [て-form] + いただけませんか",
        "meaning": "Polite request: Could you please do... for me?",
        "sentences": [
            {"japanese": "この漢字の読み方を教えていただけませんか。", "reading": "この かんじの よみかたを おしえて いただけませんか。", "english": "Could you please teach me how to read this kanji?"},
            {"japanese": "もう少しゆっくり話していただけませんか。", "reading": "もうすこし ゆっくり はなして いただけませんか。", "english": "Could you please speak a little more slowly?"}
        ]
    },
    {
        "title": "〜ましょうか",
        "structure": "Verb [ます-stem] + ましょうか",
        "meaning": "Offering help or making a suggestion: Shall I...? / Shall we...?",
        "sentences": [
            {"japanese": "荷物を持ちましょうか。", "reading": "にもつを もちましょうか。", "english": "Shall I carry your luggage?"},
            {"japanese": "窓を開けましょうか。", "reading": "まどを あけましょうか。", "english": "Shall I open the window?"}
        ]
    },
    # Lesson 27
    {
        "title": "〜しか 〜ません",
        "structure": "Noun / Counter + しか + Verb [Negative]",
        "meaning": "Only / nothing but (emphasizes that the amount is small/insufficient)",
        "sentences": [
            {"japanese": "財布に500円しかありません。", "reading": "さいふに ごひゃくえんしか ありません。", "english": "I only have 500 yen in my wallet."},
            {"japanese": "ひらがなしか読めません。", "reading": "ひらがなしか よめません。", "english": "I can only read hiragana."}
        ]
    },
    {
        "title": "〜だけ",
        "structure": "Noun / Verb [Plain] / Adj + だけ",
        "meaning": "Only / just (neutral statement of quantity or limit)",
        "sentences": [
            {"japanese": "日曜日に1時間だけ勉強します。", "reading": "にちようびに いちじかんだけ べんきょうします。", "english": "I study for just one hour on Sundays."},
            {"japanese": "私だけがそのニュースを知っていました。", "reading": "わたしだけが その ニュースを しっていました。", "english": "Only I knew that news."}
        ]
    },
    {
        "title": "〜ばかり",
        "structure": "Noun + ばかり / Verb [て-form] + ばかりいる",
        "meaning": "Nothing but / only / always doing X",
        "sentences": [
            {"japanese": "弟は毎日ゲームばかりしています。", "reading": "おとうとは まいにち ゲームばかり しています。", "english": "My younger brother does nothing but play games every day."},
            {"japanese": "甘いものばかり食べないでください。", "reading": "あまいものばかり たべないで ください。", "english": "Please don't eat only sweet things."}
        ]
    },
    {
        "title": "〜のに（purpose / place use）",
        "structure": "Verb [Dictionary form] + のに + [Adj / Verb (使う・かかる・便利だ)]",
        "meaning": "For / in order to / used for (purpose or requirement)",
        "sentences": [
            {"japanese": "このはさみは花を切るのに使います。", "reading": "この はさみは はなを きるのに つかいます。", "english": "These scissors are used for cutting flowers."},
            {"japanese": "駅へ行くのに10分かかります。", "reading": "えきへ いくのに じゅっぷん かかります。", "english": "It takes 10 minutes to get to the station."}
        ]
    },
    {
        "title": "〜で（limit）",
        "structure": "Time / Money / Quantity + で",
        "meaning": "Limit of time, price, or amount: within / for [amount]",
        "sentences": [
            {"japanese": "この仕事は3日で終わります。", "reading": "この しごとは みっかで おわります。", "english": "This work will finish in 3 days."},
            {"japanese": "駅まで歩いて10分で行けます。", "reading": "えきまで あるいて じゅっぷんで いけます。", "english": "You can get to the station in 10 minutes on foot."}
        ]
    },
    # Lesson 28
    {
        "title": "〜ながら〜ます",
        "structure": "Verb 1 [ます-stem] + ながら + Verb 2",
        "meaning": "Doing two actions at the same time: while doing Verb 1, do Verb 2",
        "sentences": [
            {"japanese": "音楽を聴きながら勉強します。", "reading": "おんがくを ききながら べんきょうします。", "english": "I study while listening to music."},
            {"japanese": "コーヒーを飲みながら新聞を読みました。", "reading": "コーヒーを のみながら しんぶんを よみました。", "english": "I read the newspaper while drinking coffee."}
        ]
    },
    {
        "title": "〜し",
        "structure": "Plain form + し、Plain form + し",
        "meaning": "Listing multiple reasons, qualities, or facts: and also / besides",
        "sentences": [
            {"japanese": "この店は安いし、美味しいし、いつも混んでいます。", "reading": "この みせは やすいし、おいしいし、いつも こんでいます。", "english": "This shop is cheap and delicious, so it's always crowded."},
            {"japanese": "今日は雨も降っているし、風も強いです。", "reading": "きょうは あめも ふっているし、かぜも つよいです。", "english": "Today it is raining, and the wind is strong too."}
        ]
    },
    {
        "title": "〜それで（reason）",
        "structure": "[Reason sentence]。それで、[Result sentence]",
        "meaning": "Therefore / so / because of that (natural consequence)",
        "sentences": [
            {"japanese": "電車が止まりました。それで、遅刻しました。", "reading": "でんしゃが とまりました。それで、ちこくしました。", "english": "The train stopped. So I was late."},
            {"japanese": "雨が降っていました。それで、試合は中止になりました。", "reading": "あめが ふっていました。それで、しあいは ちゅうしに なりました。", "english": "It was raining. Therefore, the match was cancelled."}
        ]
    },
    {
        "title": "〜ので",
        "structure": "Plain form (Verb/い-Adj + ので, な-Adj/Noun + なので)",
        "meaning": "Because / since (polite and objective reason)",
        "sentences": [
            {"japanese": "頭が痛いので、早く帰ってもいいですか。", "reading": "あたまが いたいので、はやく かえっても いいですか。", "english": "Since I have a headache, may I go home early?"},
            {"japanese": "明日は試験なので、今夜勉強します。", "reading": "あしたは しけんなので、こんや べんきょうします。", "english": "Because there is an exam tomorrow, I will study tonight."}
        ]
    },
    # Lesson 29
    {
        "title": "〜ています（resultant state）",
        "structure": "Intransitive Verb [て-form] + います",
        "meaning": "Describes the current state resulting from a past change (e.g. broken, open)",
        "sentences": [
            {"japanese": "窓が割れています。", "reading": "まどが われています。", "english": "The window is broken."},
            {"japanese": "電気とエアコンがついています。", "reading": "でんきと エアコンが ついています。", "english": "The light and air conditioner are on."}
        ]
    },
    {
        "title": "〜てしまいました",
        "structure": "Verb [て-form] + しまいました",
        "meaning": "Finished doing completely / accidentally ended up doing (regret)",
        "sentences": [
            {"japanese": "電車に傘を忘れてしまいました。", "reading": "でんしゃに かさを わすれてしまいました。", "english": "I accidentally left my umbrella on the train."},
            {"japanese": "宿題を全部やってしまいました。", "reading": "しゅくだいを ぜんぶ やってしまいました。", "english": "I finished doing all my homework."}
        ]
    },
    {
        "title": "〜てしまいます",
        "structure": "Verb [て-form] + しまいます",
        "meaning": "Will completely finish / will end up doing",
        "sentences": [
            {"japanese": "今日中にこの本を読んでしまいます。", "reading": "きょうじゅうに この ほんを よんでしまいます。", "english": "I will finish reading this book by the end of today."},
            {"japanese": "早く行かないと、店が閉まってしまいますよ。", "reading": "はやく いかないと、みせが しまってしまいますよ。", "english": "If we don't go soon, the shop will close!"}
        ]
    },
    {
        "title": "〜ちゃいました／〜じゃいました",
        "structure": "Verb [て-form without て/で] + ちゃいました / じゃいました",
        "meaning": "Casual spoken contraction of 〜てしまいました (ended up doing)",
        "sentences": [
            {"japanese": "ケーキを全部食べちゃいました。", "reading": "ケーキを ぜんぶ たべちゃいました。", "english": "I ended up eating the whole cake."},
            {"japanese": "大切なメールを消しちゃいました。", "reading": "たいせつな メールを けしちゃいました。", "english": "I accidentally deleted an important email."}
        ]
    },
    # Lesson 30
    {
        "title": "〜てあります",
        "structure": "Transitive Verb [て-form] + あります (Object + が + Verb-てあります)",
        "meaning": "Something has been done intentionally and remains in that state",
        "sentences": [
            {"japanese": "テーブルの上に花が飾ってあります。", "reading": "テーブルの うえに はなが かざってあります。", "english": "Flowers have been arranged on the table."},
            {"japanese": "壁にカレンダーが掛けてあります。", "reading": "かべに カレンダーが かけてあります。", "english": "A calendar is hung on the wall."}
        ]
    },
    {
        "title": "〜ておきます",
        "structure": "Verb [て-form] + おきます",
        "meaning": "To do something in advance / as preparation / leave in a state",
        "sentences": [
            {"japanese": "旅行の前にホテルを予約しておきます。", "reading": "りょこうの まえに ホテルを よやくしておきます。", "english": "I will book the hotel in advance before the trip."},
            {"japanese": "次の授業のために予習しておきます。", "reading": "つぎの じゅぎょうの ために よしゅうしておきます。", "english": "I will prepare in advance for the next class."}
        ]
    },
    {
        "title": "〜ておいてください",
        "structure": "Verb [て-form] + おいてください",
        "meaning": "Please do X in advance / please leave X as it is",
        "sentences": [
            {"japanese": "会議の前に資料をコピーしておいてください。", "reading": "かいぎの まえに しりょうを コピーしておいてください。", "english": "Please copy the materials before the meeting."},
            {"japanese": "掃除をするので、窓を開けておいてください。", "reading": "そうじを するので、まどを あけておいてください。", "english": "Please leave the window open because I'm cleaning."}
        ]
    },
    {
        "title": "〜ておきました",
        "structure": "Verb [て-form] + おきました",
        "meaning": "Did something in advance / prepared beforehand",
        "sentences": [
            {"japanese": "お客さんが来るので、部屋を片付けておきました。", "reading": "おきゃくさんが くるので、へやを かたづけておきました。", "english": "Since guests are coming, I tidied up the room beforehand."},
            {"japanese": "切符をもう買っておきました。", "reading": "きっぷを もう かっておきました。", "english": "I already bought the tickets in advance."}
        ]
    },
    # Lesson 31
    {
        "title": "Volitional form 〜よう",
        "structure": "Gr1: u→ou (行こう) | Gr2: ru→you (食べよう) | Gr3: する→しよう, 来る→こよう",
        "meaning": "Casual suggestion ('Let's...') or expressing immediate intention ('I'll...')",
        "sentences": [
            {"japanese": "今週末、一緒に映画を見よう。", "reading": "こんしゅうまつ、いっしょに えいがを みよう。", "english": "Let's watch a movie together this weekend."},
            {"japanese": "少し休憩しようか。", "reading": "すこし きゅうけい しようか。", "english": "Shall we take a short break?"}
        ]
    },
    {
        "title": "〜ようと思っています",
        "structure": "Verb [Volitional form] + と思っています",
        "meaning": "I am thinking of doing... / I have been planning to...",
        "sentences": [
            {"japanese": "来年、日本へ留学しようと思っています。", "reading": "らいねん、にほんへ りゅうがくしようと おもっています。", "english": "I am thinking of studying abroad in Japan next year."},
            {"japanese": "夏休みに車の免許を取ろうと思っています。", "reading": "なつやすみに くるまの めんきょを とろうと おもっています。", "english": "I'm thinking of getting a driver's license during summer break."}
        ]
    },
    {
        "title": "〜つもりです",
        "structure": "Verb [Dictionary / ない-form] + つもりです",
        "meaning": "Intend to / plan to (stronger personal intention)",
        "sentences": [
            {"japanese": "大学を卒業したら、日本で働くつもりです。", "reading": "だいがくを そつぎょうしたら、にほんで はたらく つもりです。", "english": "After graduating from university, I intend to work in Japan."},
            {"japanese": "今日はどこへも行かないつもりです。", "reading": "きょうは どこへも いかない つもりです。", "english": "I don't intend to go anywhere today."}
        ]
    },
    {
        "title": "〜予定です",
        "structure": "Verb [Dictionary form] / Noun + の + 予定です",
        "meaning": "It is scheduled / planned to... (set plan or timetable)",
        "sentences": [
            {"japanese": "来週の月曜日に出張する予定です。", "reading": "らいしゅうの げつようびに しゅっちょうする よていです。", "english": "I am scheduled to go on a business trip next Monday."},
            {"japanese": "飛行機は午後3時に到着の予定です。", "reading": "ひこうきは ごご さんじに とうちゃくの よていです。", "english": "The airplane is scheduled to arrive at 3 p.m."}
        ]
    },
    {
        "title": "〜ことにします",
        "structure": "Verb [Dictionary / ない-form] + ことにします",
        "meaning": "I decide to... (making a decision now)",
        "sentences": [
            {"japanese": "明日から毎日運動することにします。", "reading": "あしたから まいにち うんどうする ことにします。", "english": "I've decided to exercise every day starting tomorrow."},
            {"japanese": "健康のためにお酒を飲まないことにします。", "reading": "けんこうの ために おさけを のまない ことにします。", "english": "I'll decide not to drink alcohol for my health."}
        ]
    },
    {
        "title": "〜ことにしました",
        "structure": "Verb [Dictionary / ない-form] + ことにしました",
        "meaning": "I have decided to... (decision already made)",
        "sentences": [
            {"japanese": "日本の会社に就職することにしました。", "reading": "にほんの かいしゃに しゅうしょくする ことにしました。", "english": "I decided to get a job at a Japanese company."},
            {"japanese": "来月、大阪へ引っ越すことにしました。", "reading": "らいげつ、おおさかへ ひっこす ことにしました。", "english": "I decided to move to Osaka next month."}
        ]
    },
    # Lesson 32
    {
        "title": "〜ほうがいいです",
        "structure": "Verb [た-form] + ほうがいいです",
        "meaning": "It is better to... / You should... (giving advice)",
        "sentences": [
            {"japanese": "熱があるなら、早く寝たほうがいいですよ。", "reading": "ねつが あるなら、はやく ねたほうが いいですよ。", "english": "If you have a fever, you should go to sleep early."},
            {"japanese": "毎日少しずつ漢字を覚えたほうがいいです。", "reading": "まいにち すこしずつ かんじを おぼえたほうが いいです。", "english": "It is better to memorize kanji little by little every day."}
        ]
    },
    {
        "title": "〜ないほうがいいです",
        "structure": "Verb [ない-form] + ほうがいいです",
        "meaning": "It is better not to... / You shouldn't...",
        "sentences": [
            {"japanese": "夜遅くに重いものを食べないほうがいいです。", "reading": "よる おそくに おもいものを たべないほうが いいです。", "english": "It's better not to eat heavy food late at night."},
            {"japanese": "無理をしないほうがいいですよ。", "reading": "むりを しないほうが いいですよ。", "english": "You shouldn't overdo it."}
        ]
    },
    {
        "title": "〜でしょう",
        "structure": "Plain form (Verb / い-Adj / な-Adj / Noun) + でしょう",
        "meaning": "Probably / I suppose / Right? (supposition or seeking agreement)",
        "sentences": [
            {"japanese": "明日はたぶん雨が降るでしょう。", "reading": "あしたは たぶん あめが ふるでしょう。", "english": "It will probably rain tomorrow."},
            {"japanese": "北海道の冬はとても寒いでしょう。", "reading": "ほっかいどうの ふゆは とても さむいでしょう。", "english": "Winter in Hokkaido must be very cold, right?"}
        ]
    },
    {
        "title": "〜かもしれません",
        "structure": "Plain form (Verb / い-Adj / な-Adj / Noun) + かもしれません",
        "meaning": "Might / maybe / perhaps (uncertainty, ~50% chance)",
        "sentences": [
            {"japanese": "午後は雪が降るかもしれません。", "reading": "ごごは ゆきが ふるかもしれません。", "english": "It might snow in the afternoon."},
            {"japanese": "彼は道に迷ったのかもしれません。", "reading": "かれは みちに まよったのかもしれません。", "english": "Maybe he got lost."}
        ]
    },
    # Lesson 33
    {
        "title": "Passive form 〜られます",
        "structure": "Gr1: a-stem + れる | Gr2: stem + られる | Gr3: する→される, 来る→こられる",
        "meaning": "Passive voice: to be [verb]-ed",
        "sentences": [
            {"japanese": "先生に褒められました。", "reading": "せんせいに ほめられました。", "english": "I was praised by the teacher."},
            {"japanese": "この本は世界中の人に読まれています。", "reading": "この ほんは せかいじゅうの ひとに よまれています。", "english": "This book is read by people all over the world."}
        ]
    },
    {
        "title": "〜に 〜られます",
        "structure": "Person/Agent + に + Verb [Passive]",
        "meaning": "Done by someone (passive action performed by agent に)",
        "sentences": [
            {"japanese": "部長に仕事を頼まれました。", "reading": "ぶちょうに しごとを たのまれました。", "english": "I was asked to do a job by the manager."},
            {"japanese": "兄にパソコンを壊されました。", "reading": "あにに パソコンを こわされました。", "english": "My older brother broke my computer (to my annoyance)."}
        ]
    },
    {
        "title": "〜によって〜られます",
        "structure": "Person/Creator + によって + Verb [Passive]",
        "meaning": "Created / discovered / invented / written by (formal passive agent)",
        "sentences": [
            {"japanese": "電話はベルによって発明されました。", "reading": "でんわは ベルによって はつめいされました。", "english": "The telephone was invented by Bell."},
            {"japanese": "この小説は有名な作家によって書かれました。", "reading": "この しょうせつは ゆうめいな さっかによって かかれました。", "english": "This novel was written by a famous author."}
        ]
    },
    # Lesson 34
    {
        "title": "〜とおりに",
        "structure": "Verb [Dictionary/た-form] + とおりに / Noun + のとおりに",
        "meaning": "In the same way as / just as / following instructions",
        "sentences": [
            {"japanese": "私がやる通りにやってみてください。", "reading": "わたしが やる とおりに やってみてください。", "english": "Please try doing it just as I do."},
            {"japanese": "説明書の通りに組み立てました。", "reading": "せつめいしょの とおりに くみたてました。", "english": "I assembled it according to the manual."}
        ]
    },
    {
        "title": "〜たあとで",
        "structure": "Verb [た-form] + あとで / Noun + のあとで",
        "meaning": "After doing... / after [event]",
        "sentences": [
            {"japanese": "仕事が終わったあとで、飲みに行きませんか。", "reading": "しごとが おわった あとで、のみに いきませんか。", "english": "After work finishes, won't you go for a drink?"},
            {"japanese": "食事のあとで、薬を飲みます。", "reading": "しょくじの あとで、くすりを のみます。", "english": "I take medicine after the meal."}
        ]
    },
    {
        "title": "〜て〜、〜ないで〜",
        "structure": "Verb [て-form] + Verb 2 / Verb [ない-form] + で + Verb 2",
        "meaning": "Doing Verb 2 with / without doing Verb 1",
        "sentences": [
            {"japanese": "醤油をつけて食べます。", "reading": "しょうゆを つけて たべます。", "english": "I eat it with soy sauce."},
            {"japanese": "今日は傘を持たないで出かけました。", "reading": "きょうは かさを もたないで でかけました。", "english": "Today I went out without taking an umbrella."}
        ]
    },
    # Lesson 35
    {
        "title": "Conditional 〜ば",
        "structure": "Gr1: u→e+ば (書けば) | Gr2: ru→れば (食べれば) | Adj: い→ければ, な+なら",
        "meaning": "If / when (general or hypothetical condition)",
        "sentences": [
            {"japanese": "春になれば、桜が咲きます。", "reading": "はるに なれば、さくらが さきます。", "english": "When spring comes, cherry blossoms bloom."},
            {"japanese": "薬を飲めば、すぐ良くなりますよ。", "reading": "くすりを のめば、すぐ よくなりますよ。", "english": "If you take the medicine, you'll get better soon."}
        ]
    },
    {
        "title": "〜ば 〜ほど",
        "structure": "Verb [ば-form] + Verb [Dict] + ほど / い-Adj [ければ] + い-Adj + ほど",
        "meaning": "The more..., the more...",
        "sentences": [
            {"japanese": "日本語は勉強すればするほど面白くなります。", "reading": "にほんごは べんきょうすれば するほど おもしろく なります。", "english": "The more you study Japanese, the more interesting it becomes."},
            {"japanese": "駅に近ければ近いほど家賃が高いです。", "reading": "えきに ちかければ ちかいほど やちんが たかいです。", "english": "The closer it is to the station, the higher the rent."}
        ]
    },
    {
        "title": "〜なら",
        "structure": "Noun / な-Adj + なら / Verb・い-Adj [Plain] + なら",
        "meaning": "If it is / speaking of [topic], then...",
        "sentences": [
            {"japanese": "日本へ行くなら、京都がおすすめです。", "reading": "にほんへ いくなら、きょうとが おすすめです。", "english": "If you're going to Japan, Kyoto is recommended."},
            {"japanese": "週末なら、いつでも空いています。", "reading": "しゅうまつなら、いつでも あいています。", "english": "If it's the weekend, I'm free anytime."}
        ]
    },
    # Lesson 36
    {
        "title": "V1〜ように〜V2",
        "structure": "Verb [Dictionary / ない-form (non-volitional/potential)] + ように + Verb 2",
        "meaning": "So that / in order that (aiming for a state or ability)",
        "sentences": [
            {"japanese": "日本語が話せるように、毎日練習しています。", "reading": "にほんごが はなせるように、まいにち れんしゅうしています。", "english": "I practice every day so that I can speak Japanese."},
            {"japanese": "忘れないように、ノートにメモしました。", "reading": "わすれないように、ノートに メモしました。", "english": "I took notes in my notebook so that I wouldn't forget."}
        ]
    },
    {
        "title": "〜ようになります",
        "structure": "Verb [Dictionary / ない-form] + ようになります",
        "meaning": "Come to be able to / reach the point where (change in ability or habit)",
        "sentences": [
            {"japanese": "やっと漢字が読めるようになりました。", "reading": "やっと かんじが よめるように なりました。", "english": "I finally became able to read kanji."},
            {"japanese": "最近、日本料理が作れるようになりました。", "reading": "さいきん、にほんりょうりが つくれるように なりました。", "english": "Recently I have become able to make Japanese food."}
        ]
    },
    {
        "title": "〜ようにしています",
        "structure": "Verb [Dictionary / ない-form] + ようにしています",
        "meaning": "Try to / make a habit of doing (ongoing personal effort)",
        "sentences": [
            {"japanese": "毎日野菜を食べるようにしています。", "reading": "まいにち やさいを たべるように しています。", "english": "I try to eat vegetables every day."},
            {"japanese": "寝る前にスマホを見ないようにしています。", "reading": "ねるまえに スマホを みないように しています。", "english": "I try not to look at my phone before sleeping."}
        ]
    },
    {
        "title": "〜ようにしてください",
        "structure": "Verb [Dictionary / ない-form] + ようにしてください",
        "meaning": "Please try to / please make sure to...",
        "sentences": [
            {"japanese": "時間に遅れないようにしてください。", "reading": "じかんに おくれないように してください。", "english": "Please make sure not to be late."},
            {"japanese": "毎日日本語を話すようにしてください。", "reading": "まいにち にほんごを はなすように してください。", "english": "Please try to speak Japanese every day."}
        ]
    },
    # Lesson 37
    {
        "title": "〜に 〜を 〜られます (Passive)",
        "structure": "Person + に + [Possession] + を + Verb [Passive]",
        "meaning": "Suffering / possessive passive: someone did something to my [thing]",
        "sentences": [
            {"japanese": "電車の中で足を踏まれました。", "reading": "でんしゃの なかで あしを ふまれました。", "english": "Someone stepped on my foot on the train."},
            {"japanese": "泥棒に財布を盗まれました。", "reading": "どろぼうに さいふを ぬすまれました。", "english": "My wallet was stolen by a thief."}
        ]
    },
    # Lesson 38
    {
        "title": "〜で VS から (Material)",
        "structure": "Material + で (visible) / Material + から (transformed) + 作られます",
        "meaning": "Made of (で: raw material still visible) vs Made from (から: chemically/physically transformed)",
        "sentences": [
            {"japanese": "この机は木で作られています。", "reading": "この つくえは きで つくられています。", "english": "This desk is made of wood."},
            {"japanese": "ワインはぶどうから作られます。", "reading": "ワインは ぶどうから つくられます。", "english": "Wine is made from grapes."}
        ]
    },
    {
        "title": "〜のは、〜のが",
        "structure": "Verb [Dictionary form] + の + は / が + Adjective",
        "meaning": "Nominalizing a verb action ('doing X is...')",
        "sentences": [
            {"japanese": "日本語を話すのは楽しいです。", "reading": "にほんごを はなすのは たのしいです。", "english": "Speaking Japanese is fun."},
            {"japanese": "私は絵を描くのが好きです。", "reading": "わたしは えを かくのが すきです。", "english": "I like drawing pictures."}
        ]
    },
    {
        "title": "〜のをわすれた",
        "structure": "Verb [Dictionary form] + のをわすれました",
        "meaning": "Forgot to do...",
        "sentences": [
            {"japanese": "手紙に切手を貼るのを忘れました。", "reading": "てがみに きってを はるのを わすれました。", "english": "I forgot to put a stamp on the letter."},
            {"japanese": "電気を消すのを忘れて出かけました。", "reading": "でんきを けすのを わすれて でかけました。", "english": "I forgot to turn off the light and went out."}
        ]
    },
    {
        "title": "〜のをしっていますか",
        "structure": "Plain form (Verb/Adj/Noun+な) + のをしっていますか",
        "meaning": "Do you know that...?",
        "sentences": [
            {"japanese": "田中さんが来月結婚するのを知っていますか。", "reading": "たなかさんが らいげつ けっこんするのを しっていますか。", "english": "Do you know that Tanaka is getting married next month?"},
            {"japanese": "来週テストがあるのを知っていますか。", "reading": "らいしゅう テストが あるのを しっていますか。", "english": "Do you know that there is a test next week?"}
        ]
    },
    # Lesson 39
    {
        "title": "Vて〜、Nで、(Reason)",
        "structure": "Verb [て/なくて] / い-Adj [くて] / Noun・な-Adj [で] + [Feeling/Result]",
        "meaning": "Because of X, Y happened (mild cause, often followed by emotions or non-volitional states)",
        "sentences": [
            {"japanese": "ニュースを聞いてびっくりしました。", "reading": "ニュースを きいて びっくりしました。", "english": "I was surprised to hear the news."},
            {"japanese": "地震で建物が壊れました。", "reading": "じしんで たてものが こわれました。", "english": "The building was damaged because of the earthquake."}
        ]
    },
    {
        "title": "〜とちゅうで",
        "structure": "Verb [Dictionary form] / Noun + の + とちゅうで",
        "meaning": "On the way to / in the middle of doing...",
        "sentences": [
            {"japanese": "学校へ行く途中で友達に会いました。", "reading": "がっこうへ いく とちゅうで ともだちに あいました。", "english": "I met my friend on the way to school."},
            {"japanese": "映画を見ている途中で寝てしまいました。", "reading": "えいがを みている とちゅうで ねてしまいました。", "english": "I fell asleep in the middle of watching the movie."}
        ]
    },
    # Lesson 40
    {
        "title": "〜PF か、〜",
        "structure": "[Question word + Plain form] + か + Verb (知っています・分かりません)",
        "meaning": "Embedded WH-question: [who/what/when/where]...",
        "sentences": [
            {"japanese": "会議が何時に始まるか教えてください。", "reading": "かいぎが なんじに はじまるか おしえてください。", "english": "Please tell me what time the meeting starts."},
            {"japanese": "誰が来るか分かりません。", "reading": "だれが くるか わかりません。", "english": "I don't know who is coming."}
        ]
    },
    {
        "title": "〜かどうか、",
        "structure": "Plain form (Verb/い-Adj/な-Adj/Noun) + かどうか",
        "meaning": "Whether or not...",
        "sentences": [
            {"japanese": "明日雨が降るかどうか分かりません。", "reading": "あした あめが ふるかどうか わかりません。", "english": "I don't know whether it will rain tomorrow or not."},
            {"japanese": "この料理が辛いかどうか食べてみます。", "reading": "この りょうりが からいかどうか たべてみます。", "english": "I'll try eating this dish to see whether it's spicy or not."}
        ]
    },
    {
        "title": "〜てみる",
        "structure": "Verb [て-form] + みます",
        "meaning": "To try doing something (to see what happens / how it feels)",
        "sentences": [
            {"japanese": "日本の納豆を食べてみたいです。", "reading": "にほんの なっとうを たべてみたいです。", "english": "I want to try eating Japanese natto."},
            {"japanese": "この靴を履いてみてもいいですか。", "reading": "この くつを はいてみても いいですか。", "english": "May I try on these shoes?"}
        ]
    },
    # Lesson 41
    {
        "title": "〜いただきます、〜くださいます、〜やります",
        "structure": "Receiver + に + Noun + を + いただきます / Giver + が + くださいます",
        "meaning": "Humble receiving (いただきます), honorific giving (くださいます), casual/downward giving (やります)",
        "sentences": [
            {"japanese": "社長にお土産をいただきました。", "reading": "しゃちょうに おみやげを いただきました。", "english": "I humbly received a souvenir from the company president."},
            {"japanese": "先生が辞書をくださいました。", "reading": "せんせいが じしょを くださいました。", "english": "My teacher kindly gave me a dictionary."}
        ]
    },
    {
        "title": "〜ていただく、てくださる、てやる",
        "structure": "Verb [て-form] + いただく / くださる / やる",
        "meaning": "Doing or receiving a favor politely (ていただく/てくださる) or casually to inferiors/pets (てやる)",
        "sentences": [
            {"japanese": "先生に作文を直していただきました。", "reading": "せんせいに さくぶんを なおして いただきました。", "english": "I had the teacher correct my essay."},
            {"japanese": "部長が駅まで送ってくださいました。", "reading": "ぶちょうが えきまで おくって くださいました。", "english": "The manager kindly drove me to the station."}
        ]
    },
    {
        "title": "〜てくださいませんか？",
        "structure": "Verb [て-form] + くださいませんか",
        "meaning": "Polite request: Would you please...?",
        "sentences": [
            {"japanese": "ここで写真を撮ってくださいませんか。", "reading": "ここで しゃしんを とって くださいませんか。", "english": "Would you please take a picture here?"},
            {"japanese": "ドアを開けてくださいませんか。", "reading": "ドアを あけて くださいませんか。", "english": "Would you please open the door?"}
        ]
    },
    # Lesson 42
    {
        "title": "〜ために",
        "structure": "Verb [Dictionary form] / Noun + の + ために",
        "meaning": "For the sake of / in order to (clear intentional purpose or benefit)",
        "sentences": [
            {"japanese": "日本へ行くために、お金を貯めています。", "reading": "にほんへ いくために、おかねを ためています。", "english": "I am saving money in order to go to Japan."},
            {"japanese": "健康のために、毎日歩いています。", "reading": "けんこうの ために、まいにち あるいています。", "english": "I walk every day for the sake of my health."}
        ]
    },
    {
        "title": "〜のに〜",
        "structure": "Verb [Dictionary form] / Noun + のに + [使う・必要だ・かかる]",
        "meaning": "For the purpose of / takes [time/money] to do...",
        "sentences": [
            {"japanese": "家を買うのにたくさんお金がいります。", "reading": "いえを かうのに たくさん おかねが いります。", "english": "A lot of money is needed to buy a house."},
            {"japanese": "このアプリは漢字を覚えるのに便利です。", "reading": "この アプリは かんじを おぼえるのに べんりです。", "english": "This app is convenient for memorizing kanji."}
        ]
    },
    {
        "title": "Quantifier は・も",
        "structure": "Number/Quantifier + は (at least) / も (as many as)",
        "meaning": "は indicates minimum needed ('at least'); も emphasizes large amount ('as many/much as')",
        "sentences": [
            {"japanese": "パーティーには10人は必要です。", "reading": "パーティーには じゅうにんは ひつようです。", "english": "At least 10 people are needed for the party."},
            {"japanese": "昨日、コーヒーを5杯も飲みました。", "reading": "きのう、コーヒーを ごはいも のみました。", "english": "I drank as many as 5 cups of coffee yesterday."}
        ]
    },
    # Lesson 43
    {
        "title": "〜そうです (looks like / seems like)",
        "structure": "Verb [ます-stem] / い-Adj [drop い] / な-Adj [stem] + そうです",
        "meaning": "Looks like / seems about to (visual impression or prediction)",
        "sentences": [
            {"japanese": "今にも雨が降りそうです。", "reading": "いまにも あめが ふりそうです。", "english": "It looks like it's about to rain any moment."},
            {"japanese": "このケーキはとても美味しそうですね。", "reading": "この ケーキは とても おいしそうですね。", "english": "This cake looks very delicious, doesn't it?"}
        ]
    },
    {
        "title": "〜てきます",
        "structure": "Verb [て-form] + きます",
        "meaning": "1) Go do X and come back; 2) Begin to / come to (gradual change)",
        "sentences": [
            {"japanese": "ちょっとコンビニで買ってきます。", "reading": "ちょっと コンビニで かってきます。", "english": "I'll go buy it at the convenience store and come back."},
            {"japanese": "だんだん涼しくなってきました。", "reading": "だんだん すずしく なってきました。", "english": "It has gradually become cooler."}
        ]
    },
    # Lesson 44
    {
        "title": "〜すぎます",
        "structure": "Verb [ます-stem] / い-Adj [drop い] / な-Adj + すぎます",
        "meaning": "Too much / excessively",
        "sentences": [
            {"japanese": "昨日、食べすぎてお腹が痛いです。", "reading": "きのう、たべすぎて おなかが いたいです。", "english": "I ate too much yesterday and my stomach hurts."},
            {"japanese": "この問題は難しすぎます。", "reading": "この もんだいは むずかしすぎます。", "english": "This problem is too difficult."}
        ]
    },
    {
        "title": "〜やすいです",
        "structure": "Verb [ます-stem] + やすいです",
        "meaning": "Easy to do / tends to",
        "sentences": [
            {"japanese": "このペンはとても書きやすいです。", "reading": "この ペンは とても かきやすいです。", "english": "This pen is very easy to write with."},
            {"japanese": "先生の説明は分かりやすいです。", "reading": "せんせいの せつめいは わかりやすいです。", "english": "The teacher's explanation is easy to understand."}
        ]
    },
    {
        "title": "〜にくいです",
        "structure": "Verb [ます-stem] + にくいです",
        "meaning": "Difficult / hard to do",
        "sentences": [
            {"japanese": "この漢字は覚えにくいです。", "reading": "この かんじは おぼえにくいです。", "english": "This kanji is hard to memorize."},
            {"japanese": "この靴は硬くて歩きにくいです。", "reading": "この くつは かたくて あるきにくいです。", "english": "These shoes are stiff and hard to walk in."}
        ]
    },
    {
        "title": "〜にします・〜Verb",
        "structure": "い-Adj [く] / な-Adj [に] / Noun [に] + します",
        "meaning": "To make something [state] / to decide on [noun]",
        "sentences": [
            {"japanese": "テレビの音を小さくしてください。", "reading": "テレビの おとを ちいさく してください。", "english": "Please make the TV volume quieter."},
            {"japanese": "昼ご飯はラーメンにします。", "reading": "ひるごはんは ラーメンに します。", "english": "I'll have (decide on) ramen for lunch."}
        ]
    },
    # Lesson 45
    {
        "title": "〜場合は",
        "structure": "Verb [Plain] / い-Adj / な-Adj [な] / Noun [の] + 場合は",
        "meaning": "In the case of / in the event that...",
        "sentences": [
            {"japanese": "火事の場合は、エレベーターを使わないでください。", "reading": "かじの ばあいは、エレベーターを つかわないで ください。", "english": "In case of fire, please do not use the elevator."},
            {"japanese": "遅れる場合は、必ず連絡してください。", "reading": "おくれる ばあいは、かならず れんらくしてください。", "english": "In case you will be late, please be sure to contact us."}
        ]
    },
    {
        "title": "〜のに",
        "structure": "Plain form (Verb/い-Adj + のに, な-Adj/Noun + なのに)",
        "meaning": "Even though / despite (expresses surprise or dissatisfaction)",
        "sentences": [
            {"japanese": "たくさん勉強したのに、試験に落ちました。", "reading": "たくさん べんきょうしたのに、しけんに おちました。", "english": "Even though I studied a lot, I failed the exam."},
            {"japanese": "日曜日なのに、仕事をしなければなりません。", "reading": "にちようびなのに、しごとを しなければなりません。", "english": "Even though it is Sunday, I have to work."}
        ]
    },
    # Lesson 46
    {
        "title": "〜ところです",
        "structure": "Verb [Dictionary form] + ところです",
        "meaning": "Just about to do...",
        "sentences": [
            {"japanese": "今から出かけるところです。", "reading": "いまから でかける ところです。", "english": "I am just about to go out now."},
            {"japanese": "これから昼ご飯を食べるところです。", "reading": "これから ひるごはんを たべる ところです。", "english": "I am about to eat lunch now."}
        ]
    },
    {
        "title": "〜たところです",
        "structure": "Verb [た-form] + ところです",
        "meaning": "Just finished doing... (moments ago)",
        "sentences": [
            {"japanese": "さっき空港に着いたところです。", "reading": "さっき くうこうに ついた ところです。", "english": "I just arrived at the airport a moment ago."},
            {"japanese": "今、宿題が終わったところです。", "reading": "いま、しゅくだいが おわった ところです。", "english": "I just finished my homework right now."}
        ]
    },
    {
        "title": "〜ているところです",
        "structure": "Verb [て-form] + いるところです",
        "meaning": "In the middle of doing... right now",
        "sentences": [
            {"japanese": "今、レポートを書いているところです。", "reading": "いま、レポートを かいている ところです。", "english": "I am in the middle of writing the report right now."},
            {"japanese": "今、調べているところですので少々お待ちください。", "reading": "いま、しらべている ところですので しょうしょう おまちください。", "english": "I am checking it right now, so please wait a moment."}
        ]
    },
    {
        "title": "〜ばかり (recent)",
        "structure": "Verb [た-form] + ばかりです",
        "meaning": "Just did (subjective feeling that it happened very recently)",
        "sentences": [
            {"japanese": "先月、日本に来たばかりです。", "reading": "せんげつ、にほんに きたばかりです。", "english": "I just came to Japan last month."},
            {"japanese": "昼ご飯を食べたばかりなので、お腹がいっぱいです。", "reading": "ひるごはんを たべたばかりなので、おなかが いっぱいです。", "english": "Since I just ate lunch, I am full."}
        ]
    },
    {
        "title": "〜はず",
        "structure": "Plain form (Verb/い-Adj + はず, な-Adj+な + はず, Noun+の + はず)",
        "meaning": "Supposed to / expected to (based on logical reasoning)",
        "sentences": [
            {"japanese": "田中さんは今日来るはずです。", "reading": "たなかさんは きょう くるはずです。", "english": "Tanaka is supposed to come today."},
            {"japanese": "鍵をかけたから、部屋に入れないはずです。", "reading": "かぎを かけたから、へやに はいれないはずです。", "english": "Since I locked it, they shouldn't be able to enter the room."}
        ]
    },
    # Lesson 47
    {
        "title": "〜そうです (I heard from~)",
        "structure": "Plain form (Verb/い-Adj/な-Adj+だ/Noun+だ) + そうです",
        "meaning": "Hearsay: I heard that... / They say that...",
        "sentences": [
            {"japanese": "天気予報によると、明日は寒いそうです。", "reading": "てんきよほうによると、あしたは さむいそうです。", "english": "According to the weather forecast, it will be cold tomorrow."},
            {"japanese": "山田さんは来月転勤するそうです。", "reading": "やまださんは らいげつ てんきんするそうです。", "english": "I heard that Yamada is transferring jobs next month."}
        ]
    },
    {
        "title": "〜ようです (appearance)",
        "structure": "Plain form (Verb/い-Adj, な-Adj+な, Noun+の) + ようです",
        "meaning": "It seems / appears that... (based on sensory observation)",
        "sentences": [
            {"japanese": "外で人が話しているようです。", "reading": "そとで ひとが はなしているようです。", "english": "It seems people are talking outside."},
            {"japanese": "風邪をひいたようです。", "reading": "かぜを ひいたようです。", "english": "It seems I have caught a cold."}
        ]
    },
    # Lesson 48
    {
        "title": "〜Causative form 〜させます",
        "structure": "Gr1: a-stem + せる | Gr2: stem + させる | Gr3: する→させる, 来る→こさせる",
        "meaning": "Make or let someone do something (Causative)",
        "sentences": [
            {"japanese": "母は子供に野菜を食べさせます。", "reading": "ははは こどもに やさいを たべさせます。", "english": "The mother makes her child eat vegetables."},
            {"japanese": "先生は学生を早く帰らせました。", "reading": "せんせいは がくせいを はやく かえらせました。", "english": "The teacher let the students go home early."}
        ]
    },
    {
        "title": "〜は〜に〜を〜Causative form",
        "structure": "Causer + は + Causee + に + Object + を + Verb [Causative]",
        "meaning": "Causer makes/lets Causee do action on Object",
        "sentences": [
            {"japanese": "部長は山田さんに資料をコピーさせました。", "reading": "ぶちょうは やまださんに しりょうを コピーさせました。", "english": "The manager had Yamada copy the documents."},
            {"japanese": "両親は私に好きな大学を選ばせてくれました。", "reading": "りょうしんは わたしに すきな だいがくを えらばせてくれました。", "english": "My parents let me choose my favorite university."}
        ]
    },
    {
        "title": "〜Causative formて いただけませんか",
        "structure": "Verb [Causative て-form] + いただけませんか",
        "meaning": "Could you please let me do...? (very polite permission request)",
        "sentences": [
            {"japanese": "すみませんが、明日休ませていただけませんか。", "reading": "すみませんが、あした やすませて いただけませんか。", "english": "Excuse me, could you please let me take tomorrow off?"},
            {"japanese": "この仕事を私にやらせていただけませんか。", "reading": "この しごとを わたしに やらせて いただけませんか。", "english": "Could you please let me do this job?"}
        ]
    },
    # Lesson 49 & 50
    {
        "title": "Honorific verbs (尊敬語)",
        "structure": "いらっしゃる / おっしゃる / なさる / お + Verb [ます-stem] + になる",
        "meaning": "Respectful language elevating the listener's or superior's actions",
        "sentences": [
            {"japanese": "社長はもうお帰りになりました。", "reading": "しゃちょうは もう おかえりに なりました。", "english": "The company president has already gone home."},
            {"japanese": "先生は何とおっしゃいましたか。", "reading": "せんせいは なんと おっしゃいましたか。", "english": "What did the teacher say?"}
        ]
    },
    {
        "title": "Humble verbs & expressions (謙譲語)",
        "structure": "まいる / いたす / 申す / 拝見する / お + Verb [ます-stem] + する",
        "meaning": "Humble language lowering one's own actions to show respect",
        "sentences": [
            {"japanese": "明日、お宅へ伺います。", "reading": "あした、おたくへ うかがいます。", "english": "I will visit your home tomorrow."},
            {"japanese": "お荷物を私がお持ちします。", "reading": "おにもつを わたしが おもちします。", "english": "Let me carry your luggage for you."}
        ]
    },
    {
        "title": "Polite verbs (丁寧語)",
        "structure": "です / ます / でございます",
        "meaning": "Polite expressions used to maintain respectful tone in general conversation",
        "sentences": [
            {"japanese": "お手洗いは2階でございます。", "reading": "おてあらいは にかいで ございます。", "english": "The restroom is on the second floor."},
            {"japanese": "こちらが新しいパンフレットでございます。", "reading": "こちらが あたらしい パンフレットで ございます。", "english": "Here is the new brochure."}
        ]
    }
]

def patch():
    with open("seed_data.py", "r", encoding="utf-8") as f:
        content = f.read()

    lines = ['    "N4": [']
    for i, g in enumerate(N4_GRAMMAR):
        lines.append("        {")
        lines.append(f'            "title": {json.dumps(g["title"], ensure_ascii=False)},')
        lines.append(f'            "structure": {json.dumps(g["structure"], ensure_ascii=False)},')
        lines.append(f'            "meaning": {json.dumps(g["meaning"], ensure_ascii=False)},')
        lines.append('            "sentences": [')
        for j, s in enumerate(g["sentences"]):
            lines.append("                {")
            lines.append(f'                    "japanese": {json.dumps(s["japanese"], ensure_ascii=False)},')
            lines.append(f'                    "reading": {json.dumps(s["reading"], ensure_ascii=False)},')
            lines.append(f'                    "english": {json.dumps(s["english"], ensure_ascii=False)}')
            lines.append("                }," if j < len(g["sentences"]) - 1 else "                }")
        lines.append("            ]")
        lines.append("        }," if i < len(N4_GRAMMAR) - 1 else "        }")
    lines.append("    ],")

    new_block = "\n".join(lines)

    gram_pos = content.index("SEED_GRAMMAR")
    n4_start = content.index('    "N4": [', gram_pos)
    n3_start = content.index('    "N3": [', n4_start)

    new_content = content[:n4_start] + new_block + "\n" + content[n3_start:]
    with open("seed_data.py", "w", encoding="utf-8") as f:
        f.write(new_content)

    print(f"Patched N4 grammar with {len(N4_GRAMMAR)} grammar points!")

if __name__ == "__main__":
    patch()
