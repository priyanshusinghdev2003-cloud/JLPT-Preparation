"""
Pre-populated rich starter datasets for JLPT Japanese Study App.
Includes authentic N5, N4, and N3 content for:
- Vocabulary with readings, meanings, and 2-3 full example sentences
- Kanji with Onyomi, Kunyomi, meanings, and 2-4 compound words (jukugo) with sentences
- Grammar points with structures, explanations, and 2-5 example sentences
- Speaking lessons with full JLPT-level paragraphs, furigana ruby, and English translations
"""

SEED_LEVELS = [
    {
        "code": "N5",
        "title": "JLPT N5 (Beginner)",
        "description": "Basic Japanese: daily greetings, essential phrases, hiragana, katakana, and foundational kanji."
    },
    {
        "code": "N4",
        "title": "JLPT N4 (Elementary)",
        "description": "Elementary Japanese: basic daily conversations, intermediate grammar, and common daily kanji."
    },
    {
        "code": "N3",
        "title": "JLPT N3 (Intermediate)",
        "description": "Intermediate Japanese: bridging everyday conversation and specific situational Japanese."
    },
    {
        "code": "N2",
        "title": "JLPT N2 (Pre-Advanced)",
        "description": "Business & Academic Japanese: reading articles, understanding natural speed conversations."
    }
]

SEED_VOCABULARY = {
    "N5": [
        {
            "word": "食べる",
            "reading": "たべる",
            "meaning": "to eat",
            "sentences": [
                {"japanese": "毎朝パンを食べます。", "reading": "まいあさ パンを たべます。", "english": "I eat bread every morning."},
                {"japanese": "日本料理を食べたことがありますか。", "reading": "にほんりょうりを たべたことが ありますか。", "english": "Have you ever eaten Japanese food?"},
                {"japanese": "晩ご飯を一緒に食べましょう。", "reading": "ばんごはんを いっしょに たべましょう。", "english": "Let's eat dinner together."}
            ]
        },
        {
            "word": "行く",
            "reading": "いく",
            "meaning": "to go",
            "sentences": [
                {"japanese": "明日、東京へ行きます。", "reading": "あした、とうきょうへ いきます。", "english": "I will go to Tokyo tomorrow."},
                {"japanese": "学校へ歩いて行きます。", "reading": "がっこうへ あるいて いきます。", "english": "I walk to school."},
                {"japanese": "週末はどこへ行きましたか。", "reading": "しゅうまつは どこへ いきましたか。", "english": "Where did you go over the weekend?"}
            ]
        },
        {
            "word": "勉強する",
            "reading": "べんきょうする",
            "meaning": "to study",
            "sentences": [
                {"japanese": "図書館で日本語を勉強します。", "reading": "としょかんで にほんごを べんきょうします。", "english": "I study Japanese at the library."},
                {"japanese": "毎日2時間勉強しています。", "reading": "まいにち にじかん べんきょうしています。", "english": "I study for two hours every day."},
                {"japanese": "試験のために一生懸命勉強しました。", "reading": "しけんのために いっしょうけんめい べんきょうしました。", "english": "I studied very hard for the exam."}
            ]
        },
        {
            "word": "本",
            "reading": "ほん",
            "meaning": "book",
            "sentences": [
                {"japanese": "この本はとても面白いです。", "reading": "このほんは とても おもしろいです。", "english": "This book is very interesting."},
                {"japanese": "机の上に本があります。", "reading": "つくえのうえに ほんが あります。", "english": "There is a book on the desk."},
                {"japanese": "新しい本を買いました。", "reading": "あたらしい ほんを かいました。", "english": "I bought a new book."}
            ]
        },
        {
            "word": "友達",
            "reading": "ともだち",
            "meaning": "friend",
            "sentences": [
                {"japanese": "友達とカフェでお茶を飲みました。", "reading": "ともだちと カフェで おちゃを のみました。", "english": "I drank tea at a cafe with a friend."},
                {"japanese": "日本人の友達を作りたいです。", "reading": "にほんじんの ともだちを つくりたいです。", "english": "I want to make Japanese friends."},
                {"japanese": "彼は高校の時からの友達です。", "reading": "かれは こうこうのときからの ともだちです。", "english": "He has been a friend since high school."}
            ]
        },
        {
            "word": "見る",
            "reading": "みる",
            "meaning": "to see; to watch; to look",
            "sentences": [
                {"japanese": "週末に映画を見ました。", "reading": "しゅうまつに えいがを みました。", "english": "I watched a movie on the weekend."},
                {"japanese": "この写真を見てください。", "reading": "このしゃしんを みてください。", "english": "Please look at this photo."},
                {"japanese": "テレビを見るのが好きです。", "reading": "テレビを みるのが すきです。", "english": "I like watching TV."}
            ]
        }
    ],
    "N4": [
        {
            "word": "案内する",
            "reading": "あんないする",
            "meaning": "to guide; to show around",
            "sentences": [
                {"japanese": "来週、京都の街を案内します。", "reading": "らいしゅう、きょうとのまちを あんないします。", "english": "Next week, I will show you around Kyoto."},
                {"japanese": "空港で観光客を案内しました。", "reading": "くうこうで かんこうきゃくを あんないしました。", "english": "I guided tourists at the airport."},
                {"japanese": "新しいオフィスを案内してくださいませんか。", "reading": "あたらしいオフィスを あんないしてくださいませんか。", "english": "Would you please guide me through the new office?"}
            ]
        },
        {
            "word": "準備する",
            "reading": "じゅんびする",
            "meaning": "to prepare; to get ready",
            "sentences": [
                {"japanese": "旅行の準備を始めましょう。", "reading": "りょこうの じゅんびを はじめましょう。", "english": "Let's start preparing for the trip."},
                {"japanese": "会議の資料を準備しました。", "reading": "かいぎの しりょうを じゅんびしました。", "english": "I prepared the meeting materials."},
                {"japanese": "試験の準備はもう終わりましたか。", "reading": "しけんの じゅんびは もう おわりましたか。", "english": "Have you finished preparing for the exam already?"}
            ]
        },
        {
            "word": "遠慮する",
            "reading": "えんりょする",
            "meaning": "to hold back; to hesitate; to refrain",
            "sentences": [
                {"japanese": "どうぞ遠慮しないで食べてください。", "reading": "どうぞ えんりょしないで たべてください。", "english": "Please don't hesitate and eat."},
                {"japanese": "質問があれば、遠慮なく言ってください。", "reading": "しつもんがあれば、えんりょなく いってください。", "english": "If you have questions, please speak up without hesitation."},
                {"japanese": "体調が悪いので、今日はお酒を遠慮します。", "reading": "たいちょうが わるいので、きょうは おさけを えんりょします。", "english": "Since I don't feel well, I'll refrain from drinking alcohol today."}
            ]
        },
        {
            "word": "経験",
            "reading": "けいけん",
            "meaning": "experience",
            "sentences": [
                {"japanese": "留学はとても素晴らしい経験でした。", "reading": "りゅうがくは とても すばらしい けいけんでした。", "english": "Studying abroad was a truly wonderful experience."},
                {"japanese": "アルバイトの経験はありますか。", "reading": "アルバイトの けいけんは ありますか。", "english": "Do you have any part-time job experience?"},
                {"japanese": "失敗も大切な経験の一つです。", "reading": "しっぱいも たいせつな けいけんの ひとつです。", "english": "Failure is also an important experience."}
            ]
        }
    ],
    "N3": [
        {
            "word": "解決する",
            "reading": "かいけつする",
            "meaning": "to solve; to resolve (a problem)",
            "sentences": [
                {"japanese": "みんなで協力して問題を解決しました。", "reading": "みんなで きょうりょくして もんだいを かいけつしました。", "english": "We cooperated together to resolve the problem."},
                {"japanese": "この問題は時間が経てば自然に解決するでしょう。", "reading": "このもんだいは じかんが たてば しぜんに かいけつするでしょう。", "english": "This issue will likely resolve itself with time."},
                {"japanese": "トラブルを素早く解決する能力が求められます。", "reading": "トラブルを すばやく かいけつする のうりょくが もとめられます。", "english": "The ability to resolve troubles swiftly is required."}
            ]
        },
        {
            "word": "影響",
            "reading": "えいきょう",
            "meaning": "influence; effect",
            "sentences": [
                {"japanese": "台風の影響で電車が遅れています。", "reading": "たいふうの えいきょうで でんしゃが おくれています。", "english": "Trains are delayed due to the influence of the typhoon."},
                {"japanese": "彼の言葉は私の人生に大きな影響を与えました。", "reading": "かれの ことばは わたしの じんせいに おおきな えいきょうを あたえました。", "english": "His words had a major influence on my life."},
                {"japanese": "親の行動は子どもに強く影響します。", "reading": "おやの こうどうは こどもに つよく えいきょうします。", "english": "Parents' behavior strongly influences children."}
            ]
        },
        {
            "word": "集中する",
            "reading": "しゅうちゅうする",
            "meaning": "to concentrate; to focus",
            "sentences": [
                {"japanese": "静かな部屋で勉強に集中できました。", "reading": "しずかな へやで べんきょうに しゅうちゅうできました。", "english": "I was able to concentrate on studying in a quiet room."},
                {"japanese": "運転中は前方に集中してください。", "reading": "うんてんちゅうは ぜんぽうに しゅうちゅうしてください。", "english": "Please focus on the road ahead while driving."},
                {"japanese": "短時間に集中して仕事を終わらせましょう。", "reading": "たんじかんに しゅうちゅうして しごとを おわらせましょう。", "english": "Let's concentrate and finish the work in a short time."}
            ]
        }
    ]
}

SEED_KANJI = {
    "N5": [
        {
            "character": "食",
            "onyomi": "ショク, ジキ",
            "kunyomi": "た・べる, く・う",
            "meaning": "eat, food",
            "compounds": [
                {
                    "word": "食べる",
                    "reading": "たべる",
                    "meaning": "to eat",
                    "sentence": "毎日果物を食べます。",
                    "sentence_en": "I eat fruit every day."
                },
                {
                    "word": "食事",
                    "reading": "しょくじ",
                    "meaning": "meal; dining",
                    "sentence": "家族と一緒に食事を楽しみました。",
                    "sentence_en": "I enjoyed a meal together with my family."
                },
                {
                    "word": "朝食",
                    "reading": "ちょうしょく",
                    "meaning": "breakfast",
                    "sentence": "ホテルで朝食をとります。",
                    "sentence_en": "I have breakfast at the hotel."
                },
                {
                    "word": "食べ物",
                    "reading": "たべもの",
                    "meaning": "food",
                    "sentence": "日本で一番好きな食べ物は何ですか。",
                    "sentence_en": "What is your favorite food in Japan?"
                }
            ]
        },
        {
            "character": "学",
            "onyomi": "ガク",
            "kunyomi": "まな・ぶ",
            "meaning": "study, learn, science",
            "compounds": [
                {
                    "word": "学生",
                    "reading": "がくせい",
                    "meaning": "student",
                    "sentence": "妹は大学の学生です。",
                    "sentence_en": "My younger sister is a university student."
                },
                {
                    "word": "学校",
                    "reading": "がっこう",
                    "meaning": "school",
                    "sentence": "朝8時に学校へ着きます。",
                    "sentence_en": "I arrive at school at 8 in the morning."
                },
                {
                    "word": "大学",
                    "reading": "だいがく",
                    "meaning": "university; college",
                    "sentence": "大学で歴史を専攻しています。",
                    "sentence_en": "I am majoring in history at university."
                },
                {
                    "word": "学ぶ",
                    "reading": "まなぶ",
                    "meaning": "to learn; to study",
                    "sentence": "異文化から多くのことを学ぶ。",
                    "sentence_en": "To learn many things from different cultures."
                }
            ]
        },
        {
            "character": "日",
            "onyomi": "ニチ, ジツ",
            "kunyomi": "ひ, -び, -か",
            "meaning": "day, sun, Japan",
            "compounds": [
                {
                    "word": "日本",
                    "reading": "にほん / にっぽん",
                    "meaning": "Japan",
                    "sentence": "いつか日本へ旅行したいです。",
                    "sentence_en": "I want to travel to Japan someday."
                },
                {
                    "word": "毎日",
                    "reading": "まいにち",
                    "meaning": "every day",
                    "sentence": "毎日日本語の単語を覚えます。",
                    "sentence_en": "I memorize Japanese words every day."
                },
                {
                    "word": "日曜日",
                    "reading": "にちようび",
                    "meaning": "Sunday",
                    "sentence": "日曜日は公園を散歩します。",
                    "sentence_en": "I take a walk in the park on Sunday."
                },
                {
                    "word": "休日",
                    "reading": "きゅうじつ",
                    "meaning": "holiday; day off",
                    "sentence": "休日は家でゆっくり休みます。",
                    "sentence_en": "On holidays I relax at home."
                }
            ]
        }
    ],
    "N4": [
        {
            "character": "会",
            "onyomi": "カイ",
            "kunyomi": "あ(う)",
            "meaning": "meeting; meet",
            "compounds": [
                {
                    "word": "会社",
                    "reading": "かいしゃ",
                    "meaning": "company",
                    "sentence": "父は東京の会社で働いています。",
                    "sentence_en": "My father works at a company in Tokyo."
                },
                {
                    "word": "会う",
                    "reading": "あう",
                    "meaning": "to meet",
                    "sentence": "明日、駅で友達に会います。",
                    "sentence_en": "I will meet my friend at the station tomorrow."
                },
                {
                    "word": "会議",
                    "reading": "かいぎ",
                    "meaning": "meeting; conference",
                    "sentence": "午後から大切な会議があります。",
                    "sentence_en": "There is an important meeting in the afternoon."
                }
            ]
        },
        {
            "character": "同",
            "onyomi": "ドウ",
            "kunyomi": "おな(じ)",
            "meaning": "same, agree, equal",
            "compounds": [
                {
                    "word": "同じ",
                    "reading": "おなじ",
                    "meaning": "same",
                    "sentence": "私たちは同じ大学に通っています。",
                    "sentence_en": "We attend the same university."
                },
                {
                    "word": "同時",
                    "reading": "どうじ",
                    "meaning": "same time",
                    "sentence": "二人は同時に部屋を出ました。",
                    "sentence_en": "The two left the room at the same time."
                },
                {
                    "word": "同僚",
                    "reading": "どうりょう",
                    "meaning": "colleague",
                    "sentence": "同僚と昼ご飯を食べました。",
                    "sentence_en": "I ate lunch with my colleague."
                }
            ]
        },
        {
            "character": "事",
            "onyomi": "ジ",
            "kunyomi": "こと",
            "meaning": "matter, thing, fact, business, reason",
            "compounds": [
                {
                    "word": "仕事",
                    "reading": "しごと",
                    "meaning": "work, job",
                    "sentence": "毎日楽しく仕事をしています。",
                    "sentence_en": "I enjoy doing my job every day."
                },
                {
                    "word": "大事",
                    "reading": "だいじ",
                    "meaning": "important",
                    "sentence": "健康が一番大事です。",
                    "sentence_en": "Health is the most important thing."
                },
                {
                    "word": "食事",
                    "reading": "しょくじ",
                    "meaning": "meal",
                    "sentence": "家族と一緒に食事をしました。",
                    "sentence_en": "I had a meal with my family."
                }
            ]
        },
        {
            "character": "自",
            "onyomi": "ジ、シ",
            "kunyomi": "みずか(ら)",
            "meaning": "oneself",
            "compounds": [
                {
                    "word": "自分",
                    "reading": "じぶん",
                    "meaning": "oneself",
                    "sentence": "自分のことは自分でします。",
                    "sentence_en": "I do my own things by myself."
                },
                {
                    "word": "自転車",
                    "reading": "じてんしゃ",
                    "meaning": "bicycle",
                    "sentence": "自転車で学校へ行きます。",
                    "sentence_en": "I go to school by bicycle."
                },
                {
                    "word": "自然",
                    "reading": "しぜん",
                    "meaning": "nature",
                    "sentence": "山には美しい自然が残っています。",
                    "sentence_en": "Beautiful nature remains in the mountains."
                }
            ]
        },
        {
            "character": "社",
            "onyomi": "シャ",
            "kunyomi": "やしろ",
            "meaning": "company, firm, office, association, shrine",
            "compounds": [
                {
                    "word": "社会",
                    "reading": "しゃかい",
                    "meaning": "society",
                    "sentence": "社会のルールを守ることが大切です。",
                    "sentence_en": "It is important to follow society's rules."
                },
                {
                    "word": "会社",
                    "reading": "かいしゃ",
                    "meaning": "company",
                    "sentence": "兄は大きな会社に勤めています。",
                    "sentence_en": "My older brother works at a big company."
                },
                {
                    "word": "神社",
                    "reading": "じんじゃ",
                    "meaning": "Shinto shrine",
                    "sentence": "お正月に神社へ行きました。",
                    "sentence_en": "I went to a shrine for New Year's."
                }
            ]
        },
        {
            "character": "発",
            "onyomi": "ハツ、ホツ",
            "kunyomi": "",
            "meaning": "departure, discharge, emit, start from",
            "compounds": [
                {
                    "word": "出発",
                    "reading": "しゅっぱつ",
                    "meaning": "departure",
                    "sentence": "電車は9時に出発します。",
                    "sentence_en": "The train departs at 9 o'clock."
                },
                {
                    "word": "発音",
                    "reading": "はつおん",
                    "meaning": "pronunciation",
                    "sentence": "日本語の発音を毎日練習しています。",
                    "sentence_en": "I practice Japanese pronunciation every day."
                },
                {
                    "word": "発表",
                    "reading": "はっぴょう",
                    "meaning": "presentation; announcement",
                    "sentence": "クラスの前で意見を発表しました。",
                    "sentence_en": "I presented my opinion in front of the class."
                }
            ]
        },
        {
            "character": "者",
            "onyomi": "シャ",
            "kunyomi": "もの",
            "meaning": "someone, person",
            "compounds": [
                {
                    "word": "学者",
                    "reading": "がくしゃ",
                    "meaning": "scholar",
                    "sentence": "彼は有名な歴史の学者です。",
                    "sentence_en": "He is a famous history scholar."
                },
                {
                    "word": "医者",
                    "reading": "いしゃ",
                    "meaning": "doctor",
                    "sentence": "熱が出たので医者に診てもらいました。",
                    "sentence_en": "I had a fever, so I saw a doctor."
                },
                {
                    "word": "若者",
                    "reading": "わかもの",
                    "meaning": "young person",
                    "sentence": "この音楽は若者に人気があります。",
                    "sentence_en": "This music is popular among young people."
                }
            ]
        },
        {
            "character": "地",
            "onyomi": "チ、ジ",
            "kunyomi": "",
            "meaning": "ground, earth",
            "compounds": [
                {
                    "word": "地図",
                    "reading": "ちず",
                    "meaning": "map",
                    "sentence": "地図を見ながら駅を探しました。",
                    "sentence_en": "I looked for the station while looking at a map."
                },
                {
                    "word": "地下鉄",
                    "reading": "ちかてつ",
                    "meaning": "subway",
                    "sentence": "地下鉄で会社まで行きます。",
                    "sentence_en": "I go to the company by subway."
                },
                {
                    "word": "地球",
                    "reading": "ちきゅう",
                    "meaning": "the Earth",
                    "sentence": "地球の環境を守りましょう。",
                    "sentence_en": "Let's protect the Earth's environment."
                }
            ]
        },
        {
            "character": "業",
            "onyomi": "ギョウ",
            "kunyomi": "わざ",
            "meaning": "business, vocation, arts, performance",
            "compounds": [
                {
                    "word": "授業",
                    "reading": "じゅぎょう",
                    "meaning": "class, lesson",
                    "sentence": "今日の日本語の授業は面白かったです。",
                    "sentence_en": "Today's Japanese class was interesting."
                },
                {
                    "word": "卒業",
                    "reading": "そつぎょう",
                    "meaning": "graduation",
                    "sentence": "来年の春に大学を卒業します。",
                    "sentence_en": "I will graduate from university next spring."
                },
                {
                    "word": "産業",
                    "reading": "さんぎょう",
                    "meaning": "industry",
                    "sentence": "この町は農業が主な産業です。",
                    "sentence_en": "Agriculture is the main industry of this town."
                }
            ]
        },
        {
            "character": "方",
            "onyomi": "ホウ",
            "kunyomi": "かた",
            "meaning": "direction, person, alternative",
            "compounds": [
                {
                    "word": "方法",
                    "reading": "ほうほう",
                    "meaning": "method",
                    "sentence": "良い勉強の方法を教えてください。",
                    "sentence_en": "Please tell me a good study method."
                },
                {
                    "word": "夕方",
                    "reading": "ゆうがた",
                    "meaning": "evening",
                    "sentence": "夕方になると少し涼しくなります。",
                    "sentence_en": "It gets a little cooler in the evening."
                },
                {
                    "word": "読み方",
                    "reading": "よみかた",
                    "meaning": "way of reading",
                    "sentence": "この漢字の読み方が分かりません。",
                    "sentence_en": "I don't know how to read this kanji."
                }
            ]
        },
        {
            "character": "新",
            "onyomi": "シン",
            "kunyomi": "あたら(しい)、あら(た)",
            "meaning": "new",
            "compounds": [
                {
                    "word": "新聞",
                    "reading": "しんぶん",
                    "meaning": "newspaper",
                    "sentence": "父は毎朝新聞を読みます。",
                    "sentence_en": "My father reads the newspaper every morning."
                },
                {
                    "word": "新しい",
                    "reading": "あたらしい",
                    "meaning": "new",
                    "sentence": "新しい靴を買いました。",
                    "sentence_en": "I bought new shoes."
                },
                {
                    "word": "新幹線",
                    "reading": "しんかんせん",
                    "meaning": "bullet train",
                    "sentence": "新幹線で大阪へ行きました。",
                    "sentence_en": "I went to Osaka by bullet train."
                }
            ]
        },
        {
            "character": "場",
            "onyomi": "ジョウ",
            "kunyomi": "ば",
            "meaning": "location, place",
            "compounds": [
                {
                    "word": "場所",
                    "reading": "ばしょ",
                    "meaning": "place",
                    "sentence": "待ち合わせの場所は駅の前です。",
                    "sentence_en": "The meeting place is in front of the station."
                },
                {
                    "word": "工場",
                    "reading": "こうじょう",
                    "meaning": "factory",
                    "sentence": "この工場で車を作っています。",
                    "sentence_en": "They make cars at this factory."
                },
                {
                    "word": "駐車場",
                    "reading": "ちゅうしゃじょう",
                    "meaning": "parking lot",
                    "sentence": "スーパーの駐車場は広いです。",
                    "sentence_en": "The supermarket parking lot is spacious."
                }
            ]
        },
        {
            "character": "員",
            "onyomi": "イン",
            "kunyomi": "",
            "meaning": "employee, member, number, the one in charge",
            "compounds": [
                {
                    "word": "店員",
                    "reading": "てんいん",
                    "meaning": "store clerk",
                    "sentence": "店員さんにサイズを聞きました。",
                    "sentence_en": "I asked the store clerk for the size."
                },
                {
                    "word": "会社員",
                    "reading": "かいしゃいん",
                    "meaning": "office worker",
                    "sentence": "姉は東京で会社員をしています。",
                    "sentence_en": "My older sister is an office worker in Tokyo."
                },
                {
                    "word": "全員",
                    "reading": "ぜんいん",
                    "meaning": "everyone; all members",
                    "sentence": "全員で写真を撮りました。",
                    "sentence_en": "Everyone took a photo together."
                }
            ]
        },
        {
            "character": "立",
            "onyomi": "リツ",
            "kunyomi": "た(つ)",
            "meaning": "stand up, rise",
            "compounds": [
                {
                    "word": "国立",
                    "reading": "こくりつ",
                    "meaning": "national",
                    "sentence": "ここは有名な国立大学です。",
                    "sentence_en": "This is a famous national university."
                },
                {
                    "word": "立つ",
                    "reading": "たつ",
                    "meaning": "to stand",
                    "sentence": "電車の中でずっと立っていました。",
                    "sentence_en": "I was standing the whole time on the train."
                },
                {
                    "word": "役立つ",
                    "reading": "やくだつ",
                    "meaning": "to be useful",
                    "sentence": "この辞書はとても役に立ちます。",
                    "sentence_en": "This dictionary is very useful."
                }
            ]
        },
        {
            "character": "開",
            "onyomi": "カイ",
            "kunyomi": "ひら(く)、あ(ける)",
            "meaning": "open, unfold, unseal",
            "compounds": [
                {
                    "word": "開ける",
                    "reading": "あける",
                    "meaning": "to open",
                    "sentence": "暑いので窓を開けましょう。",
                    "sentence_en": "It's hot, so let's open the window."
                },
                {
                    "word": "開く",
                    "reading": "ひらく",
                    "meaning": "to open; to hold (an event)",
                    "sentence": "来週パーティーを開きます。",
                    "sentence_en": "We will hold a party next week."
                },
                {
                    "word": "開始",
                    "reading": "かいし",
                    "meaning": "start",
                    "sentence": "試験の開始時間は9時です。",
                    "sentence_en": "The exam start time is 9 o'clock."
                }
            ]
        },
        {
            "character": "手",
            "onyomi": "シュ",
            "kunyomi": "て",
            "meaning": "hand",
            "compounds": [
                {
                    "word": "上手",
                    "reading": "じょうず",
                    "meaning": "skillful",
                    "sentence": "彼女は日本語がとても上手です。",
                    "sentence_en": "She is very good at Japanese."
                },
                {
                    "word": "手紙",
                    "reading": "てがみ",
                    "meaning": "letter",
                    "sentence": "母に手紙を書きました。",
                    "sentence_en": "I wrote a letter to my mother."
                },
                {
                    "word": "選手",
                    "reading": "せんしゅ",
                    "meaning": "athlete; player",
                    "sentence": "彼は有名なサッカー選手です。",
                    "sentence_en": "He is a famous soccer player."
                }
            ]
        },
        {
            "character": "力",
            "onyomi": "リョク、リキ",
            "kunyomi": "ちから",
            "meaning": "power, strength, strong, strain, exert",
            "compounds": [
                {
                    "word": "努力",
                    "reading": "どりょく",
                    "meaning": "effort",
                    "sentence": "毎日努力すれば上手になります。",
                    "sentence_en": "If you make an effort every day, you will improve."
                },
                {
                    "word": "力",
                    "reading": "ちから",
                    "meaning": "strength; power",
                    "sentence": "力を合わせて荷物を運びました。",
                    "sentence_en": "We combined our strength to carry the luggage."
                },
                {
                    "word": "体力",
                    "reading": "たいりょく",
                    "meaning": "physical strength",
                    "sentence": "運動をして体力をつけたいです。",
                    "sentence_en": "I want to exercise and build stamina."
                }
            ]
        },
        {
            "character": "問",
            "onyomi": "モン",
            "kunyomi": "と(う)",
            "meaning": "question, ask, problem",
            "compounds": [
                {
                    "word": "問題",
                    "reading": "もんだい",
                    "meaning": "problem",
                    "sentence": "この問題はとても難しいです。",
                    "sentence_en": "This problem is very difficult."
                },
                {
                    "word": "質問",
                    "reading": "しつもん",
                    "meaning": "question",
                    "sentence": "先生に質問をしました。",
                    "sentence_en": "I asked the teacher a question."
                },
                {
                    "word": "問う",
                    "reading": "とう",
                    "meaning": "to ask; to question",
                    "sentence": "意味を問う問題が出ました。",
                    "sentence_en": "A question asking the meaning appeared."
                }
            ]
        },
        {
            "character": "代",
            "onyomi": "ダイ",
            "kunyomi": "か(わり)",
            "meaning": "substitute, change, convert, replace, period",
            "compounds": [
                {
                    "word": "時代",
                    "reading": "じだい",
                    "meaning": "era",
                    "sentence": "江戸時代の文化に興味があります。",
                    "sentence_en": "I am interested in Edo period culture."
                },
                {
                    "word": "代わり",
                    "reading": "かわり",
                    "meaning": "substitute; instead",
                    "sentence": "兄の代わりに私が会議に出ました。",
                    "sentence_en": "I attended the meeting instead of my brother."
                },
                {
                    "word": "電気代",
                    "reading": "でんきだい",
                    "meaning": "electricity bill",
                    "sentence": "今月は電気代が高かったです。",
                    "sentence_en": "The electricity bill was high this month."
                }
            ]
        },
        {
            "character": "明",
            "onyomi": "メイ、ミョウ",
            "kunyomi": "あか(るい)",
            "meaning": "bright, light",
            "compounds": [
                {
                    "word": "説明",
                    "reading": "せつめい",
                    "meaning": "explanation",
                    "sentence": "先生が分かりやすく説明してくれました。",
                    "sentence_en": "The teacher explained it clearly."
                },
                {
                    "word": "明るい",
                    "reading": "あかるい",
                    "meaning": "bright",
                    "sentence": "この部屋はとても明るいです。",
                    "sentence_en": "This room is very bright."
                },
                {
                    "word": "明日",
                    "reading": "あした",
                    "meaning": "tomorrow",
                    "sentence": "明日は晴れるでしょう。",
                    "sentence_en": "It will probably be sunny tomorrow."
                }
            ]
        },
        {
            "character": "動",
            "onyomi": "ドウ",
            "kunyomi": "うご(く)",
            "meaning": "move, motion, change",
            "compounds": [
                {
                    "word": "動物",
                    "reading": "どうぶつ",
                    "meaning": "animal",
                    "sentence": "動物園でいろいろな動物を見ました。",
                    "sentence_en": "I saw various animals at the zoo."
                },
                {
                    "word": "動く",
                    "reading": "うごく",
                    "meaning": "to move",
                    "sentence": "この時計はもう動きません。",
                    "sentence_en": "This clock doesn't work anymore."
                },
                {
                    "word": "運動",
                    "reading": "うんどう",
                    "meaning": "exercise",
                    "sentence": "健康のために毎日運動します。",
                    "sentence_en": "I exercise every day for my health."
                }
            ]
        },
        {
            "character": "京",
            "onyomi": "キョウ、ケイ、キン",
            "kunyomi": "みやこ",
            "meaning": "capital",
            "compounds": [
                {
                    "word": "東京",
                    "reading": "とうきょう",
                    "meaning": "Tokyo",
                    "sentence": "東京は日本の首都です。",
                    "sentence_en": "Tokyo is the capital of Japan."
                },
                {
                    "word": "京都",
                    "reading": "きょうと",
                    "meaning": "Kyoto",
                    "sentence": "秋に京都へ紅葉を見に行きます。",
                    "sentence_en": "I will go to Kyoto to see autumn leaves in fall."
                },
                {
                    "word": "上京",
                    "reading": "じょうきょう",
                    "meaning": "going to the capital",
                    "sentence": "大学入学のために上京しました。",
                    "sentence_en": "I moved to Tokyo to enter university."
                }
            ]
        },
        {
            "character": "目",
            "onyomi": "モク、ボク",
            "kunyomi": "め",
            "meaning": "eye, class, look, insight, experience",
            "compounds": [
                {
                    "word": "目",
                    "reading": "め",
                    "meaning": "eye",
                    "sentence": "パソコンを使いすぎて目が疲れました。",
                    "sentence_en": "My eyes got tired from using the PC too much."
                },
                {
                    "word": "目的",
                    "reading": "もくてき",
                    "meaning": "purpose",
                    "sentence": "日本へ来た目的は日本語の勉強です。",
                    "sentence_en": "My purpose for coming to Japan is to study Japanese."
                },
                {
                    "word": "一番目",
                    "reading": "いちばんめ",
                    "meaning": "first",
                    "sentence": "一番目の角を右に曲がってください。",
                    "sentence_en": "Please turn right at the first corner."
                }
            ]
        },
        {
            "character": "通",
            "onyomi": "ツウ",
            "kunyomi": "とお(る)、かよ(う)",
            "meaning": "traffic, pass through, avenue, commute",
            "compounds": [
                {
                    "word": "交通",
                    "reading": "こうつう",
                    "meaning": "traffic",
                    "sentence": "ここは交通がとても便利です。",
                    "sentence_en": "The traffic/transportation here is very convenient."
                },
                {
                    "word": "通う",
                    "reading": "かよう",
                    "meaning": "to commute",
                    "sentence": "電車で大学に通っています。",
                    "sentence_en": "I commute to university by train."
                },
                {
                    "word": "通る",
                    "reading": "とおる",
                    "meaning": "to pass through",
                    "sentence": "毎朝この道を通ります。",
                    "sentence_en": "I pass through this road every morning."
                }
            ]
        },
        {
            "character": "言",
            "onyomi": "ゲン、ゴン",
            "kunyomi": "い(う)、こと",
            "meaning": "say, word",
            "compounds": [
                {
                    "word": "言葉",
                    "reading": "ことば",
                    "meaning": "word, language",
                    "sentence": "丁寧な言葉を使うようにしています。",
                    "sentence_en": "I try to use polite words."
                },
                {
                    "word": "言う",
                    "reading": "いう",
                    "meaning": "to say",
                    "sentence": "もう一度ゆっくり言ってください。",
                    "sentence_en": "Please say it slowly one more time."
                },
                {
                    "word": "方言",
                    "reading": "ほうげん",
                    "meaning": "dialect",
                    "sentence": "地方によって方言が違います。",
                    "sentence_en": "Dialects differ depending on the region."
                }
            ]
        },
        {
            "character": "理",
            "onyomi": "リ",
            "kunyomi": "",
            "meaning": "logic, arrangement, reason, justice, truth",
            "compounds": [
                {
                    "word": "理由",
                    "reading": "りゆう",
                    "meaning": "reason",
                    "sentence": "遅刻した理由を教えてください。",
                    "sentence_en": "Please tell me the reason you were late."
                },
                {
                    "word": "料理",
                    "reading": "りょうり",
                    "meaning": "cooking",
                    "sentence": "母は料理がとても上手です。",
                    "sentence_en": "My mother is very good at cooking."
                },
                {
                    "word": "無理",
                    "reading": "むり",
                    "meaning": "impossible; unreasonable",
                    "sentence": "体を壊すので無理をしないでください。",
                    "sentence_en": "Please don't overdo it, as you'll hurt your health."
                }
            ]
        },
        {
            "character": "体",
            "onyomi": "タイ",
            "kunyomi": "からだ",
            "meaning": "body, substance, object, reality",
            "compounds": [
                {
                    "word": "体",
                    "reading": "からだ",
                    "meaning": "body",
                    "sentence": "体に気をつけてお過ごしください。",
                    "sentence_en": "Please take care of your body."
                },
                {
                    "word": "体育",
                    "reading": "たいいく",
                    "meaning": "physical education",
                    "sentence": "体育の時間にバスケットボールをしました。",
                    "sentence_en": "We played basketball during PE class."
                },
                {
                    "word": "体験",
                    "reading": "たいけん",
                    "meaning": "experience",
                    "sentence": "日本で茶道を体験しました。",
                    "sentence_en": "I experienced tea ceremony in Japan."
                }
            ]
        },
        {
            "character": "田",
            "onyomi": "デン",
            "kunyomi": "た",
            "meaning": "rice field, rice paddy",
            "compounds": [
                {
                    "word": "山田",
                    "reading": "やまだ",
                    "meaning": "Yamada (surname)",
                    "sentence": "山田さんは私の日本語の先生です。",
                    "sentence_en": "Mr. Yamada is my Japanese teacher."
                },
                {
                    "word": "田舎",
                    "reading": "いなか",
                    "meaning": "countryside",
                    "sentence": "夏休みに田舎の祖父母の家へ行きます。",
                    "sentence_en": "I go to my grandparents' house in the countryside during summer break."
                },
                {
                    "word": "水田",
                    "reading": "すいでん",
                    "meaning": "paddy field",
                    "sentence": "春になると水田に水が張られます。",
                    "sentence_en": "In spring, the paddy fields are filled with water."
                }
            ]
        },
        {
            "character": "主",
            "onyomi": "シュ",
            "kunyomi": "ぬし、おも",
            "meaning": "lord, chief, master, main thing, principal",
            "compounds": [
                {
                    "word": "主人",
                    "reading": "しゅじん",
                    "meaning": "husband, master",
                    "sentence": "主人は今出張で大阪にいます。",
                    "sentence_en": "My husband is currently in Osaka on a business trip."
                },
                {
                    "word": "主に",
                    "reading": "おもに",
                    "meaning": "mainly",
                    "sentence": "この店では主に野菜を売っています。",
                    "sentence_en": "This shop mainly sells vegetables."
                },
                {
                    "word": "持ち主",
                    "reading": "もちぬし",
                    "meaning": "owner",
                    "sentence": "財布の持ち主が見つかりました。",
                    "sentence_en": "The owner of the wallet was found."
                }
            ]
        },
        {
            "character": "題",
            "onyomi": "ダイ",
            "kunyomi": "",
            "meaning": "topic, subject",
            "compounds": [
                {
                    "word": "宿題",
                    "reading": "しゅくだい",
                    "meaning": "homework",
                    "sentence": "家に帰ってからすぐ宿題をしました。",
                    "sentence_en": "I did my homework right after getting home."
                },
                {
                    "word": "問題",
                    "reading": "もんだい",
                    "meaning": "problem",
                    "sentence": "テストの問題を全部解きました。",
                    "sentence_en": "I solved all the test problems."
                },
                {
                    "word": "話題",
                    "reading": "わだい",
                    "meaning": "topic of conversation",
                    "sentence": "その映画が今クラスで話題です。",
                    "sentence_en": "That movie is a hot topic in class right now."
                }
            ]
        },
        {
            "character": "意",
            "onyomi": "イ",
            "kunyomi": "",
            "meaning": "idea, mind, heart, taste, thought",
            "compounds": [
                {
                    "word": "意見",
                    "reading": "いけん",
                    "meaning": "opinion",
                    "sentence": "会議で自分の意見を言いました。",
                    "sentence_en": "I stated my opinion at the meeting."
                },
                {
                    "word": "意味",
                    "reading": "いみ",
                    "meaning": "meaning",
                    "sentence": "この漢字の意味を調べてください。",
                    "sentence_en": "Please look up the meaning of this kanji."
                },
                {
                    "word": "注意",
                    "reading": "ちゅうい",
                    "meaning": "caution; attention",
                    "sentence": "車に注意して道を渡ってください。",
                    "sentence_en": "Please cross the road carefully watching for cars."
                }
            ]
        },
        {
            "character": "不",
            "onyomi": "フ、ブ",
            "kunyomi": "",
            "meaning": "negative, non-, bad",
            "compounds": [
                {
                    "word": "不便",
                    "reading": "ふべん",
                    "meaning": "inconvenient",
                    "sentence": "駅が遠いので少し不便です。",
                    "sentence_en": "It is a bit inconvenient because the station is far."
                },
                {
                    "word": "不安",
                    "reading": "ふあん",
                    "meaning": "anxiety; uneasy",
                    "sentence": "試験の前はいつも不安になります。",
                    "sentence_en": "I always feel anxious before an exam."
                },
                {
                    "word": "不親切",
                    "reading": "ふしんせつ",
                    "meaning": "unkind",
                    "sentence": "あの店員は少し不親切でした。",
                    "sentence_en": "That clerk was a bit unkind."
                }
            ]
        },
        {
            "character": "作",
            "onyomi": "サク、サ",
            "kunyomi": "つく(る)",
            "meaning": "make, production, prepare, build",
            "compounds": [
                {
                    "word": "作文",
                    "reading": "さくぶん",
                    "meaning": "composition",
                    "sentence": "日本語で短い作文を書きました。",
                    "sentence_en": "I wrote a short composition in Japanese."
                },
                {
                    "word": "作る",
                    "reading": "つくる",
                    "meaning": "to make",
                    "sentence": "夕飯にカレーを作りました。",
                    "sentence_en": "I made curry for dinner."
                },
                {
                    "word": "作品",
                    "reading": "さくひん",
                    "meaning": "work of art",
                    "sentence": "美術館で有名な作品を見ました。",
                    "sentence_en": "I saw famous works at the art museum."
                }
            ]
        },
        {
            "character": "用",
            "onyomi": "ヨウ",
            "kunyomi": "もち(いる)",
            "meaning": "utilize, business, service, use, employ",
            "compounds": [
                {
                    "word": "利用",
                    "reading": "りよう",
                    "meaning": "use",
                    "sentence": "図書館のパソコンを利用しました。",
                    "sentence_en": "I used the library computer."
                },
                {
                    "word": "用意",
                    "reading": "ようい",
                    "meaning": "preparation",
                    "sentence": "旅行の用意はもうできましたか。",
                    "sentence_en": "Have you finished preparing for the trip?"
                },
                {
                    "word": "用事",
                    "reading": "ようじ",
                    "meaning": "errand; business",
                    "sentence": "午後は銀行に行く用事があります。",
                    "sentence_en": "I have an errand to go to the bank in the afternoon."
                }
            ]
        },
        {
            "character": "度",
            "onyomi": "ド、タク",
            "kunyomi": "たび、た(い)",
            "meaning": "degrees, occurrence, time, counter for occurrences",
            "compounds": [
                {
                    "word": "温度",
                    "reading": "おんど",
                    "meaning": "temperature",
                    "sentence": "部屋の温度を少し上げましょう。",
                    "sentence_en": "Let's raise the room temperature a little."
                },
                {
                    "word": "今度",
                    "reading": "こんど",
                    "meaning": "next time; this time",
                    "sentence": "今度一緒に映画を見に行きませんか。",
                    "sentence_en": "Won't you go see a movie together next time?"
                },
                {
                    "word": "一度",
                    "reading": "いちど",
                    "meaning": "once",
                    "sentence": "一度日本へ行ってみたいです。",
                    "sentence_en": "I want to go to Japan once."
                }
            ]
        },
        {
            "character": "強",
            "onyomi": "キョウ、ゴウ",
            "kunyomi": "つよ(い)",
            "meaning": "strong",
            "compounds": [
                {
                    "word": "強い",
                    "reading": "つよい",
                    "meaning": "strong",
                    "sentence": "今日は風がとても強いですね。",
                    "sentence_en": "The wind is very strong today."
                },
                {
                    "word": "勉強",
                    "reading": "べんきょう",
                    "meaning": "study",
                    "sentence": "毎日図書館で勉強しています。",
                    "sentence_en": "I study at the library every day."
                },
                {
                    "word": "強力",
                    "reading": "きょうりょく",
                    "meaning": "powerful",
                    "sentence": "強力な接着剤を買いました。",
                    "sentence_en": "I bought a powerful glue."
                }
            ]
        },
        {
            "character": "公",
            "onyomi": "コウ",
            "kunyomi": "",
            "meaning": "public, prince, official, governmental",
            "compounds": [
                {
                    "word": "公園",
                    "reading": "こうえん",
                    "meaning": "park",
                    "sentence": "週末は公園を散歩します。",
                    "sentence_en": "I take a walk in the park on weekends."
                },
                {
                    "word": "公衆電話",
                    "reading": "こうしゅうでんわ",
                    "meaning": "public phone",
                    "sentence": "駅の近くに公衆電話があります。",
                    "sentence_en": "There is a public phone near the station."
                },
                {
                    "word": "公式",
                    "reading": "こうしき",
                    "meaning": "official",
                    "sentence": "公式ホームページを確認してください。",
                    "sentence_en": "Please check the official homepage."
                }
            ]
        },
        {
            "character": "持",
            "onyomi": "ジ",
            "kunyomi": "も(つ)",
            "meaning": "hold, have",
            "compounds": [
                {
                    "word": "気持ち",
                    "reading": "きもち",
                    "meaning": "feeling",
                    "sentence": "今の気持ちを言葉で表すのは難しいです。",
                    "sentence_en": "It is hard to express my current feelings in words."
                },
                {
                    "word": "持つ",
                    "reading": "もつ",
                    "meaning": "to hold; to have",
                    "sentence": "傘を持って出かけました。",
                    "sentence_en": "I went out carrying an umbrella."
                },
                {
                    "word": "持ち物",
                    "reading": "もちもの",
                    "meaning": "belongings",
                    "sentence": "試験の持ち物を確認しました。",
                    "sentence_en": "I checked the belongings needed for the exam."
                }
            ]
        },
        {
            "character": "野",
            "onyomi": "ヤ",
            "kunyomi": "の",
            "meaning": "plains, field, rustic, civilian life",
            "compounds": [
                {
                    "word": "野菜",
                    "reading": "やさい",
                    "meaning": "vegetables",
                    "sentence": "毎日新鮮な野菜を食べています。",
                    "sentence_en": "I eat fresh vegetables every day."
                },
                {
                    "word": "野球",
                    "reading": "やきゅう",
                    "meaning": "baseball",
                    "sentence": "弟は学校の野球部に入っています。",
                    "sentence_en": "My younger brother is in the school baseball club."
                },
                {
                    "word": "分野",
                    "reading": "ぶんや",
                    "meaning": "field; area",
                    "sentence": "いろいろな分野の本を読みます。",
                    "sentence_en": "I read books from various fields."
                }
            ]
        },
        {
            "character": "以",
            "onyomi": "イ",
            "kunyomi": "もっ(て)",
            "meaning": "by means of, because, in view of, compared with",
            "compounds": [
                {
                    "word": "以上",
                    "reading": "いじょう",
                    "meaning": "more than",
                    "sentence": "10人以上の学生が参加しました。",
                    "sentence_en": "More than 10 students participated."
                },
                {
                    "word": "以下",
                    "reading": "いか",
                    "meaning": "less than; below",
                    "sentence": "18歳以下は無料です。",
                    "sentence_en": "Under 18 is free."
                },
                {
                    "word": "以前",
                    "reading": "いぜん",
                    "meaning": "before; previously",
                    "sentence": "以前ここに来たことがあります。",
                    "sentence_en": "I have been here before."
                }
            ]
        },
        {
            "character": "思",
            "onyomi": "シ",
            "kunyomi": "おも(う)",
            "meaning": "think",
            "compounds": [
                {
                    "word": "思う",
                    "reading": "おもう",
                    "meaning": "to think",
                    "sentence": "明日は雨が降ると思います。",
                    "sentence_en": "I think it will rain tomorrow."
                },
                {
                    "word": "思い出す",
                    "reading": "おもいだす",
                    "meaning": "to recall; to remember",
                    "sentence": "その歌を聴くと高校時代を思い出します。",
                    "sentence_en": "Listening to that song reminds me of high school."
                },
                {
                    "word": "意思",
                    "reading": "いし",
                    "meaning": "intention; will",
                    "sentence": "自分の意思をはっきり伝えました。",
                    "sentence_en": "I clearly conveyed my intention."
                }
            ]
        },
        {
            "character": "家",
            "onyomi": "カ",
            "kunyomi": "いえ、や、うち",
            "meaning": "house, home, family, professional, expert",
            "compounds": [
                {
                    "word": "家族",
                    "reading": "かぞく",
                    "meaning": "family",
                    "sentence": "家族みんなで旅行に行きました。",
                    "sentence_en": "The whole family went on a trip."
                },
                {
                    "word": "家",
                    "reading": "いえ",
                    "meaning": "house",
                    "sentence": "駅から家まで歩いて10分です。",
                    "sentence_en": "It is a 10-minute walk from the station to my house."
                },
                {
                    "word": "作家",
                    "reading": "さっか",
                    "meaning": "author; writer",
                    "sentence": "彼女は有名な小説家です。",
                    "sentence_en": "She is a famous novelist."
                }
            ]
        },
        {
            "character": "世",
            "onyomi": "セイ、セ",
            "kunyomi": "よ",
            "meaning": "generation, world, society, public",
            "compounds": [
                {
                    "word": "世話",
                    "reading": "せわ",
                    "meaning": "care, help",
                    "sentence": "先生にはいつもお世話になっています。",
                    "sentence_en": "I am always grateful for my teacher's help."
                },
                {
                    "word": "世界",
                    "reading": "せかい",
                    "meaning": "world",
                    "sentence": "世界中を旅してみたいです。",
                    "sentence_en": "I want to travel around the world."
                },
                {
                    "word": "世紀",
                    "reading": "せいき",
                    "meaning": "century",
                    "sentence": "21世紀は情報の時代です。",
                    "sentence_en": "The 21st century is the age of information."
                }
            ]
        },
        {
            "character": "多",
            "onyomi": "タ",
            "kunyomi": "おお(い)",
            "meaning": "many, frequent, much",
            "compounds": [
                {
                    "word": "多い",
                    "reading": "おおい",
                    "meaning": "many",
                    "sentence": "東京は人がとても多いです。",
                    "sentence_en": "There are very many people in Tokyo."
                },
                {
                    "word": "多分",
                    "reading": "たぶん",
                    "meaning": "probably",
                    "sentence": "彼は多分もう帰ったと思います。",
                    "sentence_en": "I think he has probably already gone home."
                },
                {
                    "word": "多少",
                    "reading": "たしょう",
                    "meaning": "more or less; a little",
                    "sentence": "日本語が少しなら分かります。",
                    "sentence_en": "I understand a little Japanese."
                }
            ]
        },
        {
            "character": "正",
            "onyomi": "セイ、ショウ",
            "kunyomi": "ただ(しい)、まさ(に)",
            "meaning": "correct, justice, righteous",
            "compounds": [
                {
                    "word": "正しい",
                    "reading": "ただしい",
                    "meaning": "correct",
                    "sentence": "正しい答えに丸をつけてください。",
                    "sentence_en": "Please circle the correct answer."
                },
                {
                    "word": "お正月",
                    "reading": "おしょうがつ",
                    "meaning": "New Year",
                    "sentence": "お正月は実家に帰ります。",
                    "sentence_en": "I go back to my parents' home for New Year's."
                },
                {
                    "word": "正直",
                    "reading": "しょうじき",
                    "meaning": "honest",
                    "sentence": "正直に話してくれてありがとう。",
                    "sentence_en": "Thank you for speaking honestly."
                }
            ]
        },
        {
            "character": "安",
            "onyomi": "アン",
            "kunyomi": "やす(い)",
            "meaning": "safe, peaceful, cheap",
            "compounds": [
                {
                    "word": "安い",
                    "reading": "やすい",
                    "meaning": "cheap",
                    "sentence": "このスーパーは野菜が安いです。",
                    "sentence_en": "Vegetables are cheap at this supermarket."
                },
                {
                    "word": "安心",
                    "reading": "あんしん",
                    "meaning": "relief",
                    "sentence": "連絡をもらって安心しました。",
                    "sentence_en": "I felt relieved after hearing from you."
                },
                {
                    "word": "安全",
                    "reading": "あんぜん",
                    "meaning": "safety",
                    "sentence": "安全な場所へ移動してください。",
                    "sentence_en": "Please move to a safe place."
                }
            ]
        },
        {
            "character": "院",
            "onyomi": "イン",
            "kunyomi": "",
            "meaning": "institution, temple, mansion, school",
            "compounds": [
                {
                    "word": "病院",
                    "reading": "びょういん",
                    "meaning": "hospital",
                    "sentence": "風邪をひいたので病院へ行きました。",
                    "sentence_en": "I caught a cold so I went to the hospital."
                },
                {
                    "word": "大学院",
                    "reading": "だいがくいん",
                    "meaning": "graduate school",
                    "sentence": "卒業後は大学院に進みます。",
                    "sentence_en": "After graduation I will advance to graduate school."
                },
                {
                    "word": "入院",
                    "reading": "にゅういん",
                    "meaning": "hospitalization",
                    "sentence": "祖父が先週入院しました。",
                    "sentence_en": "My grandfather was hospitalized last week."
                }
            ]
        },
        {
            "character": "心",
            "onyomi": "シン",
            "kunyomi": "こころ",
            "meaning": "heart, mind, spirit",
            "compounds": [
                {
                    "word": "心配",
                    "reading": "しんぱい",
                    "meaning": "worry",
                    "sentence": "試験の結果が心配です。",
                    "sentence_en": "I am worried about the exam results."
                },
                {
                    "word": "心",
                    "reading": "こころ",
                    "meaning": "heart; mind",
                    "sentence": "優しい心を持つことが大切です。",
                    "sentence_en": "It is important to have a kind heart."
                },
                {
                    "word": "中心",
                    "reading": "ちゅうしん",
                    "meaning": "center",
                    "sentence": "町の中心に大きな駅があります。",
                    "sentence_en": "There is a big station in the center of town."
                }
            ]
        },
        {
            "character": "界",
            "onyomi": "カイ",
            "kunyomi": "",
            "meaning": "world, boundary",
            "compounds": [
                {
                    "word": "世界",
                    "reading": "せかい",
                    "meaning": "world",
                    "sentence": "世界にはいろいろな言葉があります。",
                    "sentence_en": "There are various languages in the world."
                },
                {
                    "word": "自然界",
                    "reading": "しぜんかい",
                    "meaning": "natural world",
                    "sentence": "自然界の動物を観察しました。",
                    "sentence_en": "I observed animals in the natural world."
                },
                {
                    "word": "業界",
                    "reading": "ぎょうかい",
                    "meaning": "industry",
                    "sentence": "アニメ業界で働きたいです。",
                    "sentence_en": "I want to work in the anime industry."
                }
            ]
        },
        {
            "character": "教",
            "onyomi": "キョウ",
            "kunyomi": "おし(える)、おそ(わる)",
            "meaning": "teach, faith, doctrine",
            "compounds": [
                {
                    "word": "教室",
                    "reading": "きょうしつ",
                    "meaning": "classroom",
                    "sentence": "教室で友達と話しました。",
                    "sentence_en": "I talked with my friend in the classroom."
                },
                {
                    "word": "教える",
                    "reading": "おしえる",
                    "meaning": "to teach",
                    "sentence": "先生は漢字を優しく教えてくれます。",
                    "sentence_en": "The teacher kindly teaches us kanji."
                },
                {
                    "word": "教会",
                    "reading": "きょうかい",
                    "meaning": "church",
                    "sentence": "日曜日に教会へ行きます。",
                    "sentence_en": "I go to church on Sunday."
                }
            ]
        },
        {
            "character": "文",
            "onyomi": "ブン、モン",
            "kunyomi": "ふみ",
            "meaning": "sentence, literature, style, art",
            "compounds": [
                {
                    "word": "文化",
                    "reading": "ぶんか",
                    "meaning": "culture",
                    "sentence": "日本の伝統文化が好きです。",
                    "sentence_en": "I like traditional Japanese culture."
                },
                {
                    "word": "文",
                    "reading": "ぶん",
                    "meaning": "sentence",
                    "sentence": "この文の意味が分かりません。",
                    "sentence_en": "I don't understand the meaning of this sentence."
                },
                {
                    "word": "文学",
                    "reading": "ぶんがく",
                    "meaning": "literature",
                    "sentence": "大学で日本文学を学んでいます。",
                    "sentence_en": "I study Japanese literature at university."
                }
            ]
        },
        {
            "character": "元",
            "onyomi": "ゲン、ガン",
            "kunyomi": "もと",
            "meaning": "beginning, former time, origin",
            "compounds": [
                {
                    "word": "元気",
                    "reading": "げんき",
                    "meaning": "healthy",
                    "sentence": "お元気ですか。はい、元気です。",
                    "sentence_en": "How are you? Yes, I am well."
                },
                {
                    "word": "元日",
                    "reading": "がんじつ",
                    "meaning": "New Year's Day",
                    "sentence": "元日に初詣に行きました。",
                    "sentence_en": "I went to a shrine on New Year's Day."
                },
                {
                    "word": "地元",
                    "reading": "じもと",
                    "meaning": "hometown; local area",
                    "sentence": "地元の祭りに参加しました。",
                    "sentence_en": "I participated in a local festival."
                }
            ]
        },
        {
            "character": "重",
            "onyomi": "ジュウ、チョウ",
            "kunyomi": "おも(い)、かさ(ねる)",
            "meaning": "heavy, important, esteem, respect",
            "compounds": [
                {
                    "word": "重い",
                    "reading": "おもい",
                    "meaning": "heavy",
                    "sentence": "この荷物はとても重いです。",
                    "sentence_en": "This luggage is very heavy."
                },
                {
                    "word": "重要",
                    "reading": "じゅうよう",
                    "meaning": "important",
                    "sentence": "これはとても重要な書類です。",
                    "sentence_en": "This is a very important document."
                },
                {
                    "word": "体重",
                    "reading": "たいじゅう",
                    "meaning": "body weight",
                    "sentence": "最近少し体重が増えました。",
                    "sentence_en": "My weight has increased a little recently."
                }
            ]
        },
        {
            "character": "近",
            "onyomi": "キン",
            "kunyomi": "ちか(い)",
            "meaning": "near, early, akin, tantamount",
            "compounds": [
                {
                    "word": "近く",
                    "reading": "ちかく",
                    "meaning": "nearby",
                    "sentence": "駅の近くに美味しいラーメン屋があります。",
                    "sentence_en": "There is a delicious ramen shop near the station."
                },
                {
                    "word": "最近",
                    "reading": "さいきん",
                    "meaning": "recently",
                    "sentence": "最近、忙しくて寝る時間がありません。",
                    "sentence_en": "Recently I am busy and don't have time to sleep."
                },
                {
                    "word": "近所",
                    "reading": "きんじょ",
                    "meaning": "neighborhood",
                    "sentence": "近所の人と挨拶をしました。",
                    "sentence_en": "I greeted my neighbors."
                }
            ]
        },
        {
            "character": "考",
            "onyomi": "コウ",
            "kunyomi": "かんが(える)",
            "meaning": "consider, think over",
            "compounds": [
                {
                    "word": "考える",
                    "reading": "かんがえる",
                    "meaning": "to think",
                    "sentence": "将来のことについてよく考えます。",
                    "sentence_en": "I think carefully about the future."
                },
                {
                    "word": "考え方",
                    "reading": "かんがえかた",
                    "meaning": "way of thinking",
                    "sentence": "人によって考え方が違います。",
                    "sentence_en": "Ways of thinking differ depending on the person."
                },
                {
                    "word": "参考",
                    "reading": "さんこう",
                    "meaning": "reference",
                    "sentence": "この本を参考にしてレポートを書きました。",
                    "sentence_en": "I wrote the report referring to this book."
                }
            ]
        },
        {
            "character": "画",
            "onyomi": "ガ、カク",
            "kunyomi": "かく(する)",
            "meaning": "brush-stroke, picture",
            "compounds": [
                {
                    "word": "映画",
                    "reading": "えいが",
                    "meaning": "movie",
                    "sentence": "週末に友達と映画を見ました。",
                    "sentence_en": "I watched a movie with a friend on the weekend."
                },
                {
                    "word": "計画",
                    "reading": "けいかく",
                    "meaning": "plan",
                    "sentence": "夏休みの旅行の計画を立てています。",
                    "sentence_en": "I am making plans for summer vacation travel."
                },
                {
                    "word": "画家",
                    "reading": "がか",
                    "meaning": "painter",
                    "sentence": "有名な画家の展覧会に行きました。",
                    "sentence_en": "I went to a famous painter's exhibition."
                }
            ]
        },
        {
            "character": "海",
            "onyomi": "カイ",
            "kunyomi": "うみ",
            "meaning": "sea, ocean",
            "compounds": [
                {
                    "word": "海",
                    "reading": "うみ",
                    "meaning": "sea",
                    "sentence": "夏は海で泳ぐのが楽しいです。",
                    "sentence_en": "Swimming in the sea in summer is fun."
                },
                {
                    "word": "海外",
                    "reading": "かいがい",
                    "meaning": "overseas",
                    "sentence": "来年海外へ留学したいです。",
                    "sentence_en": "I want to study abroad next year."
                },
                {
                    "word": "海岸",
                    "reading": "かいがん",
                    "meaning": "coast; beach",
                    "sentence": "海岸を散歩しながら夕日を見ました。",
                    "sentence_en": "I watched the sunset while walking along the coast."
                }
            ]
        },
        {
            "character": "売",
            "onyomi": "バイ",
            "kunyomi": "う(る)",
            "meaning": "sell",
            "compounds": [
                {
                    "word": "売る",
                    "reading": "うる",
                    "meaning": "to sell",
                    "sentence": "この店では安い服を売っています。",
                    "sentence_en": "This shop sells cheap clothes."
                },
                {
                    "word": "売り場",
                    "reading": "うりば",
                    "meaning": "sales counter",
                    "sentence": "靴売り場は3階にあります。",
                    "sentence_en": "The shoe department is on the 3rd floor."
                },
                {
                    "word": "発売",
                    "reading": "はつばい",
                    "meaning": "release for sale",
                    "sentence": "新しいゲームが来月発売されます。",
                    "sentence_en": "The new game will be released next month."
                }
            ]
        },
        {
            "character": "知",
            "onyomi": "チ",
            "kunyomi": "し(る)",
            "meaning": "know, wisdom",
            "compounds": [
                {
                    "word": "知る",
                    "reading": "しる",
                    "meaning": "to know",
                    "sentence": "彼の電話番号を知っていますか。",
                    "sentence_en": "Do you know his phone number?"
                },
                {
                    "word": "お知らせ",
                    "reading": "おしらせ",
                    "meaning": "notice; announcement",
                    "sentence": "学校から大切なお知らせがあります。",
                    "sentence_en": "There is an important notice from the school."
                },
                {
                    "word": "知識",
                    "reading": "ちしき",
                    "meaning": "knowledge",
                    "sentence": "本を読んで知識を増やしたいです。",
                    "sentence_en": "I want to read books and increase my knowledge."
                }
            ]
        },
        {
            "character": "道",
            "onyomi": "ドウ",
            "kunyomi": "みち",
            "meaning": "road-way, street, district, journey, course",
            "compounds": [
                {
                    "word": "道",
                    "reading": "みち",
                    "meaning": "road",
                    "sentence": "この道をまっすぐ行ってください。",
                    "sentence_en": "Please go straight down this road."
                },
                {
                    "word": "道具",
                    "reading": "どうぐ",
                    "meaning": "tool",
                    "sentence": "料理の道具を買い揃えました。",
                    "sentence_en": "I bought a set of cooking tools."
                },
                {
                    "word": "水道",
                    "reading": "すいどう",
                    "meaning": "water supply",
                    "sentence": "日本の水道水はそのまま飲めます。",
                    "sentence_en": "Japanese tap water can be drunk as is."
                }
            ]
        },
        {
            "character": "集",
            "onyomi": "シュウ",
            "kunyomi": "あつ(める)",
            "meaning": "gather, meet",
            "compounds": [
                {
                    "word": "集める",
                    "reading": "あつめる",
                    "meaning": "to collect",
                    "sentence": "世界の切手を集めるのが趣味です。",
                    "sentence_en": "My hobby is collecting stamps from around the world."
                },
                {
                    "word": "集まる",
                    "reading": "あつまる",
                    "meaning": "to gather",
                    "sentence": "駅前にたくさんの人が集まっています。",
                    "sentence_en": "Many people are gathering in front of the station."
                },
                {
                    "word": "集合",
                    "reading": "しゅうごう",
                    "meaning": "gathering; meeting up",
                    "sentence": "朝8時に学校に集合してください。",
                    "sentence_en": "Please gather at school at 8 a.m."
                }
            ]
        },
        {
            "character": "別",
            "onyomi": "ベツ",
            "kunyomi": "わか(れる)、わ(ける)",
            "meaning": "separate, branch off, diverge",
            "compounds": [
                {
                    "word": "特別",
                    "reading": "とくべつ",
                    "meaning": "special",
                    "sentence": "今日は特別な日なのでケーキを食べます。",
                    "sentence_en": "Today is a special day, so we will eat cake."
                },
                {
                    "word": "別れる",
                    "reading": "わかれる",
                    "meaning": "to part; to separate",
                    "sentence": "駅で友達と別れました。",
                    "sentence_en": "I parted with my friend at the station."
                },
                {
                    "word": "別に",
                    "reading": "べつに",
                    "meaning": "not particularly",
                    "sentence": "今は別に欲しいものはありません。",
                    "sentence_en": "There isn't anything I particularly want right now."
                }
            ]
        },
        {
            "character": "物",
            "onyomi": "ブツ、モツ",
            "kunyomi": "もの",
            "meaning": "thing, object, matter",
            "compounds": [
                {
                    "word": "荷物",
                    "reading": "にもつ",
                    "meaning": "luggage",
                    "sentence": "重い荷物を持ってくれてありがとう。",
                    "sentence_en": "Thank you for carrying the heavy luggage."
                },
                {
                    "word": "食べ物",
                    "reading": "たべもの",
                    "meaning": "food",
                    "sentence": "一番好きな食べ物はお寿司です。",
                    "sentence_en": "My favorite food is sushi."
                },
                {
                    "word": "買い物",
                    "reading": "かいもの",
                    "meaning": "shopping",
                    "sentence": "デパートへ買い物に行きました。",
                    "sentence_en": "I went shopping at the department store."
                }
            ]
        },
        {
            "character": "使",
            "onyomi": "シ",
            "kunyomi": "つか(う)",
            "meaning": "use, order, messenger, ambassador",
            "compounds": [
                {
                    "word": "使う",
                    "reading": "つかう",
                    "meaning": "to use",
                    "sentence": "箸を使ってご飯を食べます。",
                    "sentence_en": "I eat rice using chopsticks."
                },
                {
                    "word": "大使館",
                    "reading": "たいしかん",
                    "meaning": "embassy",
                    "sentence": "ビザをもらうために大使館へ行きました。",
                    "sentence_en": "I went to the embassy to get a visa."
                },
                {
                    "word": "使用",
                    "reading": "しよう",
                    "meaning": "use; usage",
                    "sentence": "ここは使用禁止です。",
                    "sentence_en": "Use is prohibited here."
                }
            ]
        },
        {
            "character": "品",
            "onyomi": "ヒン",
            "kunyomi": "しな",
            "meaning": "goods, refinement, dignity, article",
            "compounds": [
                {
                    "word": "作品",
                    "reading": "さくひん",
                    "meaning": "a work (of art)",
                    "sentence": "学生たちの作品が展示されています。",
                    "sentence_en": "The students' works are on display."
                },
                {
                    "word": "品物",
                    "reading": "しなもの",
                    "meaning": "goods; article",
                    "sentence": "この店の品物は質が良いです。",
                    "sentence_en": "The goods in this shop are of good quality."
                },
                {
                    "word": "食品",
                    "reading": "しょくひん",
                    "meaning": "food products",
                    "sentence": "地下に食品売り場があります。",
                    "sentence_en": "There is a food section in the basement."
                }
            ]
        },
        {
            "character": "計",
            "onyomi": "ケイ",
            "kunyomi": "はか(る)",
            "meaning": "plot, plan, scheme, measure",
            "compounds": [
                {
                    "word": "時計",
                    "reading": "とけい",
                    "meaning": "clock, watch",
                    "sentence": "新しい腕時計を買いました。",
                    "sentence_en": "I bought a new wristwatch."
                },
                {
                    "word": "計画",
                    "reading": "けいかく",
                    "meaning": "plan",
                    "sentence": "旅行の計画を立てるのは楽しいです。",
                    "sentence_en": "Making travel plans is fun."
                },
                {
                    "word": "計算",
                    "reading": "けいさん",
                    "meaning": "calculation",
                    "sentence": "電卓を使って計算しました。",
                    "sentence_en": "I calculated using a calculator."
                }
            ]
        },
        {
            "character": "死",
            "onyomi": "シ",
            "kunyomi": "し(ぬ)",
            "meaning": "death, die",
            "compounds": [
                {
                    "word": "死ぬ",
                    "reading": "しぬ",
                    "meaning": "to die",
                    "sentence": "ペットの犬が去年死にました。",
                    "sentence_en": "My pet dog died last year."
                },
                {
                    "word": "必死",
                    "reading": "ひっし",
                    "meaning": "desperate; frantic",
                    "sentence": "合格するために必死で勉強しました。",
                    "sentence_en": "I studied desperately in order to pass."
                },
                {
                    "word": "死亡",
                    "reading": "しぼう",
                    "meaning": "death",
                    "sentence": "事故で死亡する人が減りました。",
                    "sentence_en": "The number of people dying in accidents has decreased."
                }
            ]
        },
        {
            "character": "特",
            "onyomi": "トク",
            "kunyomi": "",
            "meaning": "special",
            "compounds": [
                {
                    "word": "特急",
                    "reading": "とっきゅう",
                    "meaning": "limited express",
                    "sentence": "特急電車に乗れば1時間で着きます。",
                    "sentence_en": "If you take the limited express train, you'll arrive in 1 hour."
                },
                {
                    "word": "特に",
                    "reading": "とくに",
                    "meaning": "especially",
                    "sentence": "日本料理の中で特に天ぷらが好きです。",
                    "sentence_en": "Among Japanese foods, I especially like tempura."
                },
                {
                    "word": "特別",
                    "reading": "とくべつ",
                    "meaning": "special",
                    "sentence": "誕生日に特別なプレゼントをもらいました。",
                    "sentence_en": "I received a special present for my birthday."
                }
            ]
        },
        {
            "character": "私",
            "onyomi": "シ",
            "kunyomi": "わたくし、わたし",
            "meaning": "private, I, me",
            "compounds": [
                {
                    "word": "私",
                    "reading": "わたし",
                    "meaning": "I, me",
                    "sentence": "私の名前は田中です。",
                    "sentence_en": "My name is Tanaka."
                },
                {
                    "word": "私立",
                    "reading": "しりつ",
                    "meaning": "private (institution)",
                    "sentence": "妹は私立の高校に通っています。",
                    "sentence_en": "My younger sister attends a private high school."
                },
                {
                    "word": "私生活",
                    "reading": "しせいかつ",
                    "meaning": "private life",
                    "sentence": "仕事と私生活を分けています。",
                    "sentence_en": "I separate work and private life."
                }
            ]
        },
        {
            "character": "始",
            "onyomi": "シ",
            "kunyomi": "はじ(める)",
            "meaning": "commence, begin",
            "compounds": [
                {
                    "word": "始める",
                    "reading": "はじめる",
                    "meaning": "to begin",
                    "sentence": "来月から日本語の勉強を始めます。",
                    "sentence_en": "I will start studying Japanese next month."
                },
                {
                    "word": "始まる",
                    "reading": "はじまる",
                    "meaning": "to start (intransitive)",
                    "sentence": "授業は9時に始まります。",
                    "sentence_en": "Class starts at 9 o'clock."
                },
                {
                    "word": "開始",
                    "reading": "かいし",
                    "meaning": "start",
                    "sentence": "会議を開始します。",
                    "sentence_en": "We will start the meeting."
                }
            ]
        },
        {
            "character": "朝",
            "onyomi": "チョウ",
            "kunyomi": "あさ",
            "meaning": "morning",
            "compounds": [
                {
                    "word": "朝",
                    "reading": "あさ",
                    "meaning": "morning",
                    "sentence": "朝早く起きて散歩をしました。",
                    "sentence_en": "I woke up early in the morning and took a walk."
                },
                {
                    "word": "朝ご飯",
                    "reading": "あさごはん",
                    "meaning": "breakfast",
                    "sentence": "毎朝7時に朝ご飯を食べます。",
                    "sentence_en": "I eat breakfast at 7 every morning."
                },
                {
                    "word": "今朝",
                    "reading": "けさ",
                    "meaning": "this morning",
                    "sentence": "今朝はとても寒かったですね。",
                    "sentence_en": "It was very cold this morning, wasn't it?"
                }
            ]
        },
        {
            "character": "運",
            "onyomi": "ウン",
            "kunyomi": "はこ(ぶ)",
            "meaning": "carry, luck, destiny, fate, transport",
            "compounds": [
                {
                    "word": "運動",
                    "reading": "うんどう",
                    "meaning": "exercise",
                    "sentence": "健康のために運動をしています。",
                    "sentence_en": "I exercise for my health."
                },
                {
                    "word": "運転",
                    "reading": "うんてん",
                    "meaning": "driving",
                    "sentence": "父は車の運転が上手です。",
                    "sentence_en": "My father is good at driving a car."
                },
                {
                    "word": "運ぶ",
                    "reading": "はこぶ",
                    "meaning": "to carry",
                    "sentence": "机を隣の部屋へ運びました。",
                    "sentence_en": "I carried the desk to the next room."
                }
            ]
        },
        {
            "character": "終",
            "onyomi": "シュウ",
            "kunyomi": "お(わる)",
            "meaning": "end, finish",
            "compounds": [
                {
                    "word": "終わる",
                    "reading": "おわる",
                    "meaning": "to end",
                    "sentence": "仕事は5時に終わります。",
                    "sentence_en": "Work finishes at 5 o'clock."
                },
                {
                    "word": "終点",
                    "reading": "しゅうてん",
                    "meaning": "last stop; terminus",
                    "sentence": "この電車は東京が終点です。",
                    "sentence_en": "Tokyo is the final stop for this train."
                },
                {
                    "word": "最終",
                    "reading": "さいしゅう",
                    "meaning": "last; final",
                    "sentence": "最終電車に乗り遅れました。",
                    "sentence_en": "I missed the last train."
                }
            ]
        },
        {
            "character": "台",
            "onyomi": "ダイ、タイ",
            "kunyomi": "うてな",
            "meaning": "pedestal, a stand, counter for machines and vehicles",
            "compounds": [
                {
                    "word": "台所",
                    "reading": "だいどころ",
                    "meaning": "kitchen",
                    "sentence": "母が台所で料理を作っています。",
                    "sentence_en": "My mother is cooking in the kitchen."
                },
                {
                    "word": "台風",
                    "reading": "たいふう",
                    "meaning": "typhoon",
                    "sentence": "大きな台風が近づいています。",
                    "sentence_en": "A big typhoon is approaching."
                },
                {
                    "word": "一台",
                    "reading": "いちだい",
                    "meaning": "one (machine/vehicle)",
                    "sentence": "自転車を一台買いました。",
                    "sentence_en": "I bought one bicycle."
                }
            ]
        },
        {
            "character": "広",
            "onyomi": "コウ",
            "kunyomi": "ひろ(い)",
            "meaning": "wide, broad, spacious",
            "compounds": [
                {
                    "word": "広い",
                    "reading": "ひろい",
                    "meaning": "wide",
                    "sentence": "この部屋はとても広くてきれいです。",
                    "sentence_en": "This room is very spacious and clean."
                },
                {
                    "word": "広場",
                    "reading": "ひろば",
                    "meaning": "plaza; open square",
                    "sentence": "駅前の広場でお祭りがあります。",
                    "sentence_en": "There is a festival at the plaza in front of the station."
                },
                {
                    "word": "広がる",
                    "reading": "ひろがる",
                    "meaning": "to spread",
                    "sentence": "美しい景色が目の前に広がっています。",
                    "sentence_en": "A beautiful view spreads out before my eyes."
                }
            ]
        },
        {
            "character": "住",
            "onyomi": "ジュウ、チュウ",
            "kunyomi": "す(む)",
            "meaning": "dwell, reside, live, inhabit",
            "compounds": [
                {
                    "word": "住所",
                    "reading": "じゅうしょ",
                    "meaning": "address",
                    "sentence": "紙にあなたの住所を書いてください。",
                    "sentence_en": "Please write your address on the paper."
                },
                {
                    "word": "住む",
                    "reading": "すむ",
                    "meaning": "to live",
                    "sentence": "私は大阪に住んでいます。",
                    "sentence_en": "I live in Osaka."
                },
                {
                    "word": "住民",
                    "reading": "じゅうみん",
                    "meaning": "residents",
                    "sentence": "町の住民が公園を掃除しました。",
                    "sentence_en": "The town residents cleaned the park."
                }
            ]
        },
        {
            "character": "無",
            "onyomi": "ム、ブ",
            "kunyomi": "な(い)",
            "meaning": "nothingness, none, nothing, nil, not",
            "compounds": [
                {
                    "word": "無理",
                    "reading": "むり",
                    "meaning": "impossible",
                    "sentence": "今日は仕事が多くて行くのは無理です。",
                    "sentence_en": "I have a lot of work today so it's impossible to go."
                },
                {
                    "word": "無料",
                    "reading": "むりょう",
                    "meaning": "free of charge",
                    "sentence": "この美術館は学生は無料です。",
                    "sentence_en": "This art museum is free for students."
                },
                {
                    "word": "無い",
                    "reading": "ない",
                    "meaning": "not exist; none",
                    "sentence": "時間が全くありません。",
                    "sentence_en": "I have no time at all."
                }
            ]
        },
        {
            "character": "真",
            "onyomi": "シン",
            "kunyomi": "ま、まこと",
            "meaning": "true, reality, Buddhist sect",
            "compounds": [
                {
                    "word": "写真",
                    "reading": "しゃしん",
                    "meaning": "photograph",
                    "sentence": "旅行でたくさん写真を撮りました。",
                    "sentence_en": "I took many photos on my trip."
                },
                {
                    "word": "真ん中",
                    "reading": "まんなか",
                    "meaning": "middle; center",
                    "sentence": "机の真ん中に花を置きました。",
                    "sentence_en": "I put flowers in the middle of the desk."
                },
                {
                    "word": "真冬",
                    "reading": "まふゆ",
                    "meaning": "midwinter",
                    "sentence": "真冬はとても寒くなります。",
                    "sentence_en": "It gets very cold in midwinter."
                }
            ]
        },
        {
            "character": "有",
            "onyomi": "ユウ、ウ",
            "kunyomi": "あ(る)",
            "meaning": "possess, have, exist, happen",
            "compounds": [
                {
                    "word": "有名",
                    "reading": "ゆうめい",
                    "meaning": "famous",
                    "sentence": "富士山は世界中で有名です。",
                    "sentence_en": "Mt. Fuji is famous around the world."
                },
                {
                    "word": "有料",
                    "reading": "ゆうりょう",
                    "meaning": "paid; fee-charging",
                    "sentence": "この駐車場は有料です。",
                    "sentence_en": "This parking lot requires a fee."
                },
                {
                    "word": "有する",
                    "reading": "ゆうする",
                    "meaning": "to possess",
                    "sentence": "豊かな自然を有しています。",
                    "sentence_en": "It possesses rich nature."
                }
            ]
        },
        {
            "character": "口",
            "onyomi": "コウ",
            "kunyomi": "くち",
            "meaning": "mouth",
            "compounds": [
                {
                    "word": "出口",
                    "reading": "でぐち",
                    "meaning": "exit",
                    "sentence": "東の出口で待ち合わせましょう。",
                    "sentence_en": "Let's meet at the east exit."
                },
                {
                    "word": "入口",
                    "reading": "いりぐち",
                    "meaning": "entrance",
                    "sentence": "入口の近くに傘立てがあります。",
                    "sentence_en": "There is an umbrella stand near the entrance."
                },
                {
                    "word": "人口",
                    "reading": "じんこう",
                    "meaning": "population",
                    "sentence": "日本の人口は減少しています。",
                    "sentence_en": "Japan's population is decreasing."
                }
            ]
        },
        {
            "character": "少",
            "onyomi": "ショウ",
            "kunyomi": "すく(ない)、すこ(し)",
            "meaning": "few, little",
            "compounds": [
                {
                    "word": "少し",
                    "reading": "すこし",
                    "meaning": "a little",
                    "sentence": "日本語が少し話せます。",
                    "sentence_en": "I can speak a little Japanese."
                },
                {
                    "word": "少ない",
                    "reading": "すくない",
                    "meaning": "few",
                    "sentence": "今日はお客さんが少ないです。",
                    "sentence_en": "There are few customers today."
                },
                {
                    "word": "少年",
                    "reading": "しょうねん",
                    "meaning": "boy",
                    "sentence": "公園で少年がサッカーをしています。",
                    "sentence_en": "A boy is playing soccer in the park."
                }
            ]
        },
        {
            "character": "町",
            "onyomi": "チョウ",
            "kunyomi": "まち",
            "meaning": "town, village, block, street",
            "compounds": [
                {
                    "word": "町",
                    "reading": "まち",
                    "meaning": "town",
                    "sentence": "私の町はとても静かです。",
                    "sentence_en": "My town is very quiet."
                },
                {
                    "word": "町長",
                    "reading": "ちょうちょう",
                    "meaning": "town mayor",
                    "sentence": "町長が新しい計画を発表しました。",
                    "sentence_en": "The town mayor announced a new plan."
                },
                {
                    "word": "下町",
                    "reading": "したまち",
                    "meaning": "downtown; old town",
                    "sentence": "東京の下町を散歩しました。",
                    "sentence_en": "I walked around Tokyo's old town."
                }
            ]
        },
        {
            "character": "料",
            "onyomi": "リョウ",
            "kunyomi": "",
            "meaning": "fee, materials",
            "compounds": [
                {
                    "word": "料金",
                    "reading": "りょうきん",
                    "meaning": "fee",
                    "sentence": "入場料金は500円です。",
                    "sentence_en": "The admission fee is 500 yen."
                },
                {
                    "word": "料理",
                    "reading": "りょうり",
                    "meaning": "cooking",
                    "sentence": "日本料理の中で寿司が好きです。",
                    "sentence_en": "Among Japanese dishes, I like sushi."
                },
                {
                    "word": "材料",
                    "reading": "ざいりょう",
                    "meaning": "ingredients",
                    "sentence": "スーパーで料理の材料を買いました。",
                    "sentence_en": "I bought cooking ingredients at the supermarket."
                }
            ]
        },
        {
            "character": "工",
            "onyomi": "コウ、ク、グ",
            "kunyomi": "",
            "meaning": "craft, construction",
            "compounds": [
                {
                    "word": "工場",
                    "reading": "こうじょう",
                    "meaning": "factory",
                    "sentence": "兄は自動車工場で働いています。",
                    "sentence_en": "My older brother works at an automobile factory."
                },
                {
                    "word": "工事",
                    "reading": "こうじ",
                    "meaning": "construction",
                    "sentence": "家の前で道路工事をしています。",
                    "sentence_en": "There is road construction in front of my house."
                },
                {
                    "word": "大工",
                    "reading": "だいく",
                    "meaning": "carpenter",
                    "sentence": "大工さんが家を建てています。",
                    "sentence_en": "The carpenter is building a house."
                }
            ]
        },
        {
            "character": "建",
            "onyomi": "ケン、コン",
            "kunyomi": "た(てる)",
            "meaning": "build",
            "compounds": [
                {
                    "word": "建物",
                    "reading": "たてもの",
                    "meaning": "building",
                    "sentence": "駅前に高い建物が増えました。",
                    "sentence_en": "Tall buildings have increased in front of the station."
                },
                {
                    "word": "建てる",
                    "reading": "たてる",
                    "meaning": "to build",
                    "sentence": "来年新しい家を建てる予定です。",
                    "sentence_en": "I plan to build a new house next year."
                },
                {
                    "word": "建築",
                    "reading": "けんちく",
                    "meaning": "architecture",
                    "sentence": "大学で建築を勉強しています。",
                    "sentence_en": "I am studying architecture at university."
                }
            ]
        },
        {
            "character": "空",
            "onyomi": "クウ",
            "kunyomi": "そら、から、あ(く)、す(く)、むな(しい)",
            "meaning": "empty, sky, void, vacant, vacuum",
            "compounds": [
                {
                    "word": "空港",
                    "reading": "くうこう",
                    "meaning": "airport",
                    "sentence": "友達を空港まで迎えに行きました。",
                    "sentence_en": "I went to pick up my friend at the airport."
                },
                {
                    "word": "空",
                    "reading": "そら",
                    "meaning": "sky",
                    "sentence": "今日の空はとても青いです。",
                    "sentence_en": "Today's sky is very blue."
                },
                {
                    "word": "空気",
                    "reading": "くうき",
                    "meaning": "air",
                    "sentence": "山の空気はおいしいです。",
                    "sentence_en": "The mountain air is fresh."
                }
            ]
        },
        {
            "character": "急",
            "onyomi": "キュウ",
            "kunyomi": "いそ(ぐ)",
            "meaning": "hurry, emergency, sudden, steep",
            "compounds": [
                {
                    "word": "急ぐ",
                    "reading": "いそぐ",
                    "meaning": "to hurry",
                    "sentence": "時間がないので急いでください。",
                    "sentence_en": "There is no time, so please hurry."
                },
                {
                    "word": "急に",
                    "reading": "きゅうに",
                    "meaning": "suddenly",
                    "sentence": "急に雨が降り始めました。",
                    "sentence_en": "It suddenly started raining."
                },
                {
                    "word": "急行",
                    "reading": "きゅうこう",
                    "meaning": "express train",
                    "sentence": "急行電車に乗りました。",
                    "sentence_en": "I rode the express train."
                }
            ]
        },
        {
            "character": "止",
            "onyomi": "シ",
            "kunyomi": "と(まる)、とど(まる)、や(める)、よ(す)",
            "meaning": "stop, halt",
            "compounds": [
                {
                    "word": "止まる",
                    "reading": "とまる",
                    "meaning": "to stop",
                    "sentence": "この電車は次の駅に止まります。",
                    "sentence_en": "This train stops at the next station."
                },
                {
                    "word": "止める",
                    "reading": "とめる",
                    "meaning": "to stop (something)",
                    "sentence": "駐車場に車を止めました。",
                    "sentence_en": "I parked the car in the parking lot."
                },
                {
                    "word": "中止",
                    "reading": "ちゅうし",
                    "meaning": "cancellation",
                    "sentence": "雨のため試合は中止になりました。",
                    "sentence_en": "The match was cancelled due to rain."
                }
            ]
        },
        {
            "character": "送",
            "onyomi": "ソウ",
            "kunyomi": "おく(る)",
            "meaning": "escort, send",
            "compounds": [
                {
                    "word": "送る",
                    "reading": "おくる",
                    "meaning": "to send",
                    "sentence": "友達にメールを送りました。",
                    "sentence_en": "I sent an email to my friend."
                },
                {
                    "word": "見送る",
                    "reading": "みおくる",
                    "meaning": "to see off",
                    "sentence": "空港で家族を見送りました。",
                    "sentence_en": "I saw my family off at the airport."
                },
                {
                    "word": "送料",
                    "reading": "そうりょう",
                    "meaning": "shipping fee",
                    "sentence": "この商品は送料が無料です。",
                    "sentence_en": "Shipping is free for this product."
                }
            ]
        },
        {
            "character": "切",
            "onyomi": "セツ、サイ",
            "kunyomi": "き(る)",
            "meaning": "cut, cutoff, be sharp",
            "compounds": [
                {
                    "word": "大切",
                    "reading": "たいせつ",
                    "meaning": "important",
                    "sentence": "家族との時間はとても大切です。",
                    "sentence_en": "Time with family is very important."
                },
                {
                    "word": "切る",
                    "reading": "きる",
                    "meaning": "to cut",
                    "sentence": "はさみで紙を切りました。",
                    "sentence_en": "I cut the paper with scissors."
                },
                {
                    "word": "切手",
                    "reading": "きって",
                    "meaning": "postage stamp",
                    "sentence": "郵便局で切手を買いました。",
                    "sentence_en": "I bought stamps at the post office."
                }
            ]
        },
        {
            "character": "転",
            "onyomi": "テン",
            "kunyomi": "ころ(がる)",
            "meaning": "revolve, turn around, change",
            "compounds": [
                {
                    "word": "運転",
                    "reading": "うんてん",
                    "meaning": "driving",
                    "sentence": "毎日車を運転して通勤します。",
                    "sentence_en": "I drive a car to commute every day."
                },
                {
                    "word": "自転車",
                    "reading": "じてんしゃ",
                    "meaning": "bicycle",
                    "sentence": "駅の前に自転車を止めました。",
                    "sentence_en": "I parked my bicycle in front of the station."
                },
                {
                    "word": "転ぶ",
                    "reading": "ころぶ",
                    "meaning": "to fall down",
                    "sentence": "雪で滑って転んでしまいました。",
                    "sentence_en": "I slipped on the snow and fell down."
                }
            ]
        },
        {
            "character": "研",
            "onyomi": "ケン",
            "kunyomi": "と(ぐ)",
            "meaning": "polish, study of, sharpen",
            "compounds": [
                {
                    "word": "研究",
                    "reading": "けんきゅう",
                    "meaning": "research",
                    "sentence": "大学で日本の歴史を研究しています。",
                    "sentence_en": "I am researching Japanese history at university."
                },
                {
                    "word": "研修",
                    "reading": "けんしゅう",
                    "meaning": "training",
                    "sentence": "来週から新入社員の研修があります。",
                    "sentence_en": "New employee training starts next week."
                },
                {
                    "word": "研ぐ",
                    "reading": "とぐ",
                    "meaning": "to sharpen; to wash (rice)",
                    "sentence": "夕飯のためにお米を研ぎました。",
                    "sentence_en": "I washed the rice for dinner."
                }
            ]
        },
        {
            "character": "足",
            "onyomi": "ソク",
            "kunyomi": "あし、た(りる)",
            "meaning": "leg, foot, be sufficient",
            "compounds": [
                {
                    "word": "足",
                    "reading": "あし",
                    "meaning": "foot, leg",
                    "sentence": "たくさん歩いたので足が痛いです。",
                    "sentence_en": "My feet hurt because I walked a lot."
                },
                {
                    "word": "足りる",
                    "reading": "たりる",
                    "meaning": "to be sufficient",
                    "sentence": "お金が足りるかどうか心配です。",
                    "sentence_en": "I am worried whether the money will be enough."
                },
                {
                    "word": "遠足",
                    "reading": "えんそく",
                    "meaning": "excursion; field trip",
                    "sentence": "来週、小学校の遠足があります。",
                    "sentence_en": "There is an elementary school field trip next week."
                }
            ]
        },
        {
            "character": "究",
            "onyomi": "キュウ",
            "kunyomi": "",
            "meaning": "research, study",
            "compounds": [
                {
                    "word": "研究所",
                    "reading": "けんきゅうじょ",
                    "meaning": "research institute",
                    "sentence": "父は科学研究所で働いています。",
                    "sentence_en": "My father works at a science research institute."
                },
                {
                    "word": "研究",
                    "reading": "けんきゅう",
                    "meaning": "research",
                    "sentence": "毎日実験をして研究を進めています。",
                    "sentence_en": "I conduct experiments every day to advance my research."
                },
                {
                    "word": "研究者",
                    "reading": "けんきゅうしゃ",
                    "meaning": "researcher",
                    "sentence": "将来は医学の研究者になりたいです。",
                    "sentence_en": "In the future, I want to become a medical researcher."
                }
            ]
        },
        {
            "character": "楽",
            "onyomi": "ガク、ラク",
            "kunyomi": "たの(しい)",
            "meaning": "music, comfort, ease",
            "compounds": [
                {
                    "word": "楽しい",
                    "reading": "たのしい",
                    "meaning": "fun",
                    "sentence": "友達と過ごす時間はとても楽しいです。",
                    "sentence_en": "Time spent with friends is very fun."
                },
                {
                    "word": "音楽",
                    "reading": "おんがく",
                    "meaning": "music",
                    "sentence": "寝る前に静かな音楽を聴きます。",
                    "sentence_en": "I listen to quiet music before sleeping."
                },
                {
                    "word": "楽",
                    "reading": "らく",
                    "meaning": "comfortable; easy",
                    "sentence": "この靴は軽くて歩くのが楽です。",
                    "sentence_en": "These shoes are light and comfortable to walk in."
                }
            ]
        },
        {
            "character": "起",
            "onyomi": "キ",
            "kunyomi": "お(きる)、おこ(す)",
            "meaning": "wake up, get up; rouse",
            "compounds": [
                {
                    "word": "起きる",
                    "reading": "おきる",
                    "meaning": "to get up",
                    "sentence": "毎朝6時半に起きます。",
                    "sentence_en": "I wake up at 6:30 every morning."
                },
                {
                    "word": "起こす",
                    "reading": "おこす",
                    "meaning": "to wake someone up",
                    "sentence": "7時に私を起こしてください。",
                    "sentence_en": "Please wake me up at 7 o'clock."
                },
                {
                    "word": "起こる",
                    "reading": "おこる",
                    "meaning": "to happen",
                    "sentence": "昨日駅の近くで事故が起こりました。",
                    "sentence_en": "An accident happened near the station yesterday."
                }
            ]
        },
        {
            "character": "着",
            "onyomi": "チャク",
            "kunyomi": "き(る)、つ(く)",
            "meaning": "arrive, wear, counter for suits of clothing",
            "compounds": [
                {
                    "word": "着く",
                    "reading": "つく",
                    "meaning": "to arrive",
                    "sentence": "飛行機は午後3時に東京に着きます。",
                    "sentence_en": "The airplane arrives in Tokyo at 3 p.m."
                },
                {
                    "word": "着る",
                    "reading": "きる",
                    "meaning": "to wear",
                    "sentence": "寒いのでコートを着て出かけます。",
                    "sentence_en": "It's cold, so I will put on a coat and go out."
                },
                {
                    "word": "着物",
                    "reading": "きもの",
                    "meaning": "kimono",
                    "sentence": "お正月に着物を着ました。",
                    "sentence_en": "I wore a kimono on New Year's."
                }
            ]
        },
        {
            "character": "店",
            "onyomi": "テン",
            "kunyomi": "みせ",
            "meaning": "store, shop",
            "compounds": [
                {
                    "word": "店",
                    "reading": "みせ",
                    "meaning": "shop",
                    "sentence": "この店のパンはとても美味しいです。",
                    "sentence_en": "The bread at this shop is very delicious."
                },
                {
                    "word": "店員",
                    "reading": "てんいん",
                    "meaning": "shop clerk",
                    "sentence": "店員さんが親切に教えてくれました。",
                    "sentence_en": "The shop clerk kindly showed me."
                },
                {
                    "word": "喫茶店",
                    "reading": "きっさてん",
                    "meaning": "coffee shop",
                    "sentence": "駅前の喫茶店でコーヒーを飲みました。",
                    "sentence_en": "I drank coffee at a coffee shop in front of the station."
                }
            ]
        },
        {
            "character": "病",
            "onyomi": "ビョウ",
            "kunyomi": "や(む)",
            "meaning": "ill, sick",
            "compounds": [
                {
                    "word": "病気",
                    "reading": "びょうき",
                    "meaning": "sickness",
                    "sentence": "病気にならないように気をつけています。",
                    "sentence_en": "I am careful not to get sick."
                },
                {
                    "word": "病院",
                    "reading": "びょういん",
                    "meaning": "hospital",
                    "sentence": "病院に行って薬をもらいました。",
                    "sentence_en": "I went to the hospital and got medicine."
                },
                {
                    "word": "重病",
                    "reading": "じゅうびょう",
                    "meaning": "serious illness",
                    "sentence": "祖父は重病でしたが元気になりました。",
                    "sentence_en": "My grandfather had a serious illness, but he recovered."
                }
            ]
        },
        {
            "character": "質",
            "onyomi": "シツ、シチ",
            "kunyomi": "たち、ただ(す)",
            "meaning": "substance, quality, matter, temperament",
            "compounds": [
                {
                    "word": "質問",
                    "reading": "しつもん",
                    "meaning": "question",
                    "sentence": "分からないことがあれば質問してください。",
                    "sentence_en": "If there is anything you don't understand, please ask."
                },
                {
                    "word": "品質",
                    "reading": "ひんしつ",
                    "meaning": "quality",
                    "sentence": "日本の製品は品質が良いです。",
                    "sentence_en": "Japanese products have good quality."
                },
                {
                    "word": "素質",
                    "reading": "そしつ",
                    "meaning": "talent; aptitude",
                    "sentence": "彼には音楽の素質があります。",
                    "sentence_en": "He has talent for music."
                }
            ]
        },
        {
            "character": "待",
            "onyomi": "タイ",
            "kunyomi": "ま(つ)",
            "meaning": "wait",
            "compounds": [
                {
                    "word": "待つ",
                    "reading": "まつ",
                    "meaning": "to wait",
                    "sentence": "駅の改札の前で待っています。",
                    "sentence_en": "I am waiting in front of the station ticket gate."
                },
                {
                    "word": "待合室",
                    "reading": "まちあいしつ",
                    "meaning": "waiting room",
                    "sentence": "病院の待合室で本を読みました。",
                    "sentence_en": "I read a book in the hospital waiting room."
                },
                {
                    "word": "招待",
                    "reading": "しょうたい",
                    "meaning": "invitation",
                    "sentence": "友達の結婚式に招待されました。",
                    "sentence_en": "I was invited to my friend's wedding."
                }
            ]
        },
        {
            "character": "試",
            "onyomi": "シ",
            "kunyomi": "こころ(みる)、ため(す)",
            "meaning": "try, attempt, test, experiment",
            "compounds": [
                {
                    "word": "試験",
                    "reading": "しけん",
                    "meaning": "exam",
                    "sentence": "来月JLPTの試験を受けます。",
                    "sentence_en": "I will take the JLPT exam next month."
                },
                {
                    "word": "試す",
                    "reading": "ためす",
                    "meaning": "to try",
                    "sentence": "新しい方法を試してみました。",
                    "sentence_en": "I tried a new method."
                },
                {
                    "word": "試合",
                    "reading": "しあい",
                    "meaning": "match; game",
                    "sentence": "日曜日にサッカーの試合があります。",
                    "sentence_en": "There is a soccer match on Sunday."
                }
            ]
        },
        {
            "character": "族",
            "onyomi": "ゾク",
            "kunyomi": "",
            "meaning": "family, tribe",
            "compounds": [
                {
                    "word": "家族",
                    "reading": "かぞく",
                    "meaning": "family",
                    "sentence": "私の家族は4人です。",
                    "sentence_en": "There are 4 people in my family."
                },
                {
                    "word": "民族",
                    "reading": "みんぞく",
                    "meaning": "ethnic group",
                    "sentence": "いろいろな民族の文化を学びたいです。",
                    "sentence_en": "I want to learn about cultures of various ethnic groups."
                },
                {
                    "word": "水族館",
                    "reading": "すいぞくかん",
                    "meaning": "aquarium",
                    "sentence": "週末に水族館へイルカを見に行きます。",
                    "sentence_en": "I will go to the aquarium to see dolphins on the weekend."
                }
            ]
        },
        {
            "character": "銀",
            "onyomi": "ギン",
            "kunyomi": "",
            "meaning": "silver",
            "compounds": [
                {
                    "word": "銀行",
                    "reading": "ぎんこう",
                    "meaning": "bank",
                    "sentence": "銀行でお金を下ろしました。",
                    "sentence_en": "I withdrew money at the bank."
                },
                {
                    "word": "銀色",
                    "reading": "ぎんいろ",
                    "meaning": "silver color",
                    "sentence": "銀色の時計を買いました。",
                    "sentence_en": "I bought a silver-colored watch."
                },
                {
                    "word": "水銀",
                    "reading": "すいぎん",
                    "meaning": "mercury",
                    "sentence": "古い体温計には水銀が使われていました。",
                    "sentence_en": "Mercury was used in old thermometers."
                }
            ]
        },
        {
            "character": "早",
            "onyomi": "ソウ、サッ",
            "kunyomi": "はや(い)、はや(まる)、はや(める)",
            "meaning": "early, quick, fast, speedy",
            "compounds": [
                {
                    "word": "早い",
                    "reading": "はやい",
                    "meaning": "early",
                    "sentence": "明日は朝早いのでもう寝ます。",
                    "sentence_en": "I have an early morning tomorrow, so I'm going to sleep now."
                },
                {
                    "word": "早起き",
                    "reading": "はやおき",
                    "meaning": "early rising",
                    "sentence": "早起きは三文の徳と言います。",
                    "sentence_en": "They say the early bird catches the worm."
                },
                {
                    "word": "早速",
                    "reading": "さっそく",
                    "meaning": "immediately; right away",
                    "sentence": "家に帰ったら早速やってみます。",
                    "sentence_en": "I will try it right away when I get home."
                }
            ]
        },
        {
            "character": "映",
            "onyomi": "エイ",
            "kunyomi": "うつ(る)、は(える)",
            "meaning": "reflect, projection (as in 映画 movie)",
            "compounds": [
                {
                    "word": "映画",
                    "reading": "えいが",
                    "meaning": "movie",
                    "sentence": "昨夜面白い映画を見ました。",
                    "sentence_en": "I watched an interesting movie last night."
                },
                {
                    "word": "映画館",
                    "reading": "えいがかん",
                    "meaning": "movie theater",
                    "sentence": "駅の近くに新しい映画館ができました。",
                    "sentence_en": "A new movie theater opened near the station."
                },
                {
                    "word": "映る",
                    "reading": "うつる",
                    "meaning": "to be reflected",
                    "sentence": "湖にきれいな山が映っています。",
                    "sentence_en": "The beautiful mountain is reflected in the lake."
                }
            ]
        },
        {
            "character": "親",
            "onyomi": "シン",
            "kunyomi": "おや、した(しい)、した(しむ)",
            "meaning": "parent, intimate",
            "compounds": [
                {
                    "word": "親切",
                    "reading": "しんせつ",
                    "meaning": "kind",
                    "sentence": "日本人はとても親切だと思います。",
                    "sentence_en": "I think Japanese people are very kind."
                },
                {
                    "word": "両親",
                    "reading": "りょうしん",
                    "meaning": "parents",
                    "sentence": "両親は今、北海道に住んでいます。",
                    "sentence_en": "My parents currently live in Hokkaido."
                },
                {
                    "word": "親しい",
                    "reading": "したしい",
                    "meaning": "close; intimate",
                    "sentence": "親しい友達と食事に行きました。",
                    "sentence_en": "I went out for a meal with a close friend."
                }
            ]
        },
        {
            "character": "験",
            "onyomi": "ケン、ゲン",
            "kunyomi": "",
            "meaning": "effect, testing, verification, experience",
            "compounds": [
                {
                    "word": "経験",
                    "reading": "けいけん",
                    "meaning": "experience",
                    "sentence": "日本での生活はとても良い経験になりました。",
                    "sentence_en": "Living in Japan was a very good experience."
                },
                {
                    "word": "試験",
                    "reading": "しけん",
                    "meaning": "examination",
                    "sentence": "明日は大切な試験の日です。",
                    "sentence_en": "Tomorrow is an important exam day."
                },
                {
                    "word": "実験",
                    "reading": "じっけん",
                    "meaning": "experiment",
                    "sentence": "理科室で楽しい実験をしました。",
                    "sentence_en": "We did a fun experiment in the science room."
                }
            ]
        },
        {
            "character": "英",
            "onyomi": "エイ",
            "kunyomi": "",
            "meaning": "distinguished, outstanding, English, United Kingdom",
            "compounds": [
                {
                    "word": "英語",
                    "reading": "えいご",
                    "meaning": "English",
                    "sentence": "英語と日本語を話すことができます。",
                    "sentence_en": "I can speak English and Japanese."
                },
                {
                    "word": "英国",
                    "reading": "えいこく",
                    "meaning": "United Kingdom",
                    "sentence": "姉は英国に留学しています。",
                    "sentence_en": "My older sister is studying abroad in the UK."
                },
                {
                    "word": "英会話",
                    "reading": "えいかいわ",
                    "meaning": "English conversation",
                    "sentence": "毎週英会話のクラスに通っています。",
                    "sentence_en": "I attend an English conversation class every week."
                }
            ]
        },
        {
            "character": "医",
            "onyomi": "イ",
            "kunyomi": "",
            "meaning": "medicine, doctor, cure",
            "compounds": [
                {
                    "word": "医者",
                    "reading": "いしゃ",
                    "meaning": "doctor",
                    "sentence": "お医者さんに薬を出してもらいました。",
                    "sentence_en": "I had the doctor prescribe medicine."
                },
                {
                    "word": "医学",
                    "reading": "いがく",
                    "meaning": "medical science",
                    "sentence": "彼は大学で医学を勉強しています。",
                    "sentence_en": "He is studying medicine at university."
                },
                {
                    "word": "医院",
                    "reading": "いいん",
                    "meaning": "clinic",
                    "sentence": "家の近くに小さな医院があります。",
                    "sentence_en": "There is a small clinic near my house."
                }
            ]
        },
        {
            "character": "仕",
            "onyomi": "シ、ジ",
            "kunyomi": "つか(える)",
            "meaning": "serve, attend, be present at",
            "compounds": [
                {
                    "word": "仕事",
                    "reading": "しごと",
                    "meaning": "work",
                    "sentence": "新しい仕事はとてもやりがいがあります。",
                    "sentence_en": "The new job is very rewarding."
                },
                {
                    "word": "仕方",
                    "reading": "しかた",
                    "meaning": "way; method",
                    "sentence": "この料理の仕方を教えてください。",
                    "sentence_en": "Please teach me how to cook this dish."
                },
                {
                    "word": "仕える",
                    "reading": "つかえる",
                    "meaning": "to serve",
                    "sentence": "昔、武士は殿様に仕えていました。",
                    "sentence_en": "Long ago, samurai served their lords."
                }
            ]
        },
        {
            "character": "去",
            "onyomi": "キョ、コ",
            "kunyomi": "さ(る)",
            "meaning": "leave, go away",
            "compounds": [
                {
                    "word": "去年",
                    "reading": "きょねん",
                    "meaning": "last year",
                    "sentence": "去年の冬はとても雪が多かったです。",
                    "sentence_en": "Last winter there was a lot of snow."
                },
                {
                    "word": "過去",
                    "reading": "かこ",
                    "meaning": "past",
                    "sentence": "過去の失敗から多くのことを学びました。",
                    "sentence_en": "I learned a lot from past mistakes."
                },
                {
                    "word": "去る",
                    "reading": "さる",
                    "meaning": "to leave",
                    "sentence": "夏が去り、涼しい秋がやって来ました。",
                    "sentence_en": "Summer passed and cool autumn arrived."
                }
            ]
        },
        {
            "character": "味",
            "onyomi": "ミ",
            "kunyomi": "あじ、あじ(わう)",
            "meaning": "taste, flavor",
            "compounds": [
                {
                    "word": "意味",
                    "reading": "いみ",
                    "meaning": "meaning",
                    "sentence": "この言葉の意味が分かりますか。",
                    "sentence_en": "Do you understand the meaning of this word?"
                },
                {
                    "word": "味",
                    "reading": "あじ",
                    "meaning": "taste; flavor",
                    "sentence": "このスープは少し味が薄いですね。",
                    "sentence_en": "This soup tastes a bit mild."
                },
                {
                    "word": "趣味",
                    "reading": "しゅみ",
                    "meaning": "hobby",
                    "sentence": "私の趣味は写真を撮ることです。",
                    "sentence_en": "My hobby is taking photographs."
                }
            ]
        },
        {
            "character": "写",
            "onyomi": "シャ",
            "kunyomi": "うつ(す)、うつ(る)",
            "meaning": "copy, transcribe",
            "compounds": [
                {
                    "word": "写真",
                    "reading": "しゃしん",
                    "meaning": "photograph",
                    "sentence": "家族みんなで記念写真を撮りました。",
                    "sentence_en": "The whole family took a commemorative photo."
                },
                {
                    "word": "写す",
                    "reading": "うつす",
                    "meaning": "to copy",
                    "sentence": "黒板の字をノートに写しました。",
                    "sentence_en": "I copied the letters from the blackboard into my notebook."
                },
                {
                    "word": "写る",
                    "reading": "うつる",
                    "meaning": "to appear in a photo",
                    "sentence": "この写真には全員がきれいに写っています。",
                    "sentence_en": "Everyone appears nicely in this photo."
                }
            ]
        },
        {
            "character": "字",
            "onyomi": "ジ",
            "kunyomi": "あざ",
            "meaning": "character, letter",
            "compounds": [
                {
                    "word": "漢字",
                    "reading": "かんじ",
                    "meaning": "kanji",
                    "sentence": "毎日漢字を10個覚えています。",
                    "sentence_en": "I memorize 10 kanji every day."
                },
                {
                    "word": "字",
                    "reading": "じ",
                    "meaning": "character; handwriting",
                    "sentence": "彼女は字がとてもきれいです。",
                    "sentence_en": "Her handwriting is very neat."
                },
                {
                    "word": "文字",
                    "reading": "もじ",
                    "meaning": "letter; character",
                    "sentence": "小さい文字が読みにくいです。",
                    "sentence_en": "Small letters are hard to read."
                }
            ]
        },
        {
            "character": "答",
            "onyomi": "トウ",
            "kunyomi": "こた(える)",
            "meaning": "answer",
            "compounds": [
                {
                    "word": "答える",
                    "reading": "こたえる",
                    "meaning": "to answer",
                    "sentence": "先生の質問に大きな声で答えました。",
                    "sentence_en": "I answered the teacher's question in a loud voice."
                },
                {
                    "word": "答え",
                    "reading": "こたえ",
                    "meaning": "answer",
                    "sentence": "問題の答えをノートに書きました。",
                    "sentence_en": "I wrote the answer to the problem in my notebook."
                },
                {
                    "word": "回答",
                    "reading": "かいとう",
                    "meaning": "reply; answer",
                    "sentence": "アンケートに回答をお願いします。",
                    "sentence_en": "Please answer the questionnaire."
                }
            ]
        },
        {
            "character": "夜",
            "onyomi": "ヤ",
            "kunyomi": "よ、よる",
            "meaning": "night, evening",
            "compounds": [
                {
                    "word": "夜",
                    "reading": "よる",
                    "meaning": "night",
                    "sentence": "夜は静かで勉強しやすいです。",
                    "sentence_en": "Night is quiet and easy to study."
                },
                {
                    "word": "今夜",
                    "reading": "こんや",
                    "meaning": "tonight",
                    "sentence": "今夜は星がとてもきれいに見えます。",
                    "sentence_en": "The stars look very beautiful tonight."
                },
                {
                    "word": "夜中",
                    "reading": "よなか",
                    "meaning": "midnight",
                    "sentence": "夜中に大きな音がして目が覚めました。",
                    "sentence_en": "I woke up at midnight because of a loud noise."
                }
            ]
        },
        {
            "character": "音",
            "onyomi": "イン、オン",
            "kunyomi": "おと、ね",
            "meaning": "sound",
            "compounds": [
                {
                    "word": "音楽",
                    "reading": "おんがく",
                    "meaning": "music",
                    "sentence": "日本の音楽をよく聴きます。",
                    "sentence_en": "I often listen to Japanese music."
                },
                {
                    "word": "音",
                    "reading": "おと",
                    "meaning": "sound",
                    "sentence": "外から変な音が聞こえます。",
                    "sentence_en": "A strange sound can be heard from outside."
                },
                {
                    "word": "発音",
                    "reading": "はつおん",
                    "meaning": "pronunciation",
                    "sentence": "正しい発音を身につけたいです。",
                    "sentence_en": "I want to acquire correct pronunciation."
                }
            ]
        },
        {
            "character": "注",
            "onyomi": "チュウ",
            "kunyomi": "そそ(ぐ)、さ(す)、つ(ぐ)",
            "meaning": "pour, concentrate on, annotate",
            "compounds": [
                {
                    "word": "注意",
                    "reading": "ちゅうい",
                    "meaning": "caution",
                    "sentence": "冬の道は滑りやすいので注意してください。",
                    "sentence_en": "Winter roads are slippery, so please be careful."
                },
                {
                    "word": "注文",
                    "reading": "ちゅうもん",
                    "meaning": "order",
                    "sentence": "レストランでカレーを注文しました。",
                    "sentence_en": "I ordered curry at the restaurant."
                },
                {
                    "word": "注ぐ",
                    "reading": "そそぐ",
                    "meaning": "to pour",
                    "sentence": "コップに冷たいお茶を注ぎました。",
                    "sentence_en": "I poured cold tea into the glass."
                }
            ]
        },
        {
            "character": "帰",
            "onyomi": "キ",
            "kunyomi": "かえ(る)、かえ(す)",
            "meaning": "return, go back, come back",
            "compounds": [
                {
                    "word": "帰る",
                    "reading": "かえる",
                    "meaning": "to return",
                    "sentence": "午後6時に家へ帰ります。",
                    "sentence_en": "I go home at 6 p.m."
                },
                {
                    "word": "帰国",
                    "reading": "きこく",
                    "meaning": "returning to one's country",
                    "sentence": "来週、国へ帰国する予定です。",
                    "sentence_en": "I plan to return to my country next week."
                },
                {
                    "word": "帰り",
                    "reading": "かえり",
                    "meaning": "return trip",
                    "sentence": "学校の帰りに本屋に寄りました。",
                    "sentence_en": "I stopped by the bookstore on the way home from school."
                }
            ]
        },
        {
            "character": "古",
            "onyomi": "コ",
            "kunyomi": "ふる(い)、ふる(す)",
            "meaning": "old, ancient",
            "compounds": [
                {
                    "word": "古い",
                    "reading": "ふるい",
                    "meaning": "old",
                    "sentence": "京都には古いお寺がたくさんあります。",
                    "sentence_en": "There are many old temples in Kyoto."
                },
                {
                    "word": "中古",
                    "reading": "ちゅうこ",
                    "meaning": "secondhand",
                    "sentence": "中古の自転車を安く買いました。",
                    "sentence_en": "I bought a secondhand bicycle cheaply."
                },
                {
                    "word": "古代",
                    "reading": "こだい",
                    "meaning": "ancient times",
                    "sentence": "古代の歴史に興味があります。",
                    "sentence_en": "I am interested in ancient history."
                }
            ]
        },
        {
            "character": "歌",
            "onyomi": "カ",
            "kunyomi": "うた、うた(う)",
            "meaning": "song, sing",
            "compounds": [
                {
                    "word": "歌",
                    "reading": "うた",
                    "meaning": "song",
                    "sentence": "この日本の歌が大好きです。",
                    "sentence_en": "I love this Japanese song."
                },
                {
                    "word": "歌う",
                    "reading": "うたう",
                    "meaning": "to sing",
                    "sentence": "カラオケで楽しく歌いました。",
                    "sentence_en": "I had fun singing at karaoke."
                },
                {
                    "word": "歌手",
                    "reading": "かしゅ",
                    "meaning": "singer",
                    "sentence": "有名な歌手のライブに行きました。",
                    "sentence_en": "I went to a famous singer's live concert."
                }
            ]
        },
        {
            "character": "買",
            "onyomi": "バイ",
            "kunyomi": "か(う)",
            "meaning": "buy",
            "compounds": [
                {
                    "word": "買う",
                    "reading": "かう",
                    "meaning": "to buy",
                    "sentence": "新しいパソコンを買いたいです。",
                    "sentence_en": "I want to buy a new computer."
                },
                {
                    "word": "買い物",
                    "reading": "かいもの",
                    "meaning": "shopping",
                    "sentence": "週末は母と買い物に行きます。",
                    "sentence_en": "I go shopping with my mother on weekends."
                },
                {
                    "word": "売買",
                    "reading": "ばいばい",
                    "meaning": "buying and selling",
                    "sentence": "インターネットで本の売買をしています。",
                    "sentence_en": "I buy and sell books on the internet."
                }
            ]
        },
        {
            "character": "悪",
            "onyomi": "アク、オ",
            "kunyomi": "わる(い)",
            "meaning": "bad, evil",
            "compounds": [
                {
                    "word": "悪い",
                    "reading": "わるい",
                    "meaning": "bad",
                    "sentence": "今日は天気が悪いですね。",
                    "sentence_en": "The weather is bad today, isn't it?"
                },
                {
                    "word": "気分が悪い",
                    "reading": "きぶんがわるい",
                    "meaning": "feeling sick",
                    "sentence": "少し気分が悪いので休みます。",
                    "sentence_en": "I feel a little sick, so I'll rest."
                },
                {
                    "word": "最悪",
                    "reading": "さいあく",
                    "meaning": "worst",
                    "sentence": "傘を忘れて最悪でした。",
                    "sentence_en": "I forgot my umbrella, which was the worst."
                }
            ]
        },
        {
            "character": "図",
            "onyomi": "ズ、ト",
            "kunyomi": "はか(る)",
            "meaning": "drawing, chart, map, diagram",
            "compounds": [
                {
                    "word": "図書館",
                    "reading": "としょかん",
                    "meaning": "library",
                    "sentence": "図書館で静かに本を読みました。",
                    "sentence_en": "I quietly read a book in the library."
                },
                {
                    "word": "地図",
                    "reading": "ちず",
                    "meaning": "map",
                    "sentence": "新しい地図アプリを使っています。",
                    "sentence_en": "I am using a new map app."
                },
                {
                    "word": "合図",
                    "reading": "あいず",
                    "meaning": "signal",
                    "sentence": "先生の合図で走り始めました。",
                    "sentence_en": "We started running at the teacher's signal."
                }
            ]
        },
        {
            "character": "週",
            "onyomi": "シュウ",
            "kunyomi": "",
            "meaning": "week",
            "compounds": [
                {
                    "word": "来週",
                    "reading": "らいしゅう",
                    "meaning": "next week",
                    "sentence": "来週から新しい授業が始まります。",
                    "sentence_en": "New classes start next week."
                },
                {
                    "word": "今週",
                    "reading": "こんしゅう",
                    "meaning": "this week",
                    "sentence": "今週はとても忙しいです。",
                    "sentence_en": "This week is very busy."
                },
                {
                    "word": "先週",
                    "reading": "せんしゅう",
                    "meaning": "last week",
                    "sentence": "先週友達と映画を見ました。",
                    "sentence_en": "I watched a movie with a friend last week."
                }
            ]
        },
        {
            "character": "室",
            "onyomi": "シツ",
            "kunyomi": "むろ",
            "meaning": "room, cellar",
            "compounds": [
                {
                    "word": "教室",
                    "reading": "きょうしつ",
                    "meaning": "classroom",
                    "sentence": "教室の窓を開けて空気を入れ替えました。",
                    "sentence_en": "I opened the classroom window to air out the room."
                },
                {
                    "word": "会議室",
                    "reading": "かいぎしつ",
                    "meaning": "conference room",
                    "sentence": "3階の会議室に集まってください。",
                    "sentence_en": "Please gather in the 3rd-floor conference room."
                },
                {
                    "word": "室内",
                    "reading": "しつない",
                    "meaning": "indoors",
                    "sentence": "雨の日は室内で遊びます。",
                    "sentence_en": "On rainy days we play indoors."
                }
            ]
        },
        {
            "character": "歩",
            "onyomi": "フ、ホ、ブ",
            "kunyomi": "ある(く)、あゆ(む)",
            "meaning": "walk, counter for steps",
            "compounds": [
                {
                    "word": "散歩",
                    "reading": "さんぽ",
                    "meaning": "a walk",
                    "sentence": "毎朝犬と公園を散歩します。",
                    "sentence_en": "I walk the dog in the park every morning."
                },
                {
                    "word": "歩く",
                    "reading": "あるく",
                    "meaning": "to walk",
                    "sentence": "駅から家まで15分歩きます。",
                    "sentence_en": "I walk 15 minutes from the station to my house."
                },
                {
                    "word": "歩道",
                    "reading": "ほどう",
                    "meaning": "sidewalk",
                    "sentence": "自転車は歩道を走らないでください。",
                    "sentence_en": "Please do not ride bicycles on the sidewalk."
                }
            ]
        },
        {
            "character": "風",
            "onyomi": "フウ、フ",
            "kunyomi": "かぜ、かざ-",
            "meaning": "wind",
            "compounds": [
                {
                    "word": "風",
                    "reading": "かぜ",
                    "meaning": "wind",
                    "sentence": "今日は涼しい風が吹いています。",
                    "sentence_en": "A cool wind is blowing today."
                },
                {
                    "word": "台風",
                    "reading": "たいふう",
                    "meaning": "typhoon",
                    "sentence": "台風のため学校が休みになりました。",
                    "sentence_en": "School was cancelled due to the typhoon."
                },
                {
                    "word": "風邪",
                    "reading": "かぜ",
                    "meaning": "cold (illness)",
                    "sentence": "風邪をひいて熱が出ました。",
                    "sentence_en": "I caught a cold and got a fever."
                }
            ]
        },
        {
            "character": "紙",
            "onyomi": "シ",
            "kunyomi": "かみ",
            "meaning": "paper",
            "compounds": [
                {
                    "word": "紙",
                    "reading": "かみ",
                    "meaning": "paper",
                    "sentence": "この紙に名前を書いてください。",
                    "sentence_en": "Please write your name on this paper."
                },
                {
                    "word": "手紙",
                    "reading": "てがみ",
                    "meaning": "letter",
                    "sentence": "友達から長い手紙が届きました。",
                    "sentence_en": "A long letter arrived from my friend."
                },
                {
                    "word": "折り紙",
                    "reading": "おりがみ",
                    "meaning": "origami",
                    "sentence": "子供に折り紙の折り方を教えました。",
                    "sentence_en": "I taught the child how to fold origami."
                }
            ]
        },
        {
            "character": "黒",
            "onyomi": "コク",
            "kunyomi": "くろ",
            "meaning": "black",
            "compounds": [
                {
                    "word": "黒い",
                    "reading": "くろい",
                    "meaning": "black",
                    "sentence": "黒い猫が庭に座っています。",
                    "sentence_en": "A black cat is sitting in the garden."
                },
                {
                    "word": "黒板",
                    "reading": "こくばん",
                    "meaning": "blackboard",
                    "sentence": "先生が黒板に漢字を書きました。",
                    "sentence_en": "The teacher wrote kanji on the blackboard."
                },
                {
                    "word": "白黒",
                    "reading": "しろくろ",
                    "meaning": "black and white",
                    "sentence": "昔は白黒のテレビしかありませんでした。",
                    "sentence_en": "In the past there were only black and white TVs."
                }
            ]
        },
        {
            "character": "花",
            "onyomi": "カ、ケ",
            "kunyomi": "はな",
            "meaning": "flower",
            "compounds": [
                {
                    "word": "花",
                    "reading": "はな",
                    "meaning": "flower",
                    "sentence": "庭にきれいな花が咲いています。",
                    "sentence_en": "Beautiful flowers are blooming in the garden."
                },
                {
                    "word": "花見",
                    "reading": "はなみ",
                    "meaning": "cherry blossom viewing",
                    "sentence": "春にみんなでお花見をしました。",
                    "sentence_en": "Everyone went cherry blossom viewing in spring."
                },
                {
                    "word": "花火",
                    "reading": "はなび",
                    "meaning": "fireworks",
                    "sentence": "夏祭りで大きな花火を見ました。",
                    "sentence_en": "I saw big fireworks at the summer festival."
                }
            ]
        },
        {
            "character": "春",
            "onyomi": "シュン",
            "kunyomi": "はる",
            "meaning": "spring",
            "compounds": [
                {
                    "word": "春",
                    "reading": "はる",
                    "meaning": "spring",
                    "sentence": "春になると桜が咲きます。",
                    "sentence_en": "Cherry blossoms bloom when spring comes."
                },
                {
                    "word": "春休み",
                    "reading": "はるやすみ",
                    "meaning": "spring break",
                    "sentence": "春休みに京都へ行くつもりです。",
                    "sentence_en": "I intend to go to Kyoto during spring break."
                },
                {
                    "word": "青春",
                    "reading": "せいしゅん",
                    "meaning": "youth",
                    "sentence": "高校の仲間と青春を過ごしました。",
                    "sentence_en": "I spent my youth with high school friends."
                }
            ]
        },
        {
            "character": "赤",
            "onyomi": "セキ、シャク",
            "kunyomi": "あか(い)",
            "meaning": "red",
            "compounds": [
                {
                    "word": "赤い",
                    "reading": "あかい",
                    "meaning": "red",
                    "sentence": "赤いりんごを3つ買いました。",
                    "sentence_en": "I bought three red apples."
                },
                {
                    "word": "赤ちゃん",
                    "reading": "あかちゃん",
                    "meaning": "baby",
                    "sentence": "姉に可愛い赤ちゃんが生まれました。",
                    "sentence_en": "My older sister had a cute baby."
                },
                {
                    "word": "赤道",
                    "reading": "せきどう",
                    "meaning": "equator",
                    "sentence": "赤道の近くは一年中暑いです。",
                    "sentence_en": "Near the equator it is hot all year round."
                }
            ]
        },
        {
            "character": "青",
            "onyomi": "セイ、ショウ",
            "kunyomi": "あお(い)",
            "meaning": "blue",
            "compounds": [
                {
                    "word": "青い",
                    "reading": "あおい",
                    "meaning": "blue",
                    "sentence": "今日は雲がなくて青い空です。",
                    "sentence_en": "Today there are no clouds and the sky is blue."
                },
                {
                    "word": "青信号",
                    "reading": "あおしんごう",
                    "meaning": "green traffic light",
                    "sentence": "青信号になったら渡りましょう。",
                    "sentence_en": "Let's cross when the light turns green."
                },
                {
                    "word": "青年",
                    "reading": "せいねん",
                    "meaning": "youth; young man",
                    "sentence": "礼儀正しい青年が道を教えてくれました。",
                    "sentence_en": "A polite young man showed me the way."
                }
            ]
        },
        {
            "character": "館",
            "onyomi": "カン",
            "kunyomi": "やかた",
            "meaning": "building, mansion",
            "compounds": [
                {
                    "word": "大使館",
                    "reading": "たいしかん",
                    "meaning": "embassy",
                    "sentence": "大使館へ書類を取りに行きました。",
                    "sentence_en": "I went to the embassy to pick up documents."
                },
                {
                    "word": "図書館",
                    "reading": "としょかん",
                    "meaning": "library",
                    "sentence": "図書館は月曜日が休みです。",
                    "sentence_en": "The library is closed on Mondays."
                },
                {
                    "word": "美術館",
                    "reading": "びじゅつかん",
                    "meaning": "art museum",
                    "sentence": "有名な美術館に行きました。",
                    "sentence_en": "I went to a famous art museum."
                }
            ]
        },
        {
            "character": "屋",
            "onyomi": "オク",
            "kunyomi": "や",
            "meaning": "roof, house, shop, dealer, seller",
            "compounds": [
                {
                    "word": "本屋",
                    "reading": "ほんや",
                    "meaning": "bookshop",
                    "sentence": "駅前の本屋で雑誌を買いました。",
                    "sentence_en": "I bought a magazine at the bookstore in front of the station."
                },
                {
                    "word": "部屋",
                    "reading": "へや",
                    "meaning": "room",
                    "sentence": "自分の部屋を毎日掃除します。",
                    "sentence_en": "I clean my room every day."
                },
                {
                    "word": "屋上",
                    "reading": "おくじょう",
                    "meaning": "rooftop",
                    "sentence": "デパートの屋上から町が見えます。",
                    "sentence_en": "You can see the town from the department store rooftop."
                }
            ]
        },
        {
            "character": "色",
            "onyomi": "ショク、シキ",
            "kunyomi": "いろ",
            "meaning": "color",
            "compounds": [
                {
                    "word": "色",
                    "reading": "いろ",
                    "meaning": "color",
                    "sentence": "どんな色が一番好きですか。",
                    "sentence_en": "What color do you like best?"
                },
                {
                    "word": "いろいろ",
                    "reading": "いろいろ",
                    "meaning": "various",
                    "sentence": "日本にはいろいろな祭りがあります。",
                    "sentence_en": "There are various festivals in Japan."
                },
                {
                    "word": "景色",
                    "reading": "けしき",
                    "meaning": "scenery",
                    "sentence": "山の上からの景色は最高でした。",
                    "sentence_en": "The scenery from the top of the mountain was wonderful."
                }
            ]
        },
        {
            "character": "走",
            "onyomi": "ソウ",
            "kunyomi": "はし(る)",
            "meaning": "run",
            "compounds": [
                {
                    "word": "走る",
                    "reading": "はしる",
                    "meaning": "to run",
                    "sentence": "毎朝公園の中を走っています。",
                    "sentence_en": "I run in the park every morning."
                },
                {
                    "word": "競走",
                    "reading": "きょうそう",
                    "meaning": "race",
                    "sentence": "運動会でリレーの競走をしました。",
                    "sentence_en": "We ran a relay race at the sports day."
                },
                {
                    "word": "ご馳走",
                    "reading": "ごちそう",
                    "meaning": "feast",
                    "sentence": "祖母が美味しいご馳走を作ってくれました。",
                    "sentence_en": "My grandmother made a delicious feast."
                }
            ]
        },
        {
            "character": "秋",
            "onyomi": "シュウ",
            "kunyomi": "あき",
            "meaning": "autumn, fall",
            "compounds": [
                {
                    "word": "秋",
                    "reading": "あき",
                    "meaning": "autumn",
                    "sentence": "秋は食べ物がおいしい季節です。",
                    "sentence_en": "Autumn is the season when food is delicious."
                },
                {
                    "word": "秋分",
                    "reading": "しゅうぶん",
                    "meaning": "autumnal equinox",
                    "sentence": "秋分の日は祝日です。",
                    "sentence_en": "Autumnal Equinox Day is a holiday."
                },
                {
                    "word": "秋風",
                    "reading": "あきかぜ",
                    "meaning": "autumn breeze",
                    "sentence": "涼しい秋風が吹いています。",
                    "sentence_en": "A cool autumn breeze is blowing."
                }
            ]
        },
        {
            "character": "夏",
            "onyomi": "カ、ゲ",
            "kunyomi": "なつ",
            "meaning": "summer",
            "compounds": [
                {
                    "word": "夏",
                    "reading": "なつ",
                    "meaning": "summer",
                    "sentence": "夏は海や山へ行くのが楽しみです。",
                    "sentence_en": "In summer I look forward to going to the sea or mountains."
                },
                {
                    "word": "夏休み",
                    "reading": "なつやすみ",
                    "meaning": "summer vacation",
                    "sentence": "夏休みに国へ帰ります。",
                    "sentence_en": "I will return to my country during summer vacation."
                },
                {
                    "word": "真夏",
                    "reading": "まなつ",
                    "meaning": "midsummer",
                    "sentence": "真夏の太陽はとても眩しいです。",
                    "sentence_en": "The midsummer sun is very bright."
                }
            ]
        },
        {
            "character": "習",
            "onyomi": "シュウ",
            "kunyomi": "なら(う)",
            "meaning": "learn",
            "compounds": [
                {
                    "word": "習う",
                    "reading": "ならう",
                    "meaning": "to learn",
                    "sentence": "子供のころからピアノを習っています。",
                    "sentence_en": "I have been learning piano since I was a child."
                },
                {
                    "word": "練習",
                    "reading": "れんしゅう",
                    "meaning": "practice",
                    "sentence": "毎日漢字を書く練習をしています。",
                    "sentence_en": "I practice writing kanji every day."
                },
                {
                    "word": "復習",
                    "reading": "ふくしゅう",
                    "meaning": "review",
                    "sentence": "家に帰ってから今日の授業を復習します。",
                    "sentence_en": "I review today's lesson after getting home."
                }
            ]
        },
        {
            "character": "駅",
            "onyomi": "エキ",
            "kunyomi": "",
            "meaning": "station",
            "compounds": [
                {
                    "word": "駅",
                    "reading": "えき",
                    "meaning": "station",
                    "sentence": "次の駅で電車を降ります。",
                    "sentence_en": "I will get off the train at the next station."
                },
                {
                    "word": "駅前",
                    "reading": "えきまえ",
                    "meaning": "in front of the station",
                    "sentence": "駅前に新しいカフェがオープンしました。",
                    "sentence_en": "A new cafe opened in front of the station."
                },
                {
                    "word": "駅員",
                    "reading": "えきいん",
                    "meaning": "station staff",
                    "sentence": "駅員さんに切符のことを聞きました。",
                    "sentence_en": "I asked the station staff about the ticket."
                }
            ]
        },
        {
            "character": "洋",
            "onyomi": "ヨウ",
            "kunyomi": "",
            "meaning": "ocean, sea, Western style",
            "compounds": [
                {
                    "word": "洋服",
                    "reading": "ようふく",
                    "meaning": "Western clothes",
                    "sentence": "休日に洋服を買いに行きました。",
                    "sentence_en": "I went to buy Western clothes on my day off."
                },
                {
                    "word": "西洋",
                    "reading": "せいよう",
                    "meaning": "the West",
                    "sentence": "西洋の絵画も日本の絵画も好きです。",
                    "sentence_en": "I like both Western and Japanese paintings."
                },
                {
                    "word": "太平洋",
                    "reading": "たいへいよう",
                    "meaning": "Pacific Ocean",
                    "sentence": "日本の東には太平洋があります。",
                    "sentence_en": "To the east of Japan is the Pacific Ocean."
                }
            ]
        },
        {
            "character": "旅",
            "onyomi": "リョ",
            "kunyomi": "たび",
            "meaning": "travel, trip, journey",
            "compounds": [
                {
                    "word": "旅行",
                    "reading": "りょこう",
                    "meaning": "trip",
                    "sentence": "夏休みに北海道へ旅行します。",
                    "sentence_en": "I will travel to Hokkaido during summer break."
                },
                {
                    "word": "旅館",
                    "reading": "りょかん",
                    "meaning": "Japanese inn",
                    "sentence": "温泉のある旅館に泊まりました。",
                    "sentence_en": "I stayed at a Japanese inn with a hot spring."
                },
                {
                    "word": "一人旅",
                    "reading": "ひとりたび",
                    "meaning": "solo travel",
                    "sentence": "いつか一人旅をしてみたいです。",
                    "sentence_en": "I want to try traveling alone someday."
                }
            ]
        },
        {
            "character": "服",
            "onyomi": "フク",
            "kunyomi": "",
            "meaning": "clothing, admit, obey",
            "compounds": [
                {
                    "word": "制服",
                    "reading": "せいふく",
                    "meaning": "uniform",
                    "sentence": "この高校の制服はとてもおしゃれです。",
                    "sentence_en": "This high school's uniform is very stylish."
                },
                {
                    "word": "服",
                    "reading": "ふく",
                    "meaning": "clothes",
                    "sentence": "季節に合わせて服を選びます。",
                    "sentence_en": "I choose clothes according to the season."
                },
                {
                    "word": "洋服",
                    "reading": "ようふく",
                    "meaning": "Western-style clothing",
                    "sentence": "デパートで素敵な洋服を見つけました。",
                    "sentence_en": "I found lovely clothes at the department store."
                }
            ]
        },
        {
            "character": "夕",
            "onyomi": "セキ",
            "kunyomi": "ゆう",
            "meaning": "evening",
            "compounds": [
                {
                    "word": "夕方",
                    "reading": "ゆうがた",
                    "meaning": "evening",
                    "sentence": "夕方6時に晩ご飯を食べます。",
                    "sentence_en": "I eat dinner at 6 in the evening."
                },
                {
                    "word": "夕日",
                    "reading": "ゆうひ",
                    "meaning": "setting sun",
                    "sentence": "海に見える夕日がとてもきれいです。",
                    "sentence_en": "The setting sun visible over the sea is very beautiful."
                },
                {
                    "word": "夕食",
                    "reading": "ゆうしょく",
                    "meaning": "dinner",
                    "sentence": "今日の夕食は魚料理です。",
                    "sentence_en": "Today's dinner is a fish dish."
                }
            ]
        },
        {
            "character": "借",
            "onyomi": "シャク",
            "kunyomi": "か(りる)",
            "meaning": "borrow, rent",
            "compounds": [
                {
                    "word": "借りる",
                    "reading": "かりる",
                    "meaning": "to borrow",
                    "sentence": "図書館で日本の小説を借りました。",
                    "sentence_en": "I borrowed a Japanese novel from the library."
                },
                {
                    "word": "借金",
                    "reading": "しゃっきん",
                    "meaning": "debt",
                    "sentence": "借金をせずに生活したいです。",
                    "sentence_en": "I want to live without debt."
                },
                {
                    "word": "借家",
                    "reading": "しゃくや",
                    "meaning": "rented house",
                    "sentence": "駅から近い借家に住んでいます。",
                    "sentence_en": "I live in a rented house near the station."
                }
            ]
        },
        {
            "character": "曜",
            "onyomi": "ヨウ",
            "kunyomi": "",
            "meaning": "weekday",
            "compounds": [
                {
                    "word": "日曜日",
                    "reading": "にちようび",
                    "meaning": "Sunday",
                    "sentence": "日曜日はゆっくり休みます。",
                    "sentence_en": "I rest well on Sunday."
                },
                {
                    "word": "何曜日",
                    "reading": "なんようび",
                    "meaning": "what day of the week",
                    "sentence": "今日は何曜日ですか。",
                    "sentence_en": "What day of the week is it today?"
                },
                {
                    "word": "月曜日",
                    "reading": "げつようび",
                    "meaning": "Monday",
                    "sentence": "月曜日の朝はいつも眠いです。",
                    "sentence_en": "I am always sleepy on Monday mornings."
                }
            ]
        },
        {
            "character": "飲",
            "onyomi": "イン",
            "kunyomi": "の(む)",
            "meaning": "drink",
            "compounds": [
                {
                    "word": "飲む",
                    "reading": "のむ",
                    "meaning": "to drink",
                    "sentence": "朝起きたらまず水を飲みます。",
                    "sentence_en": "First thing when I wake up, I drink water."
                },
                {
                    "word": "飲み物",
                    "reading": "のみもの",
                    "meaning": "beverage; drink",
                    "sentence": "何か冷たい飲み物をください。",
                    "sentence_en": "Please give me something cold to drink."
                },
                {
                    "word": "飲酒",
                    "reading": "いんしゅ",
                    "meaning": "drinking alcohol",
                    "sentence": "20歳未満の飲酒は禁止されています。",
                    "sentence_en": "Drinking under age 20 is prohibited."
                }
            ]
        },
        {
            "character": "肉",
            "onyomi": "ニク",
            "kunyomi": "",
            "meaning": "meat, flesh",
            "compounds": [
                {
                    "word": "牛肉",
                    "reading": "ぎゅうにく",
                    "meaning": "beef",
                    "sentence": "すき焼きには美味しい牛肉を使います。",
                    "sentence_en": "Delicious beef is used for sukiyaki."
                },
                {
                    "word": "豚肉",
                    "reading": "ぶたにく",
                    "meaning": "pork",
                    "sentence": "豚肉と野菜を炒めました。",
                    "sentence_en": "I stir-fried pork and vegetables."
                },
                {
                    "word": "肉",
                    "reading": "にく",
                    "meaning": "meat",
                    "sentence": "魚より肉の方が好きです。",
                    "sentence_en": "I like meat better than fish."
                }
            ]
        },
        {
            "character": "貸",
            "onyomi": "タイ",
            "kunyomi": "か(す)、かし",
            "meaning": "lend, loan",
            "compounds": [
                {
                    "word": "貸す",
                    "reading": "かす",
                    "meaning": "to lend",
                    "sentence": "友達にペンを貸してあげました。",
                    "sentence_en": "I lent my pen to my friend."
                },
                {
                    "word": "貸し出し",
                    "reading": "かしだし",
                    "meaning": "lending; rental",
                    "sentence": "この本は貸し出し中です。",
                    "sentence_en": "This book is currently checked out."
                },
                {
                    "word": "貸家",
                    "reading": "かしや",
                    "meaning": "house for rent",
                    "sentence": "駅の近くに貸家があります。",
                    "sentence_en": "There is a house for rent near the station."
                }
            ]
        },
        {
            "character": "堂",
            "onyomi": "ドウ",
            "kunyomi": "",
            "meaning": "hall",
            "compounds": [
                {
                    "word": "食堂",
                    "reading": "しょくどう",
                    "meaning": "cafeteria",
                    "sentence": "昼休みは学生食堂で食べます。",
                    "sentence_en": "During lunch break I eat at the student cafeteria."
                },
                {
                    "word": "講堂",
                    "reading": "こうどう",
                    "meaning": "auditorium",
                    "sentence": "講堂で入学式が行われました。",
                    "sentence_en": "The entrance ceremony was held in the auditorium."
                },
                {
                    "word": "堂々と",
                    "reading": "どうどうと",
                    "meaning": "confidently",
                    "sentence": "みんなの前で堂々と話しました。",
                    "sentence_en": "I spoke confidently in front of everyone."
                }
            ]
        },
        {
            "character": "鳥",
            "onyomi": "チョウ",
            "kunyomi": "とり",
            "meaning": "bird, chicken",
            "compounds": [
                {
                    "word": "鳥",
                    "reading": "とり",
                    "meaning": "bird",
                    "sentence": "空を白い鳥が飛んでいます。",
                    "sentence_en": "A white bird is flying in the sky."
                },
                {
                    "word": "鶏肉",
                    "reading": "とりにく",
                    "meaning": "chicken meat",
                    "sentence": "鳥肉を使って唐揚げを作りました。",
                    "sentence_en": "I made fried chicken using chicken meat."
                },
                {
                    "word": "小鳥",
                    "reading": "ことり",
                    "meaning": "small bird",
                    "sentence": "毎朝、小鳥の声で目が覚めます。",
                    "sentence_en": "Every morning I wake up to the sound of little birds."
                }
            ]
        },
        {
            "character": "飯",
            "onyomi": "ハン",
            "kunyomi": "めし",
            "meaning": "meal, boiled rice, cooked rice",
            "compounds": [
                {
                    "word": "ご飯",
                    "reading": "ごはん",
                    "meaning": "cooked rice, meal",
                    "sentence": "朝ご飯はしっかり食べましょう。",
                    "sentence_en": "Let's eat a good breakfast."
                },
                {
                    "word": "昼ご飯",
                    "reading": "ひるごはん",
                    "meaning": "lunch",
                    "sentence": "12時に昼ご飯を食べました。",
                    "sentence_en": "I ate lunch at 12 o'clock."
                },
                {
                    "word": "晩ご飯",
                    "reading": "ばんごはん",
                    "meaning": "dinner",
                    "sentence": "今夜の晩ご飯は何ですか。",
                    "sentence_en": "What is for dinner tonight?"
                }
            ]
        },
        {
            "character": "勉",
            "onyomi": "ベン",
            "kunyomi": "つと(める)",
            "meaning": "make efforts, endeavor, study",
            "compounds": [
                {
                    "word": "勉強",
                    "reading": "べんきょう",
                    "meaning": "study",
                    "sentence": "毎日2時間日本語を勉強しています。",
                    "sentence_en": "I study Japanese for 2 hours every day."
                },
                {
                    "word": "勤勉",
                    "reading": "きんべん",
                    "meaning": "diligent",
                    "sentence": "彼はとても勤勉な学生です。",
                    "sentence_en": "He is a very diligent student."
                },
                {
                    "word": "勉学",
                    "reading": "べんがく",
                    "meaning": "studies",
                    "sentence": "勉学に励んで良い成績を取りたいです。",
                    "sentence_en": "I want to study hard and get good grades."
                }
            ]
        },
        {
            "character": "冬",
            "onyomi": "トウ",
            "kunyomi": "ふゆ",
            "meaning": "winter",
            "compounds": [
                {
                    "word": "冬",
                    "reading": "ふゆ",
                    "meaning": "winter",
                    "sentence": "冬はスキーをするのが楽しいです。",
                    "sentence_en": "Skiing in winter is fun."
                },
                {
                    "word": "冬休み",
                    "reading": "ふゆやすみ",
                    "meaning": "winter vacation",
                    "sentence": "冬休みは家族と過ごします。",
                    "sentence_en": "I spend winter vacation with my family."
                },
                {
                    "word": "真冬",
                    "reading": "まふゆ",
                    "meaning": "midwinter",
                    "sentence": "真冬でも部屋の中は暖かいです。",
                    "sentence_en": "Even in midwinter, it is warm inside the room."
                }
            ]
        },
        {
            "character": "昼",
            "onyomi": "チュウ",
            "kunyomi": "ひる",
            "meaning": "daytime, noon",
            "compounds": [
                {
                    "word": "昼",
                    "reading": "ひる",
                    "meaning": "noon, daytime",
                    "sentence": "昼は学校で勉強し、夜は働きます。",
                    "sentence_en": "I study at school during the day and work at night."
                },
                {
                    "word": "昼休み",
                    "reading": "ひるやすみ",
                    "meaning": "lunch break",
                    "sentence": "昼休みに友達とおしゃべりをしました。",
                    "sentence_en": "I chatted with friends during lunch break."
                },
                {
                    "word": "昼寝",
                    "reading": "ひるね",
                    "meaning": "nap",
                    "sentence": "休日の午後に昼寝をしました。",
                    "sentence_en": "I took a nap on my day off afternoon."
                }
            ]
        },
        {
            "character": "茶",
            "onyomi": "チャ、サ",
            "kunyomi": "",
            "meaning": "tea, brown",
            "compounds": [
                {
                    "word": "お茶",
                    "reading": "おちゃ",
                    "meaning": "tea",
                    "sentence": "食後に温かいお茶を飲みます。",
                    "sentence_en": "I drink warm tea after meals."
                },
                {
                    "word": "茶色",
                    "reading": "ちゃいろ",
                    "meaning": "brown",
                    "sentence": "茶色い犬を飼っています。",
                    "sentence_en": "I have a brown dog."
                },
                {
                    "word": "喫茶店",
                    "reading": "きっさてん",
                    "meaning": "cafe",
                    "sentence": "喫茶店でケーキと紅茶を食べました。",
                    "sentence_en": "I had cake and black tea at the cafe."
                }
            ]
        },
        {
            "character": "弟",
            "onyomi": "テイ、ダイ、デ",
            "kunyomi": "おとうと",
            "meaning": "younger brother, brother",
            "compounds": [
                {
                    "word": "弟",
                    "reading": "おとうと",
                    "meaning": "younger brother",
                    "sentence": "弟は今年中学生になりました。",
                    "sentence_en": "My younger brother became a junior high student this year."
                },
                {
                    "word": "兄弟",
                    "reading": "きょうだい",
                    "meaning": "siblings",
                    "sentence": "私は三人兄弟の一番上です。",
                    "sentence_en": "I am the oldest of three siblings."
                },
                {
                    "word": "弟子",
                    "reading": "でし",
                    "meaning": "apprentice; disciple",
                    "sentence": "有名な料理人の弟子になりました。",
                    "sentence_en": "I became an apprentice to a famous chef."
                }
            ]
        },
        {
            "character": "牛",
            "onyomi": "ギュウ",
            "kunyomi": "うし",
            "meaning": "cow",
            "compounds": [
                {
                    "word": "牛",
                    "reading": "うし",
                    "meaning": "cow",
                    "sentence": "牧場でたくさんの牛を見ました。",
                    "sentence_en": "I saw many cows at the farm."
                },
                {
                    "word": "牛乳",
                    "reading": "ぎゅうにゅう",
                    "meaning": "milk",
                    "sentence": "毎朝コップ一杯の牛乳を飲みます。",
                    "sentence_en": "I drink a glass of milk every morning."
                },
                {
                    "word": "牛肉",
                    "reading": "ぎゅうにく",
                    "meaning": "beef",
                    "sentence": "この店は牛肉が美味しいです。",
                    "sentence_en": "The beef at this restaurant is delicious."
                }
            ]
        },
        {
            "character": "魚",
            "onyomi": "ギョ",
            "kunyomi": "うお、さかな",
            "meaning": "fish",
            "compounds": [
                {
                    "word": "魚",
                    "reading": "さかな",
                    "meaning": "fish",
                    "sentence": "スーパーで新鮮な魚を買いました。",
                    "sentence_en": "I bought fresh fish at the supermarket."
                },
                {
                    "word": "金魚",
                    "reading": "きんぎょ",
                    "meaning": "goldfish",
                    "sentence": "お祭りで金魚すくいをしました。",
                    "sentence_en": "I scooped goldfish at the festival."
                },
                {
                    "word": "焼き魚",
                    "reading": "やきざかな",
                    "meaning": "grilled fish",
                    "sentence": "日本の朝ご飯は焼き魚が多いです。",
                    "sentence_en": "Japanese breakfasts often feature grilled fish."
                }
            ]
        },
        {
            "character": "兄",
            "onyomi": "キョウ、ケイ",
            "kunyomi": "あに",
            "meaning": "elder brother",
            "compounds": [
                {
                    "word": "兄",
                    "reading": "あに",
                    "meaning": "elder brother",
                    "sentence": "兄は東京の大学に通っています。",
                    "sentence_en": "My older brother attends a university in Tokyo."
                },
                {
                    "word": "お兄さん",
                    "reading": "おにいさん",
                    "meaning": "older brother (polite)",
                    "sentence": "お兄さんはお元気ですか。",
                    "sentence_en": "Is your older brother doing well?"
                },
                {
                    "word": "兄弟",
                    "reading": "きょうだい",
                    "meaning": "siblings",
                    "sentence": "兄弟で仲良く遊んでいます。",
                    "sentence_en": "The siblings are playing nicely together."
                }
            ]
        },
        {
            "character": "犬",
            "onyomi": "ケン",
            "kunyomi": "いぬ",
            "meaning": "dog",
            "compounds": [
                {
                    "word": "犬",
                    "reading": "いぬ",
                    "meaning": "dog",
                    "sentence": "白い犬を公園で見かけました。",
                    "sentence_en": "I saw a white dog in the park."
                },
                {
                    "word": "子犬",
                    "reading": "こいぬ",
                    "meaning": "puppy",
                    "sentence": "とても可愛い子犬がいます。",
                    "sentence_en": "There is a very cute puppy."
                },
                {
                    "word": "番犬",
                    "reading": "ばんけん",
                    "meaning": "watchdog",
                    "sentence": "この犬は家を守る立派な番犬です。",
                    "sentence_en": "This dog is a fine watchdog protecting the house."
                }
            ]
        },
        {
            "character": "妹",
            "onyomi": "マイ",
            "kunyomi": "いもうと",
            "meaning": "younger sister",
            "compounds": [
                {
                    "word": "妹",
                    "reading": "いもうと",
                    "meaning": "younger sister",
                    "sentence": "妹は絵を描くのが大好きです。",
                    "sentence_en": "My younger sister loves drawing pictures."
                },
                {
                    "word": "姉妹",
                    "reading": "しまい",
                    "meaning": "sisters",
                    "sentence": "彼女たちはとても仲の良い姉妹です。",
                    "sentence_en": "They are very close sisters."
                },
                {
                    "word": "妹さん",
                    "reading": "いもうとさん",
                    "meaning": "someone's younger sister",
                    "sentence": "妹さんは何歳ですか。",
                    "sentence_en": "How old is your younger sister?"
                }
            ]
        },
        {
            "character": "姉",
            "onyomi": "シ",
            "kunyomi": "あね",
            "meaning": "elder sister",
            "compounds": [
                {
                    "word": "姉",
                    "reading": "あね",
                    "meaning": "elder sister",
                    "sentence": "姉は看護師として働いています。",
                    "sentence_en": "My older sister works as a nurse."
                },
                {
                    "word": "お姉さん",
                    "reading": "おねえさん",
                    "meaning": "older sister (polite)",
                    "sentence": "お姉さんは料理が上手ですね。",
                    "sentence_en": "Your older sister is good at cooking, isn't she?"
                },
                {
                    "word": "姉妹",
                    "reading": "しまい",
                    "meaning": "sisters",
                    "sentence": "姉妹で同じ服を着ています。",
                    "sentence_en": "The sisters are wearing the same clothes."
                }
            ]
        },
        {
            "character": "漢",
            "onyomi": "カン",
            "kunyomi": "",
            "meaning": "China, kanji, Chinese character (漢字)",
            "compounds": [
                {
                    "word": "漢字",
                    "reading": "かんじ",
                    "meaning": "kanji",
                    "sentence": "漢字の練習はとても大切です。",
                    "sentence_en": "Practicing kanji is very important."
                },
                {
                    "word": "漢和辞典",
                    "reading": "かんわじてん",
                    "meaning": "kanji dictionary",
                    "sentence": "漢和辞典で難しい字を調べました。",
                    "sentence_en": "I looked up a difficult character in a kanji dictionary."
                },
                {
                    "word": "漢方薬",
                    "reading": "かんぽうやく",
                    "meaning": "Chinese herbal medicine",
                    "sentence": "漢方薬を飲んで体調が良くなりました。",
                    "sentence_en": "I took Chinese herbal medicine and felt better."
                }
            ]
        },
        {
            "character": "晩",
            "onyomi": "バン",
            "kunyomi": "",
            "meaning": "night",
            "compounds": [
                {
                    "word": "今晩",
                    "reading": "こんばん",
                    "meaning": "tonight",
                    "sentence": "今晩は一緒にご飯を食べませんか。",
                    "sentence_en": "Won't you eat dinner together tonight?"
                },
                {
                    "word": "晩ご飯",
                    "reading": "ばんごはん",
                    "meaning": "dinner",
                    "sentence": "7時に晩ご飯を食べます。",
                    "sentence_en": "I eat dinner at 7 o'clock."
                },
                {
                    "word": "毎晩",
                    "reading": "まいばん",
                    "meaning": "every night",
                    "sentence": "毎晩寝る前に日記を書きます。",
                    "sentence_en": "I write in my diary every night before bed."
                }
            ]
        },
        {
            "character": "午",
            "onyomi": "ゴ",
            "kunyomi": "",
            "meaning": "noon",
            "compounds": [
                {
                    "word": "午前",
                    "reading": "ごぜん",
                    "meaning": "morning, a.m.",
                    "sentence": "午前中は図書館で勉強しました。",
                    "sentence_en": "I studied in the library during the morning."
                },
                {
                    "word": "午後",
                    "reading": "ごご",
                    "meaning": "afternoon, p.m.",
                    "sentence": "午後は友達とテニスの練習をします。",
                    "sentence_en": "I will practice tennis with my friend in the afternoon."
                },
                {
                    "word": "正午",
                    "reading": "しょうご",
                    "meaning": "noon",
                    "sentence": "正午に会議が始まります。",
                    "sentence_en": "The meeting starts at noon."
                }
            ]
        },
        {
            "character": "前",
            "onyomi": "ゼン",
            "kunyomi": "まえ",
            "meaning": "before, front, previous",
            "compounds": [
                {
                    "word": "前半",
                    "reading": "ぜんはん",
                    "meaning": "the first half",
                    "sentence": "映画の前半はとても面白かったです。",
                    "sentence_en": "The first half of the movie was very interesting."
                },
                {
                    "word": "名前",
                    "reading": "なまえ",
                    "meaning": "name",
                    "sentence": "ここにお名前を書いてください。",
                    "sentence_en": "Please write your name here."
                },
                {
                    "word": "前",
                    "reading": "まえ",
                    "meaning": "front; before",
                    "sentence": "駅の前で待ち合わせましょう。",
                    "sentence_en": "Let's meet in front of the station."
                }
            ]
        },
        {
            "character": "後",
            "onyomi": "ゴ、コウ",
            "kunyomi": "あと、のち、うしろ",
            "meaning": "after, later; back, behind",
            "compounds": [
                {
                    "word": "午後",
                    "reading": "ごご",
                    "meaning": "afternoon, p.m.",
                    "sentence": "午後3時に病院へ行きます。",
                    "sentence_en": "I will go to the hospital at 3 p.m."
                },
                {
                    "word": "後ろ",
                    "reading": "うしろ",
                    "meaning": "behind; back",
                    "sentence": "私の後ろに田中さんが座っています。",
                    "sentence_en": "Mr. Tanaka is sitting behind me."
                },
                {
                    "word": "最後",
                    "reading": "さいご",
                    "meaning": "last; end",
                    "sentence": "最後まで諦めないで頑張りましょう。",
                    "sentence_en": "Let's keep trying until the end without giving up."
                }
            ]
        },
        {
            "character": "毎",
            "onyomi": "マイ",
            "kunyomi": "",
            "meaning": "every",
            "compounds": [
                {
                    "word": "毎日",
                    "reading": "まいにち",
                    "meaning": "every day",
                    "sentence": "毎日朝6時に起きます。",
                    "sentence_en": "I wake up at 6 a.m. every day."
                },
                {
                    "word": "毎週",
                    "reading": "まいしゅう",
                    "meaning": "every week",
                    "sentence": "毎週土曜日に日本語のクラスがあります。",
                    "sentence_en": "There is a Japanese class every Saturday."
                },
                {
                    "word": "毎年",
                    "reading": "まいとし",
                    "meaning": "every year",
                    "sentence": "毎年夏に海へ行きます。",
                    "sentence_en": "I go to the sea every summer."
                }
            ]
        },
        {
            "character": "泳",
            "onyomi": "エイ",
            "kunyomi": "およ(ぐ)",
            "meaning": "swim",
            "compounds": [
                {
                    "word": "水泳",
                    "reading": "すいえい",
                    "meaning": "swimming",
                    "sentence": "水泳は体にとても良いスポーツです。",
                    "sentence_en": "Swimming is a sport that is very good for the body."
                },
                {
                    "word": "泳ぐ",
                    "reading": "およぐ",
                    "meaning": "to swim",
                    "sentence": "プールで500メートル泳ぎました。",
                    "sentence_en": "I swam 500 meters in the pool."
                },
                {
                    "word": "遠泳",
                    "reading": "えんえい",
                    "meaning": "long-distance swim",
                    "sentence": "夏休みに海で遠泳の練習をしました。",
                    "sentence_en": "I practiced long-distance swimming in the sea during summer break."
                }
            ]
        },
        {
            "character": "油",
            "onyomi": "ユ",
            "kunyomi": "あぶら",
            "meaning": "oil",
            "compounds": [
                {
                    "word": "石油",
                    "reading": "せきゆ",
                    "meaning": "petroleum",
                    "sentence": "石油は日本にとって重要な資源です。",
                    "sentence_en": "Petroleum is an important resource for Japan."
                },
                {
                    "word": "油",
                    "reading": "あぶら",
                    "meaning": "oil",
                    "sentence": "フライパンに少し油を引きました。",
                    "sentence_en": "I put a little oil in the frying pan."
                },
                {
                    "word": "醤油",
                    "reading": "しょうゆ",
                    "meaning": "soy sauce",
                    "sentence": "お刺身に醤油をつけて食べます。",
                    "sentence_en": "I eat sashimi with soy sauce."
                }
            ]
        },
        {
            "character": "酒",
            "onyomi": "シュ",
            "kunyomi": "さけ",
            "meaning": "rice wine, liquor",
            "compounds": [
                {
                    "word": "日本酒",
                    "reading": "にほんしゅ",
                    "meaning": "Japanese sake",
                    "sentence": "お父さんは日本酒が好きです。",
                    "sentence_en": "My father likes Japanese sake."
                },
                {
                    "word": "お酒",
                    "reading": "おさけ",
                    "meaning": "alcohol; liquor",
                    "sentence": "お酒は20歳になってから飲みましょう。",
                    "sentence_en": "Let's drink alcohol after turning 20."
                },
                {
                    "word": "居酒屋",
                    "reading": "いざかや",
                    "meaning": "Japanese pub",
                    "sentence": "金曜日の夜に友達と居酒屋へ行きました。",
                    "sentence_en": "I went to an izakaya with friends on Friday night."
                }
            ]
        },
        {
            "character": "校",
            "onyomi": "コウ",
            "kunyomi": "",
            "meaning": "school",
            "compounds": [
                {
                    "word": "学校",
                    "reading": "がっこう",
                    "meaning": "school",
                    "sentence": "学校へ歩いて通っています。",
                    "sentence_en": "I walk to school."
                },
                {
                    "word": "高校",
                    "reading": "こうこう",
                    "meaning": "high school",
                    "sentence": "妹は来年高校に入学します。",
                    "sentence_en": "My younger sister will enter high school next year."
                },
                {
                    "word": "校長",
                    "reading": "こうちょう",
                    "meaning": "school principal",
                    "sentence": "校長先生が朝礼で話をしました。",
                    "sentence_en": "The principal gave a talk at the morning assembly."
                }
            ]
        },
        {
            "character": "時",
            "onyomi": "ジ",
            "kunyomi": "とき",
            "meaning": "time, hour",
            "compounds": [
                {
                    "word": "一時間",
                    "reading": "いちじかん",
                    "meaning": "one hour",
                    "sentence": "毎日一時間読書をします。",
                    "sentence_en": "I read books for one hour every day."
                },
                {
                    "word": "時間",
                    "reading": "じかん",
                    "meaning": "time",
                    "sentence": "約束の時間に遅れないでください。",
                    "sentence_en": "Please don't be late for the appointed time."
                },
                {
                    "word": "時計",
                    "reading": "とけい",
                    "meaning": "watch; clock",
                    "sentence": "壁に大きな時計がかかっています。",
                    "sentence_en": "A big clock is hanging on the wall."
                }
            ]
        },
        {
            "character": "語",
            "onyomi": "ゴ",
            "kunyomi": "かた(る)",
            "meaning": "word, language",
            "compounds": [
                {
                    "word": "日本語",
                    "reading": "にほんご",
                    "meaning": "Japanese language",
                    "sentence": "日本語の勉強はとても楽しいです。",
                    "sentence_en": "Studying Japanese is very fun."
                },
                {
                    "word": "英語",
                    "reading": "えいご",
                    "meaning": "English",
                    "sentence": "英語の歌を歌うのが好きです。",
                    "sentence_en": "I like singing English songs."
                },
                {
                    "word": "語る",
                    "reading": "かたる",
                    "meaning": "to talk; to tell",
                    "sentence": "将来の夢について語り合いました。",
                    "sentence_en": "We talked about our future dreams."
                }
            ]
        },
        {
            "character": "宅",
            "onyomi": "タク",
            "kunyomi": "",
            "meaning": "house, home, residence",
            "compounds": [
                {
                    "word": "自宅",
                    "reading": "じたく",
                    "meaning": "my house",
                    "sentence": "今日は自宅で仕事をする日です。",
                    "sentence_en": "Today is a day I work from home."
                },
                {
                    "word": "お宅",
                    "reading": "おたく",
                    "meaning": "someone's home",
                    "sentence": "先生のお宅を訪問しました。",
                    "sentence_en": "I visited the teacher's home."
                },
                {
                    "word": "帰宅",
                    "reading": "きたく",
                    "meaning": "returning home",
                    "sentence": "いつも7時ごろに帰宅します。",
                    "sentence_en": "I usually return home around 7 o'clock."
                }
            ]
        },
        {
            "character": "客",
            "onyomi": "キャク",
            "kunyomi": "",
            "meaning": "guest, customer",
            "compounds": [
                {
                    "word": "乗客",
                    "reading": "じょうきゃく",
                    "meaning": "passenger",
                    "sentence": "電車にはたくさんの乗客が乗っていました。",
                    "sentence_en": "Many passengers were riding the train."
                },
                {
                    "word": "お客さん",
                    "reading": "おきゃくさん",
                    "meaning": "customer; guest",
                    "sentence": "店にお客さんがたくさん来ました。",
                    "sentence_en": "Many customers came to the shop."
                },
                {
                    "word": "観客",
                    "reading": "かんきゃく",
                    "meaning": "spectator; audience",
                    "sentence": "試合会場は観客でいっぱいでした。",
                    "sentence_en": "The stadium was full of spectators."
                }
            ]
        },
        {
            "character": "薬",
            "onyomi": "ヤク",
            "kunyomi": "くすり",
            "meaning": "medicine",
            "compounds": [
                {
                    "word": "薬局",
                    "reading": "やっきょく",
                    "meaning": "pharmacy",
                    "sentence": "薬局で風邪薬を買いました。",
                    "sentence_en": "I bought cold medicine at the pharmacy."
                },
                {
                    "word": "薬",
                    "reading": "くすり",
                    "meaning": "medicine",
                    "sentence": "食後にこの薬を飲んでください。",
                    "sentence_en": "Please take this medicine after meals."
                },
                {
                    "word": "目薬",
                    "reading": "めぐすり",
                    "meaning": "eye drops",
                    "sentence": "目が疲れたので目薬をさしました。",
                    "sentence_en": "My eyes were tired so I used eye drops."
                }
            ]
        },
        {
            "character": "今",
            "onyomi": "コン",
            "kunyomi": "いま",
            "meaning": "now, present",
            "compounds": [
                {
                    "word": "今月",
                    "reading": "こんげつ",
                    "meaning": "this month",
                    "sentence": "今月はテストがたくさんあります。",
                    "sentence_en": "There are many tests this month."
                },
                {
                    "word": "今日",
                    "reading": "きょう",
                    "meaning": "today",
                    "sentence": "今日はとても良い天気ですね。",
                    "sentence_en": "The weather is very nice today."
                },
                {
                    "word": "今",
                    "reading": "いま",
                    "meaning": "now",
                    "sentence": "今ちょうど家に着いたところです。",
                    "sentence_en": "I have just arrived home right now."
                }
            ]
        },
        {
            "character": "雪",
            "onyomi": "セツ",
            "kunyomi": "ゆき",
            "meaning": "snow",
            "compounds": [
                {
                    "word": "雪国",
                    "reading": "ゆきぐに",
                    "meaning": "snowy country",
                    "sentence": "新潟は有名な雪国です。",
                    "sentence_en": "Niigata is a famous snowy region."
                },
                {
                    "word": "雪",
                    "reading": "ゆき",
                    "meaning": "snow",
                    "sentence": "朝からずっと雪が降っています。",
                    "sentence_en": "It has been snowing since morning."
                },
                {
                    "word": "大雪",
                    "reading": "おおゆき",
                    "meaning": "heavy snow",
                    "sentence": "大雪で電車が止まってしまいました。",
                    "sentence_en": "The trains stopped because of heavy snow."
                }
            ]
        },
        {
            "character": "雲",
            "onyomi": "ウン",
            "kunyomi": "くも",
            "meaning": "cloud",
            "compounds": [
                {
                    "word": "雲",
                    "reading": "くも",
                    "meaning": "a cloud",
                    "sentence": "空に白い雲が浮かんでいます。",
                    "sentence_en": "White clouds are floating in the sky."
                },
                {
                    "word": "雨雲",
                    "reading": "あまぐも",
                    "meaning": "rain cloud",
                    "sentence": "暗い雨雲が近づいてきました。",
                    "sentence_en": "Dark rain clouds are approaching."
                },
                {
                    "word": "雲海",
                    "reading": "うんかい",
                    "meaning": "sea of clouds",
                    "sentence": "山の頂上からきれいな雲海が見えました。",
                    "sentence_en": "A beautiful sea of clouds was visible from the mountain peak."
                }
            ]
        },
        {
            "character": "電",
            "onyomi": "デン",
            "kunyomi": "",
            "meaning": "electricity",
            "compounds": [
                {
                    "word": "電話",
                    "reading": "でんわ",
                    "meaning": "telephone",
                    "sentence": "母に電話をかけました。",
                    "sentence_en": "I called my mother on the phone."
                },
                {
                    "word": "電車",
                    "reading": "でんしゃ",
                    "meaning": "train",
                    "sentence": "毎朝電車に乗って学校へ行きます。",
                    "sentence_en": "I take the train to school every morning."
                },
                {
                    "word": "電気",
                    "reading": "でんき",
                    "meaning": "electricity; light",
                    "sentence": "部屋を出るときは電気を消してください。",
                    "sentence_en": "Please turn off the light when leaving the room."
                }
            ]
        },
        {
            "character": "疲",
            "onyomi": "ヒ",
            "kunyomi": "つか(れる)",
            "meaning": "fatigue, worn out",
            "compounds": [
                {
                    "word": "疲れる",
                    "reading": "つかれる",
                    "meaning": "to be tired",
                    "sentence": "一日中歩いたのでとても疲れました。",
                    "sentence_en": "I got very tired from walking all day."
                },
                {
                    "word": "疲れ",
                    "reading": "つかれ",
                    "meaning": "fatigue",
                    "sentence": "温泉に入って疲れを取りたいです。",
                    "sentence_en": "I want to soak in a hot spring to relieve my fatigue."
                },
                {
                    "word": "疲労",
                    "reading": "ひろう",
                    "meaning": "exhaustion",
                    "sentence": "疲労がたまっているのでよく寝ます。",
                    "sentence_en": "Exhaustion has built up, so I will sleep well."
                }
            ]
        },
        {
            "character": "痛",
            "onyomi": "ツウ",
            "kunyomi": "いた(い)、いた(む)",
            "meaning": "pain",
            "compounds": [
                {
                    "word": "頭痛",
                    "reading": "ずつう",
                    "meaning": "headache",
                    "sentence": "朝から頭痛がしてつらいです。",
                    "sentence_en": "I have had a headache since morning and it's tough."
                },
                {
                    "word": "痛い",
                    "reading": "いたい",
                    "meaning": "painful",
                    "sentence": "昨日転んで膝が痛いです。",
                    "sentence_en": "I fell yesterday and my knee hurts."
                },
                {
                    "word": "腹痛",
                    "reading": "ふくつう",
                    "meaning": "stomachache",
                    "sentence": "冷たいものを飲みすぎて腹痛になりました。",
                    "sentence_en": "I drank too much cold stuff and got a stomachache."
                }
            ]
        },
        {
            "character": "国",
            "onyomi": "コク",
            "kunyomi": "くに",
            "meaning": "country",
            "compounds": [
                {
                    "word": "外国人",
                    "reading": "がいこくじん",
                    "meaning": "foreigner",
                    "sentence": "最近この町に外国人が増えました。",
                    "sentence_en": "Recently the number of foreigners in this town has increased."
                },
                {
                    "word": "国",
                    "reading": "くに",
                    "meaning": "country",
                    "sentence": "来年自分の国へ帰ります。",
                    "sentence_en": "I will return to my country next year."
                },
                {
                    "word": "国際",
                    "reading": "こくさい",
                    "meaning": "international",
                    "sentence": "国際交流のイベントに参加しました。",
                    "sentence_en": "I participated in an international exchange event."
                }
            ]
        },
        {
            "character": "回",
            "onyomi": "カイ",
            "kunyomi": "まわ(る)、まわ(す)",
            "meaning": "turn, round",
            "compounds": [
                {
                    "word": "一回",
                    "reading": "いっかい",
                    "meaning": "once",
                    "sentence": "一日に一回は外を散歩します。",
                    "sentence_en": "I take a walk outside at least once a day."
                },
                {
                    "word": "回る",
                    "reading": "まわる",
                    "meaning": "to turn; to go around",
                    "sentence": "地球は太陽の周りを回っています。",
                    "sentence_en": "The Earth revolves around the Sun."
                },
                {
                    "word": "今回",
                    "reading": "こんかい",
                    "meaning": "this time",
                    "sentence": "今回の旅行はとても楽しかったです。",
                    "sentence_en": "This trip was very enjoyable."
                }
            ]
        },
        {
            "character": "困",
            "onyomi": "コン",
            "kunyomi": "こま(る)",
            "meaning": "trouble",
            "compounds": [
                {
                    "word": "困難",
                    "reading": "こんなん",
                    "meaning": "difficult",
                    "sentence": "困難な状況でも諦めません。",
                    "sentence_en": "Even in difficult situations, I won't give up."
                },
                {
                    "word": "困る",
                    "reading": "こまる",
                    "meaning": "to be troubled",
                    "sentence": "道が分からなくて困っています。",
                    "sentence_en": "I am in trouble because I don't know the way."
                },
                {
                    "word": "困窮",
                    "reading": "こんきゅう",
                    "meaning": "hardship",
                    "sentence": "困窮している人々を助けたいです。",
                    "sentence_en": "I want to help people in hardship."
                }
            ]
        },
        {
            "character": "閉",
            "onyomi": "ヘイ",
            "kunyomi": "し(まる)、し(める)、と(じる)",
            "meaning": "close",
            "compounds": [
                {
                    "word": "閉店",
                    "reading": "へいてん",
                    "meaning": "closing a store",
                    "sentence": "この店は夜9時に閉店します。",
                    "sentence_en": "This store closes at 9 p.m."
                },
                {
                    "word": "閉める",
                    "reading": "しめる",
                    "meaning": "to close (something)",
                    "sentence": "寒いのでドアを閉めてください。",
                    "sentence_en": "It's cold, so please close the door."
                },
                {
                    "word": "閉じる",
                    "reading": "とじる",
                    "meaning": "to shut; to close (eyes/book)",
                    "sentence": "目を閉じて深呼吸をしましょう。",
                    "sentence_en": "Let's close our eyes and take a deep breath."
                }
            ]
        },
        {
            "character": "遠",
            "onyomi": "エン",
            "kunyomi": "とお(い)",
            "meaning": "far, remote",
            "compounds": [
                {
                    "word": "遠足",
                    "reading": "えんそく",
                    "meaning": "a picnic; field trip",
                    "sentence": "晴れたら公園へ遠足に行きます。",
                    "sentence_en": "If it's sunny, we'll go on a field trip to the park."
                },
                {
                    "word": "遠い",
                    "reading": "とおい",
                    "meaning": "far",
                    "sentence": "駅はここから少し遠いです。",
                    "sentence_en": "The station is a little far from here."
                },
                {
                    "word": "遠慮",
                    "reading": "えんりょ",
                    "meaning": "hesitation; restraint",
                    "sentence": "遠慮しないでたくさん食べてください。",
                    "sentence_en": "Please don't hold back and eat a lot."
                }
            ]
        },
        {
            "character": "速",
            "onyomi": "ソク",
            "kunyomi": "はや(い)",
            "meaning": "speedy",
            "compounds": [
                {
                    "word": "速度",
                    "reading": "そくど",
                    "meaning": "speed",
                    "sentence": "車の速度を落としてください。",
                    "sentence_en": "Please reduce the car's speed."
                },
                {
                    "word": "速い",
                    "reading": "はやい",
                    "meaning": "fast",
                    "sentence": "新幹線はとても速いです。",
                    "sentence_en": "The bullet train is very fast."
                },
                {
                    "word": "高速道路",
                    "reading": "こうそくどうろ",
                    "meaning": "expressway",
                    "sentence": "高速道路を使って大阪へ行きました。",
                    "sentence_en": "I went to Osaka using the expressway."
                }
            ]
        },
        {
            "character": "遅",
            "onyomi": "チ",
            "kunyomi": "おそ(い)、おく(れる)",
            "meaning": "slow, late",
            "compounds": [
                {
                    "word": "遅刻",
                    "reading": "ちこく",
                    "meaning": "being late",
                    "sentence": "寝坊して学校に遅刻しました。",
                    "sentence_en": "I overslept and was late for school."
                },
                {
                    "word": "遅い",
                    "reading": "おそい",
                    "meaning": "slow; late",
                    "sentence": "今日は帰るのが遅くなりました。",
                    "sentence_en": "I got home late today."
                },
                {
                    "word": "遅れる",
                    "reading": "おくれる",
                    "meaning": "to be late; delayed",
                    "sentence": "雪で電車が10分遅れています。",
                    "sentence_en": "The train is delayed by 10 minutes due to snow."
                }
            ]
        },
        {
            "character": "晴",
            "onyomi": "セイ",
            "kunyomi": "は(れる)、は(れ)",
            "meaning": "fine, clear up",
            "compounds": [
                {
                    "word": "晴天",
                    "reading": "せいてん",
                    "meaning": "fine weather",
                    "sentence": "今日は雲一つない晴天です。",
                    "sentence_en": "Today is fine weather without a single cloud."
                },
                {
                    "word": "晴れる",
                    "reading": "はれる",
                    "meaning": "to clear up",
                    "sentence": "明日は晴れるといいですね。",
                    "sentence_en": "I hope it clears up tomorrow."
                },
                {
                    "word": "晴れ",
                    "reading": "はれ",
                    "meaning": "sunny weather",
                    "sentence": "天気予報によると明日は晴れです。",
                    "sentence_en": "According to the weather forecast, tomorrow will be sunny."
                }
            ]
        },
        {
            "character": "静",
            "onyomi": "セイ",
            "kunyomi": "しず(か)",
            "meaning": "silent, still",
            "compounds": [
                {
                    "word": "静止",
                    "reading": "せいし",
                    "meaning": "standing still",
                    "sentence": "カメラの前で静止してください。",
                    "sentence_en": "Please stand still in front of the camera."
                },
                {
                    "word": "静か",
                    "reading": "しずか",
                    "meaning": "quiet",
                    "sentence": "図書館の中はとても静かです。",
                    "sentence_en": "It is very quiet inside the library."
                },
                {
                    "word": "静まる",
                    "reading": "しずまる",
                    "meaning": "to calm down",
                    "sentence": "夜になると町が静まります。",
                    "sentence_en": "When night falls, the town becomes quiet."
                }
            ]
        },
        {
            "character": "寺",
            "onyomi": "ジ",
            "kunyomi": "てら",
            "meaning": "temple",
            "compounds": [
                {
                    "word": "東大寺",
                    "reading": "とうだいじ",
                    "meaning": "Todaiji Temple",
                    "sentence": "奈良の東大寺へ観光に行きました。",
                    "sentence_en": "I went sightseeing at Todaiji Temple in Nara."
                },
                {
                    "word": "お寺",
                    "reading": "おてら",
                    "meaning": "temple",
                    "sentence": "京都には古いお寺がたくさんあります。",
                    "sentence_en": "There are many old temples in Kyoto."
                },
                {
                    "word": "寺院",
                    "reading": "じいん",
                    "meaning": "temples",
                    "sentence": "歴史ある寺院を見学しました。",
                    "sentence_en": "I visited historical temples."
                }
            ]
        },
        {
            "character": "荷",
            "onyomi": "カ",
            "kunyomi": "に",
            "meaning": "load",
            "compounds": [
                {
                    "word": "荷物",
                    "reading": "にもつ",
                    "meaning": "luggage",
                    "sentence": "荷物をロッカーに預けました。",
                    "sentence_en": "I left my luggage in a locker."
                },
                {
                    "word": "重荷",
                    "reading": "おもに",
                    "meaning": "heavy burden",
                    "sentence": "心の重荷が下りました。",
                    "sentence_en": "A heavy burden was lifted from my heart."
                },
                {
                    "word": "出荷",
                    "reading": "しゅっか",
                    "meaning": "shipment",
                    "sentence": "新鮮な野菜を朝出荷します。",
                    "sentence_en": "Fresh vegetables are shipped in the morning."
                }
            ]
        },
        {
            "character": "友",
            "onyomi": "ユウ",
            "kunyomi": "とも",
            "meaning": "friend",
            "compounds": [
                {
                    "word": "友人",
                    "reading": "ゆうじん",
                    "meaning": "a friend",
                    "sentence": "週末に友人とカフェで会いました。",
                    "sentence_en": "I met a friend at a cafe on the weekend."
                },
                {
                    "word": "友達",
                    "reading": "ともだち",
                    "meaning": "friend",
                    "sentence": "日本の友達とよく電話で話します。",
                    "sentence_en": "I often talk on the phone with my Japanese friend."
                },
                {
                    "word": "親友",
                    "reading": "しんゆう",
                    "meaning": "best friend",
                    "sentence": "高校時代からの親友がいます。",
                    "sentence_en": "I have a best friend from high school."
                }
            ]
        },
        {
            "character": "父",
            "onyomi": "フ",
            "kunyomi": "ちち",
            "meaning": "father",
            "compounds": [
                {
                    "word": "父母",
                    "reading": "ふぼ",
                    "meaning": "parents",
                    "sentence": "父母に感謝の気持ちを伝えました。",
                    "sentence_en": "I expressed my gratitude to my parents."
                },
                {
                    "word": "父",
                    "reading": "ちち",
                    "meaning": "father (own)",
                    "sentence": "父は毎朝新聞を読みます。",
                    "sentence_en": "My father reads the newspaper every morning."
                },
                {
                    "word": "お父さん",
                    "reading": "おとうさん",
                    "meaning": "father (polite)",
                    "sentence": "お父さんのお仕事は何ですか。",
                    "sentence_en": "What is your father's job?"
                }
            ]
        },
        {
            "character": "母",
            "onyomi": "ボ",
            "kunyomi": "はは",
            "meaning": "mother",
            "compounds": [
                {
                    "word": "母国",
                    "reading": "ぼこく",
                    "meaning": "one's motherland",
                    "sentence": "いつか母国で働きたいです。",
                    "sentence_en": "I want to work in my homeland someday."
                },
                {
                    "word": "母",
                    "reading": "はは",
                    "meaning": "mother (own)",
                    "sentence": "母は料理がとても上手です。",
                    "sentence_en": "My mother is very good at cooking."
                },
                {
                    "word": "お母さん",
                    "reading": "おかあさん",
                    "meaning": "mother (polite)",
                    "sentence": "お母さんによろしくお伝えください。",
                    "sentence_en": "Please give my regards to your mother."
                }
            ]
        },
        {
            "character": "夫",
            "onyomi": "フ、フウ",
            "kunyomi": "おっと",
            "meaning": "husband",
            "compounds": [
                {
                    "word": "夫人",
                    "reading": "ふじん",
                    "meaning": "Mrs., madam",
                    "sentence": "社長夫人もパーティーに出席しました。",
                    "sentence_en": "The president's wife also attended the party."
                },
                {
                    "word": "夫",
                    "reading": "おっと",
                    "meaning": "husband",
                    "sentence": "夫と一緒に夕食を作りました。",
                    "sentence_en": "I made dinner together with my husband."
                },
                {
                    "word": "丈夫",
                    "reading": "じょうぶ",
                    "meaning": "strong; sturdy",
                    "sentence": "この靴はとても丈夫で長持ちします。",
                    "sentence_en": "These shoes are very sturdy and long-lasting."
                }
            ]
        },
        {
            "character": "妻",
            "onyomi": "サイ",
            "kunyomi": "つま",
            "meaning": "wife",
            "compounds": [
                {
                    "word": "夫妻",
                    "reading": "ふさい",
                    "meaning": "husband and wife",
                    "sentence": "田中夫妻を夕食に招きました。",
                    "sentence_en": "We invited Mr. and Mrs. Tanaka to dinner."
                },
                {
                    "word": "妻",
                    "reading": "つま",
                    "meaning": "wife",
                    "sentence": "妻はピアノの先生をしています。",
                    "sentence_en": "My wife is a piano teacher."
                },
                {
                    "word": "夫婦",
                    "reading": "ふうふ",
                    "meaning": "married couple",
                    "sentence": "仲の良い夫婦ですね。",
                    "sentence_en": "They are a happy married couple."
                }
            ]
        },
        {
            "character": "彼",
            "onyomi": "ヒ",
            "kunyomi": "かれ、かの-",
            "meaning": "he",
            "compounds": [
                {
                    "word": "彼女",
                    "reading": "かのじょ",
                    "meaning": "she, girlfriend",
                    "sentence": "彼女は英語とフランス語が話せます。",
                    "sentence_en": "She can speak English and French."
                },
                {
                    "word": "彼",
                    "reading": "かれ",
                    "meaning": "he; boyfriend",
                    "sentence": "彼はとても親切な人です。",
                    "sentence_en": "He is a very kind person."
                },
                {
                    "word": "彼ら",
                    "reading": "かれら",
                    "meaning": "they",
                    "sentence": "彼らは同じクラスの学生です。",
                    "sentence_en": "They are students in the same class."
                }
            ]
        },
        {
            "character": "奥",
            "onyomi": "オウ",
            "kunyomi": "おく",
            "meaning": "deep, inside, interior",
            "compounds": [
                {
                    "word": "奥さん",
                    "reading": "おくさん",
                    "meaning": "someone's wife",
                    "sentence": "佐藤さんの奥さんはとても優しいです。",
                    "sentence_en": "Mr. Sato's wife is very kind."
                },
                {
                    "word": "奥",
                    "reading": "おく",
                    "meaning": "inner part; back",
                    "sentence": "部屋の奥に本棚があります。",
                    "sentence_en": "There is a bookshelf at the back of the room."
                },
                {
                    "word": "奥深い",
                    "reading": "おくぶかい",
                    "meaning": "profound; deep",
                    "sentence": "日本の茶道はとても奥深いです。",
                    "sentence_en": "Japanese tea ceremony is very profound."
                }
            ]
        },
        {
            "character": "気",
            "onyomi": "キ",
            "kunyomi": "",
            "meaning": "spirit, mind, air, atmosphere",
            "compounds": [
                {
                    "word": "天気",
                    "reading": "てんき",
                    "meaning": "weather",
                    "sentence": "今日はいい天気ですね。",
                    "sentence_en": "Today is nice weather, isn't it?"
                },
                {
                    "word": "元気",
                    "reading": "げんき",
                    "meaning": "healthy; energetic",
                    "sentence": "いつも元気でいてください。",
                    "sentence_en": "Please always stay healthy."
                },
                {
                    "word": "気持ち",
                    "reading": "きもち",
                    "meaning": "feeling",
                    "sentence": "新しい朝は気持ちがいいです。",
                    "sentence_en": "A new morning feels refreshing."
                }
            ]
        },
        {
            "character": "名",
            "onyomi": "メイ、ミョウ",
            "kunyomi": "な",
            "meaning": "name, famous, members",
            "compounds": [
                {
                    "word": "名前",
                    "reading": "なまえ",
                    "meaning": "a name",
                    "sentence": "お名前は何ですか。",
                    "sentence_en": "What is your name?"
                },
                {
                    "word": "有名",
                    "reading": "ゆうめい",
                    "meaning": "famous",
                    "sentence": "ここは有名な観光地です。",
                    "sentence_en": "This is a famous tourist spot."
                },
                {
                    "word": "名刺",
                    "reading": "めいし",
                    "meaning": "business card",
                    "sentence": "会議の前に名刺を交換しました。",
                    "sentence_en": "We exchanged business cards before the meeting."
                }
            ]
        },
        {
            "character": "便",
            "onyomi": "ベン、ビン",
            "kunyomi": "たよ(り)",
            "meaning": "current, traffic, convenience",
            "compounds": [
                {
                    "word": "便利",
                    "reading": "べんり",
                    "meaning": "convenient",
                    "sentence": "駅の近くに住むととても便利です。",
                    "sentence_en": "Living near the station is very convenient."
                },
                {
                    "word": "不便",
                    "reading": "ふべん",
                    "meaning": "inconvenient",
                    "sentence": "バスが一時間に一本しかなくて不便です。",
                    "sentence_en": "It's inconvenient because the bus only comes once an hour."
                },
                {
                    "word": "郵便局",
                    "reading": "ゆうびんきょく",
                    "meaning": "post office",
                    "sentence": "郵便局で荷物を送りました。",
                    "sentence_en": "I sent a package at the post office."
                }
            ]
        },
        {
            "character": "利",
            "onyomi": "リ",
            "kunyomi": "き(く)",
            "meaning": "profit, proficient",
            "compounds": [
                {
                    "word": "利用",
                    "reading": "りよう",
                    "meaning": "use",
                    "sentence": "毎日電車を利用しています。",
                    "sentence_en": "I use the train every day."
                },
                {
                    "word": "便利",
                    "reading": "べんり",
                    "meaning": "convenient",
                    "sentence": "スマホはとても便利な道具です。",
                    "sentence_en": "A smartphone is a very convenient tool."
                },
                {
                    "word": "有利",
                    "reading": "ゆうり",
                    "meaning": "advantageous",
                    "sentence": "英語ができると就職に有利です。",
                    "sentence_en": "Being able to speak English is advantageous for getting a job."
                }
            ]
        },
        {
            "character": "若",
            "onyomi": "ジャク",
            "kunyomi": "わか(い)",
            "meaning": "young",
            "compounds": [
                {
                    "word": "若者",
                    "reading": "わかもの",
                    "meaning": "young person",
                    "sentence": "若者の間でこの服が流行っています。",
                    "sentence_en": "These clothes are trendy among young people."
                },
                {
                    "word": "若い",
                    "reading": "わかい",
                    "meaning": "young",
                    "sentence": "先生はとても若く見えます。",
                    "sentence_en": "The teacher looks very young."
                },
                {
                    "word": "若干",
                    "reading": "じゃっかん",
                    "meaning": "slightly; somewhat",
                    "sentence": "予定が若干変更になりました。",
                    "sentence_en": "The schedule changed slightly."
                }
            ]
        },
        {
            "character": "忙",
            "onyomi": "ボウ",
            "kunyomi": "いそが(しい)",
            "meaning": "busy",
            "compounds": [
                {
                    "word": "多忙",
                    "reading": "たぼう",
                    "meaning": "very busy",
                    "sentence": "彼は多忙な毎日を送っています。",
                    "sentence_en": "He leads a very busy daily life."
                },
                {
                    "word": "忙しい",
                    "reading": "いそがしい",
                    "meaning": "busy",
                    "sentence": "今週は仕事がとても忙しいです。",
                    "sentence_en": "Work is very busy this week."
                },
                {
                    "word": "忙しさ",
                    "reading": "いそがしさ",
                    "meaning": "busyness",
                    "sentence": "忙しさのあまり昼ご飯を忘れました。",
                    "sentence_en": "I was so busy that I forgot lunch."
                }
            ]
        },
        {
            "character": "出",
            "onyomi": "シュツ、シュッ",
            "kunyomi": "で(る)、だ(す)",
            "meaning": "come out, go out",
            "compounds": [
                {
                    "word": "出口",
                    "reading": "でぐち",
                    "meaning": "exit",
                    "sentence": "改札を出て右が出口です。",
                    "sentence_en": "Go through the ticket gate and the exit is on the right."
                },
                {
                    "word": "出る",
                    "reading": "でる",
                    "meaning": "to leave; go out",
                    "sentence": "朝8時に家を出ます。",
                    "sentence_en": "I leave home at 8 a.m."
                },
                {
                    "word": "出す",
                    "reading": "だす",
                    "meaning": "to take out; submit",
                    "sentence": "来週までにレポートを出してください。",
                    "sentence_en": "Please submit the report by next week."
                }
            ]
        },
        {
            "character": "入",
            "onyomi": "ニュウ",
            "kunyomi": "はい(る)、い(れる)",
            "meaning": "enter, put in",
            "compounds": [
                {
                    "word": "入学",
                    "reading": "にゅうがく",
                    "meaning": "entering a school",
                    "sentence": "4月に日本の大学に入学しました。",
                    "sentence_en": "I entered a Japanese university in April."
                },
                {
                    "word": "入る",
                    "reading": "はいる",
                    "meaning": "to enter",
                    "sentence": "どうぞ中に入ってください。",
                    "sentence_en": "Please come inside."
                },
                {
                    "word": "入れる",
                    "reading": "いれる",
                    "meaning": "to put in",
                    "sentence": "コーヒーに砂糖を入れますか。",
                    "sentence_en": "Do you put sugar in your coffee?"
                }
            ]
        },
        {
            "character": "乗",
            "onyomi": "ジョウ",
            "kunyomi": "の(る)、の(せる)",
            "meaning": "ride",
            "compounds": [
                {
                    "word": "乗車",
                    "reading": "じょうしゃ",
                    "meaning": "boarding a train",
                    "sentence": "乗車券を買ってからホームへ行きます。",
                    "sentence_en": "I buy a boarding ticket and then go to the platform."
                },
                {
                    "word": "乗る",
                    "reading": "のる",
                    "meaning": "to ride",
                    "sentence": "電車に乗って東京へ行きます。",
                    "sentence_en": "I ride the train to Tokyo."
                },
                {
                    "word": "乗り換え",
                    "reading": "のりかえ",
                    "meaning": "transfer (trains)",
                    "sentence": "新宿駅で山手線に乗り換えます。",
                    "sentence_en": "I transfer to the Yamanote Line at Shinjuku Station."
                }
            ]
        },
        {
            "character": "降",
            "onyomi": "コウ",
            "kunyomi": "お(りる)、ふ(る)、お(ろす)",
            "meaning": "descend",
            "compounds": [
                {
                    "word": "降りる",
                    "reading": "おりる",
                    "meaning": "to get off",
                    "sentence": "次の駅で電車を降ります。",
                    "sentence_en": "I will get off the train at the next station."
                },
                {
                    "word": "降る",
                    "reading": "ふる",
                    "meaning": "to fall (rain/snow)",
                    "sentence": "午後から雨が降るそうです。",
                    "sentence_en": "They say it will rain from the afternoon."
                },
                {
                    "word": "降車",
                    "reading": "こうしゃ",
                    "meaning": "alighting; getting off",
                    "sentence": "降車口は前の方にあります。",
                    "sentence_en": "The exit door is toward the front."
                }
            ]
        },
        {
            "character": "渡",
            "onyomi": "ト",
            "kunyomi": "わた(る)、わた(す)",
            "meaning": "cross",
            "compounds": [
                {
                    "word": "渡米",
                    "reading": "とべい",
                    "meaning": "visit to the U.S.A.",
                    "sentence": "来年研究のために渡米します。",
                    "sentence_en": "Next year I will go to the U.S. for research."
                },
                {
                    "word": "渡る",
                    "reading": "わたる",
                    "meaning": "to cross",
                    "sentence": "横断歩道を渡って学校へ行きます。",
                    "sentence_en": "I cross the crosswalk to go to school."
                },
                {
                    "word": "渡す",
                    "reading": "わたす",
                    "meaning": "to hand over",
                    "sentence": "先生に宿題を渡しました。",
                    "sentence_en": "I handed my homework to the teacher."
                }
            ]
        },
        {
            "character": "働",
            "onyomi": "ドウ",
            "kunyomi": "はたら(く)",
            "meaning": "work",
            "compounds": [
                {
                    "word": "労働",
                    "reading": "ろうどう",
                    "meaning": "labor",
                    "sentence": "労働時間を短くする工夫をしています。",
                    "sentence_en": "They are making efforts to shorten working hours."
                },
                {
                    "word": "働く",
                    "reading": "はたらく",
                    "meaning": "to work",
                    "sentence": "将来は日本の会社で働きたいです。",
                    "sentence_en": "In the future, I want to work at a Japanese company."
                },
                {
                    "word": "共働き",
                    "reading": "ともばたらき",
                    "meaning": "dual-income household",
                    "sentence": "両親は共働きで忙しいです。",
                    "sentence_en": "Both of my parents work and are busy."
                }
            ]
        },
        {
            "character": "右",
            "onyomi": "ウ、ユウ",
            "kunyomi": "みぎ",
            "meaning": "right",
            "compounds": [
                {
                    "word": "右手",
                    "reading": "みぎて",
                    "meaning": "right hand",
                    "sentence": "右手でペンを持って書きます。",
                    "sentence_en": "I hold the pen and write with my right hand."
                },
                {
                    "word": "右",
                    "reading": "みぎ",
                    "meaning": "right",
                    "sentence": "次の角を右に曲がってください。",
                    "sentence_en": "Please turn right at the next corner."
                },
                {
                    "word": "左右",
                    "reading": "さゆう",
                    "meaning": "left and right",
                    "sentence": "道を渡る前に左右をよく見ましょう。",
                    "sentence_en": "Let's look carefully left and right before crossing the street."
                }
            ]
        },
        {
            "character": "左",
            "onyomi": "サ",
            "kunyomi": "ひだり",
            "meaning": "left",
            "compounds": [
                {
                    "word": "左手",
                    "reading": "ひだりて",
                    "meaning": "left hand",
                    "sentence": "左手に時計をしています。",
                    "sentence_en": "I wear my watch on my left hand."
                },
                {
                    "word": "左",
                    "reading": "ひだり",
                    "meaning": "left",
                    "sentence": "銀行は郵便局の左隣にあります。",
                    "sentence_en": "The bank is to the left of the post office."
                },
                {
                    "word": "左側",
                    "reading": "ひだりがわ",
                    "meaning": "left side",
                    "sentence": "道路の左側を歩いてください。",
                    "sentence_en": "Please walk on the left side of the road."
                }
            ]
        },
        {
            "character": "東",
            "onyomi": "トウ",
            "kunyomi": "ひがし",
            "meaning": "east",
            "compounds": [
                {
                    "word": "東口",
                    "reading": "ひがしぐち",
                    "meaning": "east gate",
                    "sentence": "駅の東口で待ち合わせしましょう。",
                    "sentence_en": "Let's meet at the east exit of the station."
                },
                {
                    "word": "東",
                    "reading": "ひがし",
                    "meaning": "east",
                    "sentence": "太陽は東から昇ります。",
                    "sentence_en": "The sun rises in the east."
                },
                {
                    "word": "東京",
                    "reading": "とうきょう",
                    "meaning": "Tokyo",
                    "sentence": "東京にはたくさんの観光地があります。",
                    "sentence_en": "There are many sightseeing spots in Tokyo."
                }
            ]
        },
        {
            "character": "西",
            "onyomi": "セイ、サイ",
            "kunyomi": "にし",
            "meaning": "west",
            "compounds": [
                {
                    "word": "西口",
                    "reading": "にしぐち",
                    "meaning": "west gate",
                    "sentence": "西口を出るとすぐにバス停があります。",
                    "sentence_en": "There is a bus stop right outside the west exit."
                },
                {
                    "word": "西",
                    "reading": "にし",
                    "meaning": "west",
                    "sentence": "太陽は西に沈みます。",
                    "sentence_en": "The sun sets in the west."
                },
                {
                    "word": "関西",
                    "reading": "かんさい",
                    "meaning": "Kansai region",
                    "sentence": "来月関西地方へ旅行に行きます。",
                    "sentence_en": "I will travel to the Kansai region next month."
                }
            ]
        },
        {
            "character": "北",
            "onyomi": "ホク、ホッ",
            "kunyomi": "きた",
            "meaning": "north",
            "compounds": [
                {
                    "word": "北海道",
                    "reading": "ほっかいどう",
                    "meaning": "Hokkaido",
                    "sentence": "冬に北海道でスキーをしました。",
                    "sentence_en": "I skied in Hokkaido in winter."
                },
                {
                    "word": "北",
                    "reading": "きた",
                    "meaning": "north",
                    "sentence": "北の地方は冬がとても寒いです。",
                    "sentence_en": "The northern regions are very cold in winter."
                },
                {
                    "word": "北口",
                    "reading": "きたぐち",
                    "meaning": "north exit",
                    "sentence": "北口の近くに本屋があります。",
                    "sentence_en": "There is a bookstore near the north exit."
                }
            ]
        },
        {
            "character": "南",
            "onyomi": "ナン",
            "kunyomi": "みなみ",
            "meaning": "south",
            "compounds": [
                {
                    "word": "南米",
                    "reading": "なんべい",
                    "meaning": "South America",
                    "sentence": "いつか南米を旅行してみたいです。",
                    "sentence_en": "I want to travel to South America someday."
                },
                {
                    "word": "南",
                    "reading": "みなみ",
                    "meaning": "south",
                    "sentence": "この部屋は南向きで暖かいです。",
                    "sentence_en": "This room faces south and is warm."
                },
                {
                    "word": "南口",
                    "reading": "みなみぐち",
                    "meaning": "south exit",
                    "sentence": "南口から出てください。",
                    "sentence_en": "Please exit from the south exit."
                }
            ]
        },
        {
            "character": "外",
            "onyomi": "ガイ、ゲ",
            "kunyomi": "そと、ほか、はず(す)、はず(れる)",
            "meaning": "out, outer, other, foreign",
            "compounds": [
                {
                    "word": "外国",
                    "reading": "がいこく",
                    "meaning": "foreign country",
                    "sentence": "外国の文化を知ることは楽しいです。",
                    "sentence_en": "Learning about foreign cultures is fun."
                },
                {
                    "word": "外",
                    "reading": "そと",
                    "meaning": "outside",
                    "sentence": "天気がいいので外で遊びましょう。",
                    "sentence_en": "The weather is nice, so let's play outside."
                },
                {
                    "word": "海外",
                    "reading": "かいがい",
                    "meaning": "overseas",
                    "sentence": "海外で働くのが夢です。",
                    "sentence_en": "Working overseas is my dream."
                }
            ]
        },
        {
            "character": "内",
            "onyomi": "ナイ",
            "kunyomi": "うち",
            "meaning": "inner, within, inside",
            "compounds": [
                {
                    "word": "国内",
                    "reading": "こくない",
                    "meaning": "domestic",
                    "sentence": "夏休みは国内旅行をする予定です。",
                    "sentence_en": "I plan to travel domestically during summer vacation."
                },
                {
                    "word": "案内",
                    "reading": "あんない",
                    "meaning": "guidance",
                    "sentence": "京都の有名な場所を案内しました。",
                    "sentence_en": "I guided them around famous places in Kyoto."
                },
                {
                    "word": "以内",
                    "reading": "いない",
                    "meaning": "within",
                    "sentence": "駅から歩いて10分以内です。",
                    "sentence_en": "It is within a 10-minute walk from the station."
                }
            ]
        },
        {
            "character": "部",
            "onyomi": "ブ",
            "kunyomi": "",
            "meaning": "department, part, section, club",
            "compounds": [
                {
                    "word": "部分",
                    "reading": "ぶぶん",
                    "meaning": "a part",
                    "sentence": "この文章の大切な部分に線を引きました。",
                    "sentence_en": "I underlined the important part of this sentence."
                },
                {
                    "word": "部屋",
                    "reading": "へや",
                    "meaning": "room",
                    "sentence": "部屋がきれいになりました。",
                    "sentence_en": "The room became clean."
                },
                {
                    "word": "全部",
                    "reading": "ぜんぶ",
                    "meaning": "all",
                    "sentence": "宿題は全部終わりました。",
                    "sentence_en": "All the homework is finished."
                }
            ]
        },
        {
            "character": "鉄",
            "onyomi": "テツ",
            "kunyomi": "",
            "meaning": "iron",
            "compounds": [
                {
                    "word": "地下鉄",
                    "reading": "ちかてつ",
                    "meaning": "subway",
                    "sentence": "東京は地下鉄がとても便利です。",
                    "sentence_en": "The subway in Tokyo is very convenient."
                },
                {
                    "word": "鉄道",
                    "reading": "てつどう",
                    "meaning": "railroad",
                    "sentence": "日本の鉄道は時間に正確です。",
                    "sentence_en": "Japanese railroads are punctual."
                },
                {
                    "word": "鉄",
                    "reading": "てつ",
                    "meaning": "iron",
                    "sentence": "この橋は鉄で作られています。",
                    "sentence_en": "This bridge is made of iron."
                }
            ]
        },
        {
            "character": "園",
            "onyomi": "エン",
            "kunyomi": "その",
            "meaning": "garden",
            "compounds": [
                {
                    "word": "公園",
                    "reading": "こうえん",
                    "meaning": "park",
                    "sentence": "日曜日に公園でピクニックをしました。",
                    "sentence_en": "I had a picnic in the park on Sunday."
                },
                {
                    "word": "動物園",
                    "reading": "どうぶつえん",
                    "meaning": "zoo",
                    "sentence": "子供と動物園に行ってパンダを見ました。",
                    "sentence_en": "I went to the zoo with my child and saw pandas."
                },
                {
                    "word": "幼稚園",
                    "reading": "ようちえん",
                    "meaning": "kindergarten",
                    "sentence": "弟は毎朝幼稚園に通っています。",
                    "sentence_en": "My younger brother attends kindergarten every morning."
                }
            ]
        },
        {
            "character": "所",
            "onyomi": "ショ、ジョ",
            "kunyomi": "ところ",
            "meaning": "place, that which",
            "compounds": [
                {
                    "word": "住所",
                    "reading": "じゅうしょ",
                    "meaning": "address",
                    "sentence": "新しい住所を教えてください。",
                    "sentence_en": "Please tell me your new address."
                },
                {
                    "word": "場所",
                    "reading": "ばしょ",
                    "meaning": "place",
                    "sentence": "静かな場所で勉強したいです。",
                    "sentence_en": "I want to study in a quiet place."
                },
                {
                    "word": "台所",
                    "reading": "だいどころ",
                    "meaning": "kitchen",
                    "sentence": "台所からいい匂いがします。",
                    "sentence_en": "There is a nice smell coming from the kitchen."
                }
            ]
        },
        {
            "character": "番",
            "onyomi": "バン",
            "kunyomi": "",
            "meaning": "number, order",
            "compounds": [
                {
                    "word": "番号",
                    "reading": "ばんごう",
                    "meaning": "number",
                    "sentence": "電話番号を教えてもらえますか。",
                    "sentence_en": "Could you tell me your phone number?"
                },
                {
                    "word": "一番",
                    "reading": "いちばん",
                    "meaning": "number one; best",
                    "sentence": "クラスで一番背が高いです。",
                    "sentence_en": "I am the tallest in the class."
                },
                {
                    "word": "交番",
                    "reading": "こうばん",
                    "meaning": "police box",
                    "sentence": "交番で道案内をしてもらいました。",
                    "sentence_en": "I got directions at the police box."
                }
            ]
        },
        {
            "character": "号",
            "onyomi": "ゴウ",
            "kunyomi": "",
            "meaning": "call, naming, order",
            "compounds": [
                {
                    "word": "信号",
                    "reading": "しんごう",
                    "meaning": "traffic light",
                    "sentence": "赤信号では必ず止まりましょう。",
                    "sentence_en": "Always stop at a red traffic light."
                },
                {
                    "word": "番号",
                    "reading": "ばんごう",
                    "meaning": "number",
                    "sentence": "座席番号を確認してください。",
                    "sentence_en": "Please check your seat number."
                },
                {
                    "word": "号車",
                    "reading": "ごうしゃ",
                    "meaning": "train car number",
                    "sentence": "3号車に乗ってください。",
                    "sentence_en": "Please board car number 3."
                }
            ]
        },
        {
            "character": "市",
            "onyomi": "シ",
            "kunyomi": "いち",
            "meaning": "city, market",
            "compounds": [
                {
                    "word": "市民",
                    "reading": "しみん",
                    "meaning": "citizen",
                    "sentence": "市民の意見を集めています。",
                    "sentence_en": "We are gathering citizens' opinions."
                },
                {
                    "word": "市役所",
                    "reading": "しやくしょ",
                    "meaning": "city hall",
                    "sentence": "市役所へ書類を出しに行きました。",
                    "sentence_en": "I went to city hall to submit documents."
                },
                {
                    "word": "市場",
                    "reading": "いちば",
                    "meaning": "market",
                    "sentence": "朝早く魚市場に行きました。",
                    "sentence_en": "I went to the fish market early in the morning."
                }
            ]
        },
        {
            "character": "村",
            "onyomi": "ソン",
            "kunyomi": "むら",
            "meaning": "village",
            "compounds": [
                {
                    "word": "村",
                    "reading": "むら",
                    "meaning": "a village",
                    "sentence": "山の中に小さな村があります。",
                    "sentence_en": "There is a small village in the mountains."
                },
                {
                    "word": "村長",
                    "reading": "そんちょう",
                    "meaning": "village mayor",
                    "sentence": "村長さんが挨拶をしました。",
                    "sentence_en": "The village mayor gave a greeting."
                },
                {
                    "word": "農村",
                    "reading": "のうそん",
                    "meaning": "farming village",
                    "sentence": "静かな農村で過ごしたいです。",
                    "sentence_en": "I want to spend time in a quiet farming village."
                }
            ]
        },
        {
            "character": "区",
            "onyomi": "ク",
            "kunyomi": "",
            "meaning": "division, section, ward",
            "compounds": [
                {
                    "word": "区役所",
                    "reading": "くやくしょ",
                    "meaning": "ward office",
                    "sentence": "引越しの手続きで区役所へ行きました。",
                    "sentence_en": "I went to the ward office for moving procedures."
                },
                {
                    "word": "区別",
                    "reading": "くべつ",
                    "meaning": "distinction",
                    "sentence": "二つの言葉の使い方を区別しましょう。",
                    "sentence_en": "Let's distinguish how to use the two words."
                },
                {
                    "word": "地区",
                    "reading": "ちく",
                    "meaning": "district",
                    "sentence": "この地区はとても安全です。",
                    "sentence_en": "This district is very safe."
                }
            ]
        },
        {
            "character": "都",
            "onyomi": "ト",
            "kunyomi": "みやこ",
            "meaning": "capital, big city, Tokyo",
            "compounds": [
                {
                    "word": "東京都",
                    "reading": "とうきょうと",
                    "meaning": "Tokyo metropolis",
                    "sentence": "東京都にはたくさんの人が住んでいます。",
                    "sentence_en": "Many people live in Tokyo Metropolis."
                },
                {
                    "word": "都合",
                    "reading": "つごう",
                    "meaning": "convenience; schedule",
                    "sentence": "今週の土曜日は都合が悪いです。",
                    "sentence_en": "This Saturday is not convenient for me."
                },
                {
                    "word": "都市",
                    "reading": "とし",
                    "meaning": "city",
                    "sentence": "大きな都市には高いビルが多いです。",
                    "sentence_en": "Big cities have many tall buildings."
                }
            ]
        },
        {
            "character": "府",
            "onyomi": "フ",
            "kunyomi": "",
            "meaning": "administrative prefecture",
            "compounds": [
                {
                    "word": "大阪府",
                    "reading": "おおさかふ",
                    "meaning": "Osaka Prefecture",
                    "sentence": "来月、大阪府へ出張に行きます。",
                    "sentence_en": "Next month I will go on a business trip to Osaka Prefecture."
                },
                {
                    "word": "京都府",
                    "reading": "きょうとふ",
                    "meaning": "Kyoto Prefecture",
                    "sentence": "京都府は歴史的な建物が多いです。",
                    "sentence_en": "Kyoto Prefecture has many historical buildings."
                },
                {
                    "word": "政府",
                    "reading": "せいふ",
                    "meaning": "government",
                    "sentence": "政府が新しい法律を作りました。",
                    "sentence_en": "The government created a new law."
                }
            ]
        },
        {
            "character": "県",
            "onyomi": "ケン",
            "kunyomi": "",
            "meaning": "prefecture",
            "compounds": [
                {
                    "word": "県庁",
                    "reading": "けんちょう",
                    "meaning": "prefectural office",
                    "sentence": "県庁の前をバスが通ります。",
                    "sentence_en": "A bus passes in front of the prefectural office."
                },
                {
                    "word": "沖縄県",
                    "reading": "おきなわけん",
                    "meaning": "Okinawa Prefecture",
                    "sentence": "沖縄県の海はとてもきれいです。",
                    "sentence_en": "The sea in Okinawa Prefecture is very beautiful."
                },
                {
                    "word": "県内",
                    "reading": "けんない",
                    "meaning": "within the prefecture",
                    "sentence": "県内の観光地を旅行しました。",
                    "sentence_en": "I traveled to tourist spots within the prefecture."
                }
            ]
        },
        {
            "character": "島",
            "onyomi": "トウ",
            "kunyomi": "しま",
            "meaning": "island",
            "compounds": [
                {
                    "word": "半島",
                    "reading": "はんとう",
                    "meaning": "peninsula",
                    "sentence": "週末に伊豆半島へドライブに行きました。",
                    "sentence_en": "I went for a drive to the Izu Peninsula on the weekend."
                },
                {
                    "word": "島",
                    "reading": "しま",
                    "meaning": "island",
                    "sentence": "船に乗って小さな島へ渡りました。",
                    "sentence_en": "I took a boat to a small island."
                },
                {
                    "word": "島国",
                    "reading": "しまぐに",
                    "meaning": "island country",
                    "sentence": "日本は海に囲まれた島国です。",
                    "sentence_en": "Japan is an island nation surrounded by the sea."
                }
            ]
        },
        {
            "character": "様",
            "onyomi": "ヨウ",
            "kunyomi": "さま",
            "meaning": "appearance, Mr./Mrs./Miss",
            "compounds": [
                {
                    "word": "様子",
                    "reading": "ようす",
                    "meaning": "appearance",
                    "sentence": "友達の様子が少し変でした。",
                    "sentence_en": "My friend seemed a little unusual."
                },
                {
                    "word": "お客様",
                    "reading": "おきゃくさま",
                    "meaning": "customer; guest",
                    "sentence": "お客様をご案内いたします。",
                    "sentence_en": "I will guide the guest."
                },
                {
                    "word": "様々",
                    "reading": "さまざま",
                    "meaning": "various",
                    "sentence": "日本には様々な文化があります。",
                    "sentence_en": "Japan has various cultures."
                }
            ]
        },
        {
            "character": "練",
            "onyomi": "レン",
            "kunyomi": "ね(る)",
            "meaning": "knead",
            "compounds": [
                {
                    "word": "練習",
                    "reading": "れんしゅう",
                    "meaning": "practice",
                    "sentence": "毎日ピアノの練習をしています。",
                    "sentence_en": "I practice the piano every day."
                },
                {
                    "word": "訓練",
                    "reading": "くんれん",
                    "meaning": "training; drill",
                    "sentence": "学校で地震の避難訓練をしました。",
                    "sentence_en": "We did an earthquake evacuation drill at school."
                },
                {
                    "word": "練る",
                    "reading": "ねる",
                    "meaning": "to knead; to refine",
                    "sentence": "新しい計画をよく練りました。",
                    "sentence_en": "I carefully refined the new plan."
                }
            ]
        },
        {
            "character": "留",
            "onyomi": "リュウ",
            "kunyomi": "と(まる)、と(める)",
            "meaning": "stay, detain",
            "compounds": [
                {
                    "word": "留学",
                    "reading": "りゅうがく",
                    "meaning": "study abroad",
                    "sentence": "来年、日本へ留学する予定です。",
                    "sentence_en": "I plan to study abroad in Japan next year."
                },
                {
                    "word": "留学生",
                    "reading": "りゅうがくせい",
                    "meaning": "exchange student",
                    "sentence": "クラスにたくさんの留学生がいます。",
                    "sentence_en": "There are many exchange students in the class."
                },
                {
                    "word": "留守",
                    "reading": "るす",
                    "meaning": "absence from home",
                    "sentence": "昨日は留守にしていてすみませんでした。",
                    "sentence_en": "Sorry for being away from home yesterday."
                }
            ]
        },
        {
            "character": "宿",
            "onyomi": "シュク",
            "kunyomi": "やど",
            "meaning": "lodging, dwelling",
            "compounds": [
                {
                    "word": "宿題",
                    "reading": "しゅくだい",
                    "meaning": "homework",
                    "sentence": "今日の宿題は漢字の練習です。",
                    "sentence_en": "Today's homework is kanji practice."
                },
                {
                    "word": "宿泊",
                    "reading": "しゅくはく",
                    "meaning": "lodging; staying",
                    "sentence": "京都のホテルに宿泊しました。",
                    "sentence_en": "I stayed at a hotel in Kyoto."
                },
                {
                    "word": "宿",
                    "reading": "やど",
                    "meaning": "inn; lodging",
                    "sentence": "温泉の宿を予約しました。",
                    "sentence_en": "I reserved a hot spring inn."
                }
            ]
        },
        {
            "character": "政",
            "onyomi": "セイ",
            "kunyomi": "",
            "meaning": "administration",
            "compounds": [
                {
                    "word": "政治",
                    "reading": "せいじ",
                    "meaning": "politics",
                    "sentence": "ニュースで日本の政治について見ました。",
                    "sentence_en": "I watched news about Japanese politics."
                },
                {
                    "word": "政府",
                    "reading": "せいふ",
                    "meaning": "government",
                    "sentence": "政府の発表を聞きました。",
                    "sentence_en": "I heard the government's announcement."
                },
                {
                    "word": "行政",
                    "reading": "ぎょうせい",
                    "meaning": "administration",
                    "sentence": "行政のサービスが便利になりました。",
                    "sentence_en": "Administrative services have become convenient."
                }
            ]
        },
        {
            "character": "治",
            "onyomi": "ジ、チ",
            "kunyomi": "おさ(まる)、おさ(める)、なお(る)、なお(す)",
            "meaning": "govern",
            "compounds": [
                {
                    "word": "明治",
                    "reading": "めいじ",
                    "meaning": "Meiji era",
                    "sentence": "明治時代の建物を保存しています。",
                    "sentence_en": "Buildings from the Meiji era are preserved."
                },
                {
                    "word": "治る",
                    "reading": "なおる",
                    "meaning": "to heal; be cured",
                    "sentence": "風邪がやっと治りました。",
                    "sentence_en": "My cold finally got better."
                },
                {
                    "word": "政治",
                    "reading": "せいじ",
                    "meaning": "politics",
                    "sentence": "政治に関心を持っています。",
                    "sentence_en": "I am interested in politics."
                }
            ]
        },
        {
            "character": "経",
            "onyomi": "ケイ",
            "kunyomi": "へ(る)",
            "meaning": "control, pass through",
            "compounds": [
                {
                    "word": "経済",
                    "reading": "けいざい",
                    "meaning": "economy",
                    "sentence": "大学で経済学を専攻しています。",
                    "sentence_en": "I major in economics at university."
                },
                {
                    "word": "経験",
                    "reading": "けいけん",
                    "meaning": "experience",
                    "sentence": "アルバイトの経験が役に立ちました。",
                    "sentence_en": "My part-time job experience was useful."
                },
                {
                    "word": "経つ",
                    "reading": "たつ",
                    "meaning": "to pass (time)",
                    "sentence": "日本に来てからもう一年が経ちました。",
                    "sentence_en": "One year has already passed since I came to Japan."
                }
            ]
        },
        {
            "character": "済",
            "onyomi": "サイ、ザイ",
            "kunyomi": "す(む)、す(ます)",
            "meaning": "finish, save",
            "compounds": [
                {
                    "word": "済む",
                    "reading": "すむ",
                    "meaning": "to finish",
                    "sentence": "仕事が済んだら買い物に行きます。",
                    "sentence_en": "When work is finished, I will go shopping."
                },
                {
                    "word": "経済",
                    "reading": "けいざい",
                    "meaning": "economy",
                    "sentence": "世界の経済について勉強しています。",
                    "sentence_en": "I am studying about the world economy."
                },
                {
                    "word": "返済",
                    "reading": "へんさい",
                    "meaning": "repayment",
                    "sentence": "借りたお金を全部返済しました。",
                    "sentence_en": "I repaid all the money I borrowed."
                }
            ]
        },
        {
            "character": "歴",
            "onyomi": "レキ",
            "kunyomi": "",
            "meaning": "career",
            "compounds": [
                {
                    "word": "歴史",
                    "reading": "れきし",
                    "meaning": "history",
                    "sentence": "日本の歴史の本を読むのが好きです。",
                    "sentence_en": "I like reading books on Japanese history."
                },
                {
                    "word": "履歴書",
                    "reading": "りれきしょ",
                    "meaning": "resume; CV",
                    "sentence": "アルバイトのために履歴書を書きました。",
                    "sentence_en": "I wrote a resume for a part-time job."
                },
                {
                    "word": "学歴",
                    "reading": "がくれき",
                    "meaning": "academic background",
                    "sentence": "学歴より実力が大切だと思います。",
                    "sentence_en": "I think actual ability is more important than academic background."
                }
            ]
        },
        {
            "character": "史",
            "onyomi": "シ",
            "kunyomi": "",
            "meaning": "history",
            "compounds": [
                {
                    "word": "日本史",
                    "reading": "にほんし",
                    "meaning": "Japanese history",
                    "sentence": "高校で日本史を勉強しました。",
                    "sentence_en": "I studied Japanese history in high school."
                },
                {
                    "word": "世界史",
                    "reading": "せかいし",
                    "meaning": "world history",
                    "sentence": "世界史のテストで良い点を取りました。",
                    "sentence_en": "I got a good score on the world history test."
                },
                {
                    "word": "歴史",
                    "reading": "れきし",
                    "meaning": "history",
                    "sentence": "この町には長い歴史があります。",
                    "sentence_en": "This town has a long history."
                }
            ]
        },
        {
            "character": "育",
            "onyomi": "イク",
            "kunyomi": "そだ(つ)、そだ(てる)",
            "meaning": "breed, raise",
            "compounds": [
                {
                    "word": "教育",
                    "reading": "きょういく",
                    "meaning": "education",
                    "sentence": "子供の教育はとても重要です。",
                    "sentence_en": "Children's education is very important."
                },
                {
                    "word": "育てる",
                    "reading": "そだてる",
                    "meaning": "to raise",
                    "sentence": "ベランダでトマトを育てています。",
                    "sentence_en": "I am growing tomatoes on the balcony."
                },
                {
                    "word": "体育",
                    "reading": "たいいく",
                    "meaning": "physical education",
                    "sentence": "体育の授業が一番好きです。",
                    "sentence_en": "I like PE class the most."
                }
            ]
        },
        {
            "character": "化",
            "onyomi": "カ",
            "kunyomi": "ば(ける)",
            "meaning": "change, -ization",
            "compounds": [
                {
                    "word": "文化",
                    "reading": "ぶんか",
                    "meaning": "culture",
                    "sentence": "いろいろな国の文化を学ぶのは楽しいです。",
                    "sentence_en": "Learning about cultures of different countries is fun."
                },
                {
                    "word": "化学",
                    "reading": "かがく",
                    "meaning": "chemistry",
                    "sentence": "実験をしながら化学を勉強しています。",
                    "sentence_en": "I study chemistry while doing experiments."
                },
                {
                    "word": "変化",
                    "reading": "へんか",
                    "meaning": "change",
                    "sentence": "季節の変化を感じます。",
                    "sentence_en": "I feel the change of seasons."
                }
            ]
        },
        {
            "character": "科",
            "onyomi": "カ",
            "kunyomi": "",
            "meaning": "branch, division",
            "compounds": [
                {
                    "word": "科学",
                    "reading": "かがく",
                    "meaning": "science",
                    "sentence": "科学技術は毎日進歩しています。",
                    "sentence_en": "Science and technology advance every day."
                },
                {
                    "word": "教科書",
                    "reading": "きょうかしょ",
                    "meaning": "textbook",
                    "sentence": "新しい教科書を買いました。",
                    "sentence_en": "I bought a new textbook."
                },
                {
                    "word": "内科",
                    "reading": "ないか",
                    "meaning": "internal medicine",
                    "sentence": "お腹が痛いので内科に行きました。",
                    "sentence_en": "My stomach hurt, so I went to internal medicine."
                }
            ]
        },
        {
            "character": "数",
            "onyomi": "スウ",
            "kunyomi": "かず、かぞ(える)",
            "meaning": "number, some, several",
            "compounds": [
                {
                    "word": "数学",
                    "reading": "すうがく",
                    "meaning": "mathematics",
                    "sentence": "私は数学があまり得意ではありません。",
                    "sentence_en": "I am not very good at mathematics."
                },
                {
                    "word": "数える",
                    "reading": "かぞえる",
                    "meaning": "to count",
                    "sentence": "1から100まで日本語で数えました。",
                    "sentence_en": "I counted from 1 to 100 in Japanese."
                },
                {
                    "word": "人数",
                    "reading": "にんずう",
                    "meaning": "number of people",
                    "sentence": "参加者の人数を数えています。",
                    "sentence_en": "I am counting the number of participants."
                }
            ]
        }
    ],
    "N3": [
        {
            "character": "決",
            "onyomi": "ケツ",
            "kunyomi": "き・める, き・まる",
            "meaning": "decide, fix, determine",
            "compounds": [
                {
                    "word": "決める",
                    "reading": "きめる",
                    "meaning": "to decide",
                    "sentence": "将来の目標を自分で決めました。",
                    "sentence_en": "I decided my future goal on my own."
                },
                {
                    "word": "解決",
                    "reading": "かいけつ",
                    "meaning": "solution; resolution",
                    "sentence": "全員で力を合わせて問題を解決した。",
                    "sentence_en": "Everyone combined strength to solve the problem."
                },
                {
                    "word": "決定",
                    "reading": "けってい",
                    "meaning": "decision; determination",
                    "sentence": "会議で新しい方針が決定された。",
                    "sentence_en": "A new policy was decided at the meeting."
                },
                {
                    "word": "決して",
                    "reading": "けっして",
                    "meaning": "never; by no means",
                    "sentence": "決して夢を諦めないでください。",
                    "sentence_en": "Please never give up on your dreams."
                }
            ]
        }
    ]
}

SEED_GRAMMAR = {
    "N5": [
        {
            "title": "〜てください",
            "structure": "Verb [て-form] + ください",
            "meaning": "Please do (polite request)",
            "sentences": [
                {
                    "japanese": "この漢字の読み方を教えてください。",
                    "reading": "この かんじの よみかたを おしえてください。",
                    "english": "Please teach me how to read this kanji."
                },
                {
                    "japanese": "ゆっくり話してください。",
                    "reading": "ゆっくり はなしてください。",
                    "english": "Please speak slowly."
                },
                {
                    "japanese": "ここに名前と住所を書いてください。",
                    "reading": "ここに なまえと じゅうしょを かいてください。",
                    "english": "Please write your name and address here."
                }
            ]
        },
        {
            "title": "〜てはいけません",
            "structure": "Verb [て-form] + はいけません",
            "meaning": "You must not / Not allowed to (prohibition)",
            "sentences": [
                {
                    "japanese": "教室で大声を出してはいけません。",
                    "reading": "きょうしつで おおごえを だしてはいけません。",
                    "english": "You must not shout loudly in the classroom."
                },
                {
                    "japanese": "美術館で写真を撮ってはいけません。",
                    "reading": "びじゅつかんで しゃしんを とってはいけません。",
                    "english": "You must not take photos in the museum."
                },
                {
                    "japanese": "ここでタバコを吸ってはいけません。",
                    "reading": "ここで タバコを すってはいけません。",
                    "english": "You must not smoke here."
                }
            ]
        },
        {
            "title": "〜てもいいですか",
            "structure": "Verb [て-form] + もいいですか",
            "meaning": "May I...? / Is it okay to...? (asking permission)",
            "sentences": [
                {
                    "japanese": "窓を開けてもいいですか。",
                    "reading": "まどを あけても いいですか。",
                    "english": "May I open the window?"
                },
                {
                    "japanese": "このペンを使ってもいいですか。",
                    "reading": "この ペンを つかっても いいですか。",
                    "english": "May I use this pen?"
                },
                {
                    "japanese": "写真を撮ってもいいですか。",
                    "reading": "しゃしんを とっても いいですか。",
                    "english": "May I take a picture?"
                }
            ]
        }
    ],
    "N4": [
        {
            "title": "〜たことがある",
            "structure": "Verb [た-form (past)] + ことがある",
            "meaning": "Have the experience of doing...",
            "sentences": [
                {
                    "japanese": "富士山に登ったことがありますか。",
                    "reading": "ふじさんに のぼったことが ありますか。",
                    "english": "Have you ever climbed Mt. Fuji?"
                },
                {
                    "japanese": "日本のアニメを字幕なしで見たことがあります。",
                    "reading": "にほんの アニメを じまくなしで みたことが あります。",
                    "english": "I have watched Japanese anime without subtitles."
                },
                {
                    "japanese": "一度も寿司を食べたことがありません。",
                    "reading": "いちども すしを たべたことが ありません。",
                    "english": "I have never eaten sushi even once."
                }
            ]
        },
        {
            "title": "〜なければならない",
            "structure": "Verb [ない-stem] + なければならない / なければいけません",
            "meaning": "Must do / Have to do (obligation)",
            "sentences": [
                {
                    "japanese": "明日までに宿題を出さなければなりません。",
                    "reading": "あしたまでに しゅくだいを ださなければなりません。",
                    "english": "I must submit my homework by tomorrow."
                },
                {
                    "japanese": "薬を食後に飲まなければなりません。",
                    "reading": "くすりを しょくごに のまなければなりません。",
                    "english": "You must take the medicine after meals."
                }
            ]
        },
        {
            "title": "〜んです／〜のです",
            "structure": "Plain form (Verb/い-Adj + んです, な-Adj/Noun + なんです)",
            "meaning": "Explanatory tone: giving a reason, background, or emphasizing an explanation",
            "sentences": [
                {
                    "japanese": "昨日、熱があって会社を休んだんです。",
                    "reading": "きのう、ねつが あって かいしゃを やすんだんです。",
                    "english": "I took a day off work yesterday because I had a fever."
                },
                {
                    "japanese": "日本語の勉強はとても面白いんです。",
                    "reading": "にほんごの べんきょうは とても おもしろいんです。",
                    "english": "Studying Japanese is very interesting (you see)."
                }
            ]
        },
        {
            "title": "〜んですか",
            "structure": "Plain form (Verb/い-Adj + んですか, な-Adj/Noun + んですか)",
            "meaning": "Asking for an explanation or confirming what you see/hear",
            "sentences": [
                {
                    "japanese": "どうして遅刻したんですか。",
                    "reading": "どうして ちこくしたんですか。",
                    "english": "Why were you late?"
                },
                {
                    "japanese": "日本へ旅行に行くんですか。",
                    "reading": "にほんへ りょこうに いくんですか。",
                    "english": "Are you going on a trip to Japan?"
                }
            ]
        },
        {
            "title": "〜んですが",
            "structure": "Plain form + んですが + [Request / Question]",
            "meaning": "Softly introducing a situation before making a request or asking a question",
            "sentences": [
                {
                    "japanese": "駅へ行きたいんですが、道を教えていただけませんか。",
                    "reading": "えきへ いきたいんですが、みちを おしえて いただけませんか。",
                    "english": "I'd like to go to the station; could you tell me the way?"
                },
                {
                    "japanese": "すみません、ちょっと聞きたいことがあるんですが。",
                    "reading": "すみません、ちょっと ききたいことが あるんですが。",
                    "english": "Excuse me, I have something I'd like to ask."
                }
            ]
        },
        {
            "title": "〜ていただけませんか",
            "structure": "Verb [て-form] + いただけませんか",
            "meaning": "Polite request: Could you please do... for me?",
            "sentences": [
                {
                    "japanese": "この漢字の読み方を教えていただけませんか。",
                    "reading": "この かんじの よみかたを おしえて いただけませんか。",
                    "english": "Could you please teach me how to read this kanji?"
                },
                {
                    "japanese": "もう少しゆっくり話していただけませんか。",
                    "reading": "もうすこし ゆっくり はなして いただけませんか。",
                    "english": "Could you please speak a little more slowly?"
                }
            ]
        },
        {
            "title": "〜ましょうか",
            "structure": "Verb [ます-stem] + ましょうか",
            "meaning": "Offering help or making a suggestion: Shall I...? / Shall we...?",
            "sentences": [
                {
                    "japanese": "荷物を持ちましょうか。",
                    "reading": "にもつを もちましょうか。",
                    "english": "Shall I carry your luggage?"
                },
                {
                    "japanese": "窓を開けましょうか。",
                    "reading": "まどを あけましょうか。",
                    "english": "Shall I open the window?"
                }
            ]
        },
        {
            "title": "〜しか 〜ません",
            "structure": "Noun / Counter + しか + Verb [Negative]",
            "meaning": "Only / nothing but (emphasizes that the amount is small/insufficient)",
            "sentences": [
                {
                    "japanese": "財布に500円しかありません。",
                    "reading": "さいふに ごひゃくえんしか ありません。",
                    "english": "I only have 500 yen in my wallet."
                },
                {
                    "japanese": "ひらがなしか読めません。",
                    "reading": "ひらがなしか よめません。",
                    "english": "I can only read hiragana."
                }
            ]
        },
        {
            "title": "〜だけ",
            "structure": "Noun / Verb [Plain] / Adj + だけ",
            "meaning": "Only / just (neutral statement of quantity or limit)",
            "sentences": [
                {
                    "japanese": "日曜日に1時間だけ勉強します。",
                    "reading": "にちようびに いちじかんだけ べんきょうします。",
                    "english": "I study for just one hour on Sundays."
                },
                {
                    "japanese": "私だけがそのニュースを知っていました。",
                    "reading": "わたしだけが その ニュースを しっていました。",
                    "english": "Only I knew that news."
                }
            ]
        },
        {
            "title": "〜ばかり",
            "structure": "Noun + ばかり / Verb [て-form] + ばかりいる",
            "meaning": "Nothing but / only / always doing X",
            "sentences": [
                {
                    "japanese": "弟は毎日ゲームばかりしています。",
                    "reading": "おとうとは まいにち ゲームばかり しています。",
                    "english": "My younger brother does nothing but play games every day."
                },
                {
                    "japanese": "甘いものばかり食べないでください。",
                    "reading": "あまいものばかり たべないで ください。",
                    "english": "Please don't eat only sweet things."
                }
            ]
        },
        {
            "title": "〜のに（purpose / place use）",
            "structure": "Verb [Dictionary form] + のに + [Adj / Verb (使う・かかる・便利だ)]",
            "meaning": "For / in order to / used for (purpose or requirement)",
            "sentences": [
                {
                    "japanese": "このはさみは花を切るのに使います。",
                    "reading": "この はさみは はなを きるのに つかいます。",
                    "english": "These scissors are used for cutting flowers."
                },
                {
                    "japanese": "駅へ行くのに10分かかります。",
                    "reading": "えきへ いくのに じゅっぷん かかります。",
                    "english": "It takes 10 minutes to get to the station."
                }
            ]
        },
        {
            "title": "〜で（limit）",
            "structure": "Time / Money / Quantity + で",
            "meaning": "Limit of time, price, or amount: within / for [amount]",
            "sentences": [
                {
                    "japanese": "この仕事は3日で終わります。",
                    "reading": "この しごとは みっかで おわります。",
                    "english": "This work will finish in 3 days."
                },
                {
                    "japanese": "駅まで歩いて10分で行けます。",
                    "reading": "えきまで あるいて じゅっぷんで いけます。",
                    "english": "You can get to the station in 10 minutes on foot."
                }
            ]
        },
        {
            "title": "〜ながら〜ます",
            "structure": "Verb 1 [ます-stem] + ながら + Verb 2",
            "meaning": "Doing two actions at the same time: while doing Verb 1, do Verb 2",
            "sentences": [
                {
                    "japanese": "音楽を聴きながら勉強します。",
                    "reading": "おんがくを ききながら べんきょうします。",
                    "english": "I study while listening to music."
                },
                {
                    "japanese": "コーヒーを飲みながら新聞を読みました。",
                    "reading": "コーヒーを のみながら しんぶんを よみました。",
                    "english": "I read the newspaper while drinking coffee."
                }
            ]
        },
        {
            "title": "〜し",
            "structure": "Plain form + し、Plain form + し",
            "meaning": "Listing multiple reasons, qualities, or facts: and also / besides",
            "sentences": [
                {
                    "japanese": "この店は安いし、美味しいし、いつも混んでいます。",
                    "reading": "この みせは やすいし、おいしいし、いつも こんでいます。",
                    "english": "This shop is cheap and delicious, so it's always crowded."
                },
                {
                    "japanese": "今日は雨も降っているし、風も強いです。",
                    "reading": "きょうは あめも ふっているし、かぜも つよいです。",
                    "english": "Today it is raining, and the wind is strong too."
                }
            ]
        },
        {
            "title": "〜それで（reason）",
            "structure": "[Reason sentence]。それで、[Result sentence]",
            "meaning": "Therefore / so / because of that (natural consequence)",
            "sentences": [
                {
                    "japanese": "電車が止まりました。それで、遅刻しました。",
                    "reading": "でんしゃが とまりました。それで、ちこくしました。",
                    "english": "The train stopped. So I was late."
                },
                {
                    "japanese": "雨が降っていました。それで、試合は中止になりました。",
                    "reading": "あめが ふっていました。それで、しあいは ちゅうしに なりました。",
                    "english": "It was raining. Therefore, the match was cancelled."
                }
            ]
        },
        {
            "title": "〜ので",
            "structure": "Plain form (Verb/い-Adj + ので, な-Adj/Noun + なので)",
            "meaning": "Because / since (polite and objective reason)",
            "sentences": [
                {
                    "japanese": "頭が痛いので、早く帰ってもいいですか。",
                    "reading": "あたまが いたいので、はやく かえっても いいですか。",
                    "english": "Since I have a headache, may I go home early?"
                },
                {
                    "japanese": "明日は試験なので、今夜勉強します。",
                    "reading": "あしたは しけんなので、こんや べんきょうします。",
                    "english": "Because there is an exam tomorrow, I will study tonight."
                }
            ]
        },
        {
            "title": "〜ています（resultant state）",
            "structure": "Intransitive Verb [て-form] + います",
            "meaning": "Describes the current state resulting from a past change (e.g. broken, open)",
            "sentences": [
                {
                    "japanese": "窓が割れています。",
                    "reading": "まどが われています。",
                    "english": "The window is broken."
                },
                {
                    "japanese": "電気とエアコンがついています。",
                    "reading": "でんきと エアコンが ついています。",
                    "english": "The light and air conditioner are on."
                }
            ]
        },
        {
            "title": "〜てしまいました",
            "structure": "Verb [て-form] + しまいました",
            "meaning": "Finished doing completely / accidentally ended up doing (regret)",
            "sentences": [
                {
                    "japanese": "電車に傘を忘れてしまいました。",
                    "reading": "でんしゃに かさを わすれてしまいました。",
                    "english": "I accidentally left my umbrella on the train."
                },
                {
                    "japanese": "宿題を全部やってしまいました。",
                    "reading": "しゅくだいを ぜんぶ やってしまいました。",
                    "english": "I finished doing all my homework."
                }
            ]
        },
        {
            "title": "〜てしまいます",
            "structure": "Verb [て-form] + しまいます",
            "meaning": "Will completely finish / will end up doing",
            "sentences": [
                {
                    "japanese": "今日中にこの本を読んでしまいます。",
                    "reading": "きょうじゅうに この ほんを よんでしまいます。",
                    "english": "I will finish reading this book by the end of today."
                },
                {
                    "japanese": "早く行かないと、店が閉まってしまいますよ。",
                    "reading": "はやく いかないと、みせが しまってしまいますよ。",
                    "english": "If we don't go soon, the shop will close!"
                }
            ]
        },
        {
            "title": "〜ちゃいました／〜じゃいました",
            "structure": "Verb [て-form without て/で] + ちゃいました / じゃいました",
            "meaning": "Casual spoken contraction of 〜てしまいました (ended up doing)",
            "sentences": [
                {
                    "japanese": "ケーキを全部食べちゃいました。",
                    "reading": "ケーキを ぜんぶ たべちゃいました。",
                    "english": "I ended up eating the whole cake."
                },
                {
                    "japanese": "大切なメールを消しちゃいました。",
                    "reading": "たいせつな メールを けしちゃいました。",
                    "english": "I accidentally deleted an important email."
                }
            ]
        },
        {
            "title": "〜てあります",
            "structure": "Transitive Verb [て-form] + あります (Object + が + Verb-てあります)",
            "meaning": "Something has been done intentionally and remains in that state",
            "sentences": [
                {
                    "japanese": "テーブルの上に花が飾ってあります。",
                    "reading": "テーブルの うえに はなが かざってあります。",
                    "english": "Flowers have been arranged on the table."
                },
                {
                    "japanese": "壁にカレンダーが掛けてあります。",
                    "reading": "かべに カレンダーが かけてあります。",
                    "english": "A calendar is hung on the wall."
                }
            ]
        },
        {
            "title": "〜ておきます",
            "structure": "Verb [て-form] + おきます",
            "meaning": "To do something in advance / as preparation / leave in a state",
            "sentences": [
                {
                    "japanese": "旅行の前にホテルを予約しておきます。",
                    "reading": "りょこうの まえに ホテルを よやくしておきます。",
                    "english": "I will book the hotel in advance before the trip."
                },
                {
                    "japanese": "次の授業のために予習しておきます。",
                    "reading": "つぎの じゅぎょうの ために よしゅうしておきます。",
                    "english": "I will prepare in advance for the next class."
                }
            ]
        },
        {
            "title": "〜ておいてください",
            "structure": "Verb [て-form] + おいてください",
            "meaning": "Please do X in advance / please leave X as it is",
            "sentences": [
                {
                    "japanese": "会議の前に資料をコピーしておいてください。",
                    "reading": "かいぎの まえに しりょうを コピーしておいてください。",
                    "english": "Please copy the materials before the meeting."
                },
                {
                    "japanese": "掃除をするので、窓を開けておいてください。",
                    "reading": "そうじを するので、まどを あけておいてください。",
                    "english": "Please leave the window open because I'm cleaning."
                }
            ]
        },
        {
            "title": "〜ておきました",
            "structure": "Verb [て-form] + おきました",
            "meaning": "Did something in advance / prepared beforehand",
            "sentences": [
                {
                    "japanese": "お客さんが来るので、部屋を片付けておきました。",
                    "reading": "おきゃくさんが くるので、へやを かたづけておきました。",
                    "english": "Since guests are coming, I tidied up the room beforehand."
                },
                {
                    "japanese": "切符をもう買っておきました。",
                    "reading": "きっぷを もう かっておきました。",
                    "english": "I already bought the tickets in advance."
                }
            ]
        },
        {
            "title": "Volitional form 〜よう",
            "structure": "Gr1: u→ou (行こう) | Gr2: ru→you (食べよう) | Gr3: する→しよう, 来る→こよう",
            "meaning": "Casual suggestion ('Let's...') or expressing immediate intention ('I'll...')",
            "sentences": [
                {
                    "japanese": "今週末、一緒に映画を見よう。",
                    "reading": "こんしゅうまつ、いっしょに えいがを みよう。",
                    "english": "Let's watch a movie together this weekend."
                },
                {
                    "japanese": "少し休憩しようか。",
                    "reading": "すこし きゅうけい しようか。",
                    "english": "Shall we take a short break?"
                }
            ]
        },
        {
            "title": "〜ようと思っています",
            "structure": "Verb [Volitional form] + と思っています",
            "meaning": "I am thinking of doing... / I have been planning to...",
            "sentences": [
                {
                    "japanese": "来年、日本へ留学しようと思っています。",
                    "reading": "らいねん、にほんへ りゅうがくしようと おもっています。",
                    "english": "I am thinking of studying abroad in Japan next year."
                },
                {
                    "japanese": "夏休みに車の免許を取ろうと思っています。",
                    "reading": "なつやすみに くるまの めんきょを とろうと おもっています。",
                    "english": "I'm thinking of getting a driver's license during summer break."
                }
            ]
        },
        {
            "title": "〜つもりです",
            "structure": "Verb [Dictionary / ない-form] + つもりです",
            "meaning": "Intend to / plan to (stronger personal intention)",
            "sentences": [
                {
                    "japanese": "大学を卒業したら、日本で働くつもりです。",
                    "reading": "だいがくを そつぎょうしたら、にほんで はたらく つもりです。",
                    "english": "After graduating from university, I intend to work in Japan."
                },
                {
                    "japanese": "今日はどこへも行かないつもりです。",
                    "reading": "きょうは どこへも いかない つもりです。",
                    "english": "I don't intend to go anywhere today."
                }
            ]
        },
        {
            "title": "〜予定です",
            "structure": "Verb [Dictionary form] / Noun + の + 予定です",
            "meaning": "It is scheduled / planned to... (set plan or timetable)",
            "sentences": [
                {
                    "japanese": "来週の月曜日に出張する予定です。",
                    "reading": "らいしゅうの げつようびに しゅっちょうする よていです。",
                    "english": "I am scheduled to go on a business trip next Monday."
                },
                {
                    "japanese": "飛行機は午後3時に到着の予定です。",
                    "reading": "ひこうきは ごご さんじに とうちゃくの よていです。",
                    "english": "The airplane is scheduled to arrive at 3 p.m."
                }
            ]
        },
        {
            "title": "〜ことにします",
            "structure": "Verb [Dictionary / ない-form] + ことにします",
            "meaning": "I decide to... (making a decision now)",
            "sentences": [
                {
                    "japanese": "明日から毎日運動することにします。",
                    "reading": "あしたから まいにち うんどうする ことにします。",
                    "english": "I've decided to exercise every day starting tomorrow."
                },
                {
                    "japanese": "健康のためにお酒を飲まないことにします。",
                    "reading": "けんこうの ために おさけを のまない ことにします。",
                    "english": "I'll decide not to drink alcohol for my health."
                }
            ]
        },
        {
            "title": "〜ことにしました",
            "structure": "Verb [Dictionary / ない-form] + ことにしました",
            "meaning": "I have decided to... (decision already made)",
            "sentences": [
                {
                    "japanese": "日本の会社に就職することにしました。",
                    "reading": "にほんの かいしゃに しゅうしょくする ことにしました。",
                    "english": "I decided to get a job at a Japanese company."
                },
                {
                    "japanese": "来月、大阪へ引っ越すことにしました。",
                    "reading": "らいげつ、おおさかへ ひっこす ことにしました。",
                    "english": "I decided to move to Osaka next month."
                }
            ]
        },
        {
            "title": "〜ほうがいいです",
            "structure": "Verb [た-form] + ほうがいいです",
            "meaning": "It is better to... / You should... (giving advice)",
            "sentences": [
                {
                    "japanese": "熱があるなら、早く寝たほうがいいですよ。",
                    "reading": "ねつが あるなら、はやく ねたほうが いいですよ。",
                    "english": "If you have a fever, you should go to sleep early."
                },
                {
                    "japanese": "毎日少しずつ漢字を覚えたほうがいいです。",
                    "reading": "まいにち すこしずつ かんじを おぼえたほうが いいです。",
                    "english": "It is better to memorize kanji little by little every day."
                }
            ]
        },
        {
            "title": "〜ないほうがいいです",
            "structure": "Verb [ない-form] + ほうがいいです",
            "meaning": "It is better not to... / You shouldn't...",
            "sentences": [
                {
                    "japanese": "夜遅くに重いものを食べないほうがいいです。",
                    "reading": "よる おそくに おもいものを たべないほうが いいです。",
                    "english": "It's better not to eat heavy food late at night."
                },
                {
                    "japanese": "無理をしないほうがいいですよ。",
                    "reading": "むりを しないほうが いいですよ。",
                    "english": "You shouldn't overdo it."
                }
            ]
        },
        {
            "title": "〜でしょう",
            "structure": "Plain form (Verb / い-Adj / な-Adj / Noun) + でしょう",
            "meaning": "Probably / I suppose / Right? (supposition or seeking agreement)",
            "sentences": [
                {
                    "japanese": "明日はたぶん雨が降るでしょう。",
                    "reading": "あしたは たぶん あめが ふるでしょう。",
                    "english": "It will probably rain tomorrow."
                },
                {
                    "japanese": "北海道の冬はとても寒いでしょう。",
                    "reading": "ほっかいどうの ふゆは とても さむいでしょう。",
                    "english": "Winter in Hokkaido must be very cold, right?"
                }
            ]
        },
        {
            "title": "〜かもしれません",
            "structure": "Plain form (Verb / い-Adj / な-Adj / Noun) + かもしれません",
            "meaning": "Might / maybe / perhaps (uncertainty, ~50% chance)",
            "sentences": [
                {
                    "japanese": "午後は雪が降るかもしれません。",
                    "reading": "ごごは ゆきが ふるかもしれません。",
                    "english": "It might snow in the afternoon."
                },
                {
                    "japanese": "彼は道に迷ったのかもしれません。",
                    "reading": "かれは みちに まよったのかもしれません。",
                    "english": "Maybe he got lost."
                }
            ]
        },
        {
            "title": "Passive form 〜られます",
            "structure": "Gr1: a-stem + れる | Gr2: stem + られる | Gr3: する→される, 来る→こられる",
            "meaning": "Passive voice: to be [verb]-ed",
            "sentences": [
                {
                    "japanese": "先生に褒められました。",
                    "reading": "せんせいに ほめられました。",
                    "english": "I was praised by the teacher."
                },
                {
                    "japanese": "この本は世界中の人に読まれています。",
                    "reading": "この ほんは せかいじゅうの ひとに よまれています。",
                    "english": "This book is read by people all over the world."
                }
            ]
        },
        {
            "title": "〜に 〜られます",
            "structure": "Person/Agent + に + Verb [Passive]",
            "meaning": "Done by someone (passive action performed by agent に)",
            "sentences": [
                {
                    "japanese": "部長に仕事を頼まれました。",
                    "reading": "ぶちょうに しごとを たのまれました。",
                    "english": "I was asked to do a job by the manager."
                },
                {
                    "japanese": "兄にパソコンを壊されました。",
                    "reading": "あにに パソコンを こわされました。",
                    "english": "My older brother broke my computer (to my annoyance)."
                }
            ]
        },
        {
            "title": "〜によって〜られます",
            "structure": "Person/Creator + によって + Verb [Passive]",
            "meaning": "Created / discovered / invented / written by (formal passive agent)",
            "sentences": [
                {
                    "japanese": "電話はベルによって発明されました。",
                    "reading": "でんわは ベルによって はつめいされました。",
                    "english": "The telephone was invented by Bell."
                },
                {
                    "japanese": "この小説は有名な作家によって書かれました。",
                    "reading": "この しょうせつは ゆうめいな さっかによって かかれました。",
                    "english": "This novel was written by a famous author."
                }
            ]
        },
        {
            "title": "〜とおりに",
            "structure": "Verb [Dictionary/た-form] + とおりに / Noun + のとおりに",
            "meaning": "In the same way as / just as / following instructions",
            "sentences": [
                {
                    "japanese": "私がやる通りにやってみてください。",
                    "reading": "わたしが やる とおりに やってみてください。",
                    "english": "Please try doing it just as I do."
                },
                {
                    "japanese": "説明書の通りに組み立てました。",
                    "reading": "せつめいしょの とおりに くみたてました。",
                    "english": "I assembled it according to the manual."
                }
            ]
        },
        {
            "title": "〜たあとで",
            "structure": "Verb [た-form] + あとで / Noun + のあとで",
            "meaning": "After doing... / after [event]",
            "sentences": [
                {
                    "japanese": "仕事が終わったあとで、飲みに行きませんか。",
                    "reading": "しごとが おわった あとで、のみに いきませんか。",
                    "english": "After work finishes, won't you go for a drink?"
                },
                {
                    "japanese": "食事のあとで、薬を飲みます。",
                    "reading": "しょくじの あとで、くすりを のみます。",
                    "english": "I take medicine after the meal."
                }
            ]
        },
        {
            "title": "〜て〜、〜ないで〜",
            "structure": "Verb [て-form] + Verb 2 / Verb [ない-form] + で + Verb 2",
            "meaning": "Doing Verb 2 with / without doing Verb 1",
            "sentences": [
                {
                    "japanese": "醤油をつけて食べます。",
                    "reading": "しょうゆを つけて たべます。",
                    "english": "I eat it with soy sauce."
                },
                {
                    "japanese": "今日は傘を持たないで出かけました。",
                    "reading": "きょうは かさを もたないで でかけました。",
                    "english": "Today I went out without taking an umbrella."
                }
            ]
        },
        {
            "title": "Conditional 〜ば",
            "structure": "Gr1: u→e+ば (書けば) | Gr2: ru→れば (食べれば) | Adj: い→ければ, な+なら",
            "meaning": "If / when (general or hypothetical condition)",
            "sentences": [
                {
                    "japanese": "春になれば、桜が咲きます。",
                    "reading": "はるに なれば、さくらが さきます。",
                    "english": "When spring comes, cherry blossoms bloom."
                },
                {
                    "japanese": "薬を飲めば、すぐ良くなりますよ。",
                    "reading": "くすりを のめば、すぐ よくなりますよ。",
                    "english": "If you take the medicine, you'll get better soon."
                }
            ]
        },
        {
            "title": "〜ば 〜ほど",
            "structure": "Verb [ば-form] + Verb [Dict] + ほど / い-Adj [ければ] + い-Adj + ほど",
            "meaning": "The more..., the more...",
            "sentences": [
                {
                    "japanese": "日本語は勉強すればするほど面白くなります。",
                    "reading": "にほんごは べんきょうすれば するほど おもしろく なります。",
                    "english": "The more you study Japanese, the more interesting it becomes."
                },
                {
                    "japanese": "駅に近ければ近いほど家賃が高いです。",
                    "reading": "えきに ちかければ ちかいほど やちんが たかいです。",
                    "english": "The closer it is to the station, the higher the rent."
                }
            ]
        },
        {
            "title": "〜なら",
            "structure": "Noun / な-Adj + なら / Verb・い-Adj [Plain] + なら",
            "meaning": "If it is / speaking of [topic], then...",
            "sentences": [
                {
                    "japanese": "日本へ行くなら、京都がおすすめです。",
                    "reading": "にほんへ いくなら、きょうとが おすすめです。",
                    "english": "If you're going to Japan, Kyoto is recommended."
                },
                {
                    "japanese": "週末なら、いつでも空いています。",
                    "reading": "しゅうまつなら、いつでも あいています。",
                    "english": "If it's the weekend, I'm free anytime."
                }
            ]
        },
        {
            "title": "V1〜ように〜V2",
            "structure": "Verb [Dictionary / ない-form (non-volitional/potential)] + ように + Verb 2",
            "meaning": "So that / in order that (aiming for a state or ability)",
            "sentences": [
                {
                    "japanese": "日本語が話せるように、毎日練習しています。",
                    "reading": "にほんごが はなせるように、まいにち れんしゅうしています。",
                    "english": "I practice every day so that I can speak Japanese."
                },
                {
                    "japanese": "忘れないように、ノートにメモしました。",
                    "reading": "わすれないように、ノートに メモしました。",
                    "english": "I took notes in my notebook so that I wouldn't forget."
                }
            ]
        },
        {
            "title": "〜ようになります",
            "structure": "Verb [Dictionary / ない-form] + ようになります",
            "meaning": "Come to be able to / reach the point where (change in ability or habit)",
            "sentences": [
                {
                    "japanese": "やっと漢字が読めるようになりました。",
                    "reading": "やっと かんじが よめるように なりました。",
                    "english": "I finally became able to read kanji."
                },
                {
                    "japanese": "最近、日本料理が作れるようになりました。",
                    "reading": "さいきん、にほんりょうりが つくれるように なりました。",
                    "english": "Recently I have become able to make Japanese food."
                }
            ]
        },
        {
            "title": "〜ようにしています",
            "structure": "Verb [Dictionary / ない-form] + ようにしています",
            "meaning": "Try to / make a habit of doing (ongoing personal effort)",
            "sentences": [
                {
                    "japanese": "毎日野菜を食べるようにしています。",
                    "reading": "まいにち やさいを たべるように しています。",
                    "english": "I try to eat vegetables every day."
                },
                {
                    "japanese": "寝る前にスマホを見ないようにしています。",
                    "reading": "ねるまえに スマホを みないように しています。",
                    "english": "I try not to look at my phone before sleeping."
                }
            ]
        },
        {
            "title": "〜ようにしてください",
            "structure": "Verb [Dictionary / ない-form] + ようにしてください",
            "meaning": "Please try to / please make sure to...",
            "sentences": [
                {
                    "japanese": "時間に遅れないようにしてください。",
                    "reading": "じかんに おくれないように してください。",
                    "english": "Please make sure not to be late."
                },
                {
                    "japanese": "毎日日本語を話すようにしてください。",
                    "reading": "まいにち にほんごを はなすように してください。",
                    "english": "Please try to speak Japanese every day."
                }
            ]
        },
        {
            "title": "〜に 〜を 〜られます (Passive)",
            "structure": "Person + に + [Possession] + を + Verb [Passive]",
            "meaning": "Suffering / possessive passive: someone did something to my [thing]",
            "sentences": [
                {
                    "japanese": "電車の中で足を踏まれました。",
                    "reading": "でんしゃの なかで あしを ふまれました。",
                    "english": "Someone stepped on my foot on the train."
                },
                {
                    "japanese": "泥棒に財布を盗まれました。",
                    "reading": "どろぼうに さいふを ぬすまれました。",
                    "english": "My wallet was stolen by a thief."
                }
            ]
        },
        {
            "title": "〜で VS から (Material)",
            "structure": "Material + で (visible) / Material + から (transformed) + 作られます",
            "meaning": "Made of (で: raw material still visible) vs Made from (から: chemically/physically transformed)",
            "sentences": [
                {
                    "japanese": "この机は木で作られています。",
                    "reading": "この つくえは きで つくられています。",
                    "english": "This desk is made of wood."
                },
                {
                    "japanese": "ワインはぶどうから作られます。",
                    "reading": "ワインは ぶどうから つくられます。",
                    "english": "Wine is made from grapes."
                }
            ]
        },
        {
            "title": "〜のは、〜のが",
            "structure": "Verb [Dictionary form] + の + は / が + Adjective",
            "meaning": "Nominalizing a verb action ('doing X is...')",
            "sentences": [
                {
                    "japanese": "日本語を話すのは楽しいです。",
                    "reading": "にほんごを はなすのは たのしいです。",
                    "english": "Speaking Japanese is fun."
                },
                {
                    "japanese": "私は絵を描くのが好きです。",
                    "reading": "わたしは えを かくのが すきです。",
                    "english": "I like drawing pictures."
                }
            ]
        },
        {
            "title": "〜のをわすれた",
            "structure": "Verb [Dictionary form] + のをわすれました",
            "meaning": "Forgot to do...",
            "sentences": [
                {
                    "japanese": "手紙に切手を貼るのを忘れました。",
                    "reading": "てがみに きってを はるのを わすれました。",
                    "english": "I forgot to put a stamp on the letter."
                },
                {
                    "japanese": "電気を消すのを忘れて出かけました。",
                    "reading": "でんきを けすのを わすれて でかけました。",
                    "english": "I forgot to turn off the light and went out."
                }
            ]
        },
        {
            "title": "〜のをしっていますか",
            "structure": "Plain form (Verb/Adj/Noun+な) + のをしっていますか",
            "meaning": "Do you know that...?",
            "sentences": [
                {
                    "japanese": "田中さんが来月結婚するのを知っていますか。",
                    "reading": "たなかさんが らいげつ けっこんするのを しっていますか。",
                    "english": "Do you know that Tanaka is getting married next month?"
                },
                {
                    "japanese": "来週テストがあるのを知っていますか。",
                    "reading": "らいしゅう テストが あるのを しっていますか。",
                    "english": "Do you know that there is a test next week?"
                }
            ]
        },
        {
            "title": "Vて〜、Nで、(Reason)",
            "structure": "Verb [て/なくて] / い-Adj [くて] / Noun・な-Adj [で] + [Feeling/Result]",
            "meaning": "Because of X, Y happened (mild cause, often followed by emotions or non-volitional states)",
            "sentences": [
                {
                    "japanese": "ニュースを聞いてびっくりしました。",
                    "reading": "ニュースを きいて びっくりしました。",
                    "english": "I was surprised to hear the news."
                },
                {
                    "japanese": "地震で建物が壊れました。",
                    "reading": "じしんで たてものが こわれました。",
                    "english": "The building was damaged because of the earthquake."
                }
            ]
        },
        {
            "title": "〜とちゅうで",
            "structure": "Verb [Dictionary form] / Noun + の + とちゅうで",
            "meaning": "On the way to / in the middle of doing...",
            "sentences": [
                {
                    "japanese": "学校へ行く途中で友達に会いました。",
                    "reading": "がっこうへ いく とちゅうで ともだちに あいました。",
                    "english": "I met my friend on the way to school."
                },
                {
                    "japanese": "映画を見ている途中で寝てしまいました。",
                    "reading": "えいがを みている とちゅうで ねてしまいました。",
                    "english": "I fell asleep in the middle of watching the movie."
                }
            ]
        },
        {
            "title": "〜PF か、〜",
            "structure": "[Question word + Plain form] + か + Verb (知っています・分かりません)",
            "meaning": "Embedded WH-question: [who/what/when/where]...",
            "sentences": [
                {
                    "japanese": "会議が何時に始まるか教えてください。",
                    "reading": "かいぎが なんじに はじまるか おしえてください。",
                    "english": "Please tell me what time the meeting starts."
                },
                {
                    "japanese": "誰が来るか分かりません。",
                    "reading": "だれが くるか わかりません。",
                    "english": "I don't know who is coming."
                }
            ]
        },
        {
            "title": "〜かどうか、",
            "structure": "Plain form (Verb/い-Adj/な-Adj/Noun) + かどうか",
            "meaning": "Whether or not...",
            "sentences": [
                {
                    "japanese": "明日雨が降るかどうか分かりません。",
                    "reading": "あした あめが ふるかどうか わかりません。",
                    "english": "I don't know whether it will rain tomorrow or not."
                },
                {
                    "japanese": "この料理が辛いかどうか食べてみます。",
                    "reading": "この りょうりが からいかどうか たべてみます。",
                    "english": "I'll try eating this dish to see whether it's spicy or not."
                }
            ]
        },
        {
            "title": "〜てみる",
            "structure": "Verb [て-form] + みます",
            "meaning": "To try doing something (to see what happens / how it feels)",
            "sentences": [
                {
                    "japanese": "日本の納豆を食べてみたいです。",
                    "reading": "にほんの なっとうを たべてみたいです。",
                    "english": "I want to try eating Japanese natto."
                },
                {
                    "japanese": "この靴を履いてみてもいいですか。",
                    "reading": "この くつを はいてみても いいですか。",
                    "english": "May I try on these shoes?"
                }
            ]
        },
        {
            "title": "〜いただきます、〜くださいます、〜やります",
            "structure": "Receiver + に + Noun + を + いただきます / Giver + が + くださいます",
            "meaning": "Humble receiving (いただきます), honorific giving (くださいます), casual/downward giving (やります)",
            "sentences": [
                {
                    "japanese": "社長にお土産をいただきました。",
                    "reading": "しゃちょうに おみやげを いただきました。",
                    "english": "I humbly received a souvenir from the company president."
                },
                {
                    "japanese": "先生が辞書をくださいました。",
                    "reading": "せんせいが じしょを くださいました。",
                    "english": "My teacher kindly gave me a dictionary."
                }
            ]
        },
        {
            "title": "〜ていただく、てくださる、てやる",
            "structure": "Verb [て-form] + いただく / くださる / やる",
            "meaning": "Doing or receiving a favor politely (ていただく/てくださる) or casually to inferiors/pets (てやる)",
            "sentences": [
                {
                    "japanese": "先生に作文を直していただきました。",
                    "reading": "せんせいに さくぶんを なおして いただきました。",
                    "english": "I had the teacher correct my essay."
                },
                {
                    "japanese": "部長が駅まで送ってくださいました。",
                    "reading": "ぶちょうが えきまで おくって くださいました。",
                    "english": "The manager kindly drove me to the station."
                }
            ]
        },
        {
            "title": "〜てくださいませんか？",
            "structure": "Verb [て-form] + くださいませんか",
            "meaning": "Polite request: Would you please...?",
            "sentences": [
                {
                    "japanese": "ここで写真を撮ってくださいませんか。",
                    "reading": "ここで しゃしんを とって くださいませんか。",
                    "english": "Would you please take a picture here?"
                },
                {
                    "japanese": "ドアを開けてくださいませんか。",
                    "reading": "ドアを あけて くださいませんか。",
                    "english": "Would you please open the door?"
                }
            ]
        },
        {
            "title": "〜ために",
            "structure": "Verb [Dictionary form] / Noun + の + ために",
            "meaning": "For the sake of / in order to (clear intentional purpose or benefit)",
            "sentences": [
                {
                    "japanese": "日本へ行くために、お金を貯めています。",
                    "reading": "にほんへ いくために、おかねを ためています。",
                    "english": "I am saving money in order to go to Japan."
                },
                {
                    "japanese": "健康のために、毎日歩いています。",
                    "reading": "けんこうの ために、まいにち あるいています。",
                    "english": "I walk every day for the sake of my health."
                }
            ]
        },
        {
            "title": "〜のに〜",
            "structure": "Verb [Dictionary form] / Noun + のに + [使う・必要だ・かかる]",
            "meaning": "For the purpose of / takes [time/money] to do...",
            "sentences": [
                {
                    "japanese": "家を買うのにたくさんお金がいります。",
                    "reading": "いえを かうのに たくさん おかねが いります。",
                    "english": "A lot of money is needed to buy a house."
                },
                {
                    "japanese": "このアプリは漢字を覚えるのに便利です。",
                    "reading": "この アプリは かんじを おぼえるのに べんりです。",
                    "english": "This app is convenient for memorizing kanji."
                }
            ]
        },
        {
            "title": "Quantifier は・も",
            "structure": "Number/Quantifier + は (at least) / も (as many as)",
            "meaning": "は indicates minimum needed ('at least'); も emphasizes large amount ('as many/much as')",
            "sentences": [
                {
                    "japanese": "パーティーには10人は必要です。",
                    "reading": "パーティーには じゅうにんは ひつようです。",
                    "english": "At least 10 people are needed for the party."
                },
                {
                    "japanese": "昨日、コーヒーを5杯も飲みました。",
                    "reading": "きのう、コーヒーを ごはいも のみました。",
                    "english": "I drank as many as 5 cups of coffee yesterday."
                }
            ]
        },
        {
            "title": "〜そうです (looks like / seems like)",
            "structure": "Verb [ます-stem] / い-Adj [drop い] / な-Adj [stem] + そうです",
            "meaning": "Looks like / seems about to (visual impression or prediction)",
            "sentences": [
                {
                    "japanese": "今にも雨が降りそうです。",
                    "reading": "いまにも あめが ふりそうです。",
                    "english": "It looks like it's about to rain any moment."
                },
                {
                    "japanese": "このケーキはとても美味しそうですね。",
                    "reading": "この ケーキは とても おいしそうですね。",
                    "english": "This cake looks very delicious, doesn't it?"
                }
            ]
        },
        {
            "title": "〜てきます",
            "structure": "Verb [て-form] + きます",
            "meaning": "1) Go do X and come back; 2) Begin to / come to (gradual change)",
            "sentences": [
                {
                    "japanese": "ちょっとコンビニで買ってきます。",
                    "reading": "ちょっと コンビニで かってきます。",
                    "english": "I'll go buy it at the convenience store and come back."
                },
                {
                    "japanese": "だんだん涼しくなってきました。",
                    "reading": "だんだん すずしく なってきました。",
                    "english": "It has gradually become cooler."
                }
            ]
        },
        {
            "title": "〜すぎます",
            "structure": "Verb [ます-stem] / い-Adj [drop い] / な-Adj + すぎます",
            "meaning": "Too much / excessively",
            "sentences": [
                {
                    "japanese": "昨日、食べすぎてお腹が痛いです。",
                    "reading": "きのう、たべすぎて おなかが いたいです。",
                    "english": "I ate too much yesterday and my stomach hurts."
                },
                {
                    "japanese": "この問題は難しすぎます。",
                    "reading": "この もんだいは むずかしすぎます。",
                    "english": "This problem is too difficult."
                }
            ]
        },
        {
            "title": "〜やすいです",
            "structure": "Verb [ます-stem] + やすいです",
            "meaning": "Easy to do / tends to",
            "sentences": [
                {
                    "japanese": "このペンはとても書きやすいです。",
                    "reading": "この ペンは とても かきやすいです。",
                    "english": "This pen is very easy to write with."
                },
                {
                    "japanese": "先生の説明は分かりやすいです。",
                    "reading": "せんせいの せつめいは わかりやすいです。",
                    "english": "The teacher's explanation is easy to understand."
                }
            ]
        },
        {
            "title": "〜にくいです",
            "structure": "Verb [ます-stem] + にくいです",
            "meaning": "Difficult / hard to do",
            "sentences": [
                {
                    "japanese": "この漢字は覚えにくいです。",
                    "reading": "この かんじは おぼえにくいです。",
                    "english": "This kanji is hard to memorize."
                },
                {
                    "japanese": "この靴は硬くて歩きにくいです。",
                    "reading": "この くつは かたくて あるきにくいです。",
                    "english": "These shoes are stiff and hard to walk in."
                }
            ]
        },
        {
            "title": "〜にします・〜Verb",
            "structure": "い-Adj [く] / な-Adj [に] / Noun [に] + します",
            "meaning": "To make something [state] / to decide on [noun]",
            "sentences": [
                {
                    "japanese": "テレビの音を小さくしてください。",
                    "reading": "テレビの おとを ちいさく してください。",
                    "english": "Please make the TV volume quieter."
                },
                {
                    "japanese": "昼ご飯はラーメンにします。",
                    "reading": "ひるごはんは ラーメンに します。",
                    "english": "I'll have (decide on) ramen for lunch."
                }
            ]
        },
        {
            "title": "〜場合は",
            "structure": "Verb [Plain] / い-Adj / な-Adj [な] / Noun [の] + 場合は",
            "meaning": "In the case of / in the event that...",
            "sentences": [
                {
                    "japanese": "火事の場合は、エレベーターを使わないでください。",
                    "reading": "かじの ばあいは、エレベーターを つかわないで ください。",
                    "english": "In case of fire, please do not use the elevator."
                },
                {
                    "japanese": "遅れる場合は、必ず連絡してください。",
                    "reading": "おくれる ばあいは、かならず れんらくしてください。",
                    "english": "In case you will be late, please be sure to contact us."
                }
            ]
        },
        {
            "title": "〜のに",
            "structure": "Plain form (Verb/い-Adj + のに, な-Adj/Noun + なのに)",
            "meaning": "Even though / despite (expresses surprise or dissatisfaction)",
            "sentences": [
                {
                    "japanese": "たくさん勉強したのに、試験に落ちました。",
                    "reading": "たくさん べんきょうしたのに、しけんに おちました。",
                    "english": "Even though I studied a lot, I failed the exam."
                },
                {
                    "japanese": "日曜日なのに、仕事をしなければなりません。",
                    "reading": "にちようびなのに、しごとを しなければなりません。",
                    "english": "Even though it is Sunday, I have to work."
                }
            ]
        },
        {
            "title": "〜ところです",
            "structure": "Verb [Dictionary form] + ところです",
            "meaning": "Just about to do...",
            "sentences": [
                {
                    "japanese": "今から出かけるところです。",
                    "reading": "いまから でかける ところです。",
                    "english": "I am just about to go out now."
                },
                {
                    "japanese": "これから昼ご飯を食べるところです。",
                    "reading": "これから ひるごはんを たべる ところです。",
                    "english": "I am about to eat lunch now."
                }
            ]
        },
        {
            "title": "〜たところです",
            "structure": "Verb [た-form] + ところです",
            "meaning": "Just finished doing... (moments ago)",
            "sentences": [
                {
                    "japanese": "さっき空港に着いたところです。",
                    "reading": "さっき くうこうに ついた ところです。",
                    "english": "I just arrived at the airport a moment ago."
                },
                {
                    "japanese": "今、宿題が終わったところです。",
                    "reading": "いま、しゅくだいが おわった ところです。",
                    "english": "I just finished my homework right now."
                }
            ]
        },
        {
            "title": "〜ているところです",
            "structure": "Verb [て-form] + いるところです",
            "meaning": "In the middle of doing... right now",
            "sentences": [
                {
                    "japanese": "今、レポートを書いているところです。",
                    "reading": "いま、レポートを かいている ところです。",
                    "english": "I am in the middle of writing the report right now."
                },
                {
                    "japanese": "今、調べているところですので少々お待ちください。",
                    "reading": "いま、しらべている ところですので しょうしょう おまちください。",
                    "english": "I am checking it right now, so please wait a moment."
                }
            ]
        },
        {
            "title": "〜ばかり (recent)",
            "structure": "Verb [た-form] + ばかりです",
            "meaning": "Just did (subjective feeling that it happened very recently)",
            "sentences": [
                {
                    "japanese": "先月、日本に来たばかりです。",
                    "reading": "せんげつ、にほんに きたばかりです。",
                    "english": "I just came to Japan last month."
                },
                {
                    "japanese": "昼ご飯を食べたばかりなので、お腹がいっぱいです。",
                    "reading": "ひるごはんを たべたばかりなので、おなかが いっぱいです。",
                    "english": "Since I just ate lunch, I am full."
                }
            ]
        },
        {
            "title": "〜はず",
            "structure": "Plain form (Verb/い-Adj + はず, な-Adj+な + はず, Noun+の + はず)",
            "meaning": "Supposed to / expected to (based on logical reasoning)",
            "sentences": [
                {
                    "japanese": "田中さんは今日来るはずです。",
                    "reading": "たなかさんは きょう くるはずです。",
                    "english": "Tanaka is supposed to come today."
                },
                {
                    "japanese": "鍵をかけたから、部屋に入れないはずです。",
                    "reading": "かぎを かけたから、へやに はいれないはずです。",
                    "english": "Since I locked it, they shouldn't be able to enter the room."
                }
            ]
        },
        {
            "title": "〜そうです (I heard from~)",
            "structure": "Plain form (Verb/い-Adj/な-Adj+だ/Noun+だ) + そうです",
            "meaning": "Hearsay: I heard that... / They say that...",
            "sentences": [
                {
                    "japanese": "天気予報によると、明日は寒いそうです。",
                    "reading": "てんきよほうによると、あしたは さむいそうです。",
                    "english": "According to the weather forecast, it will be cold tomorrow."
                },
                {
                    "japanese": "山田さんは来月転勤するそうです。",
                    "reading": "やまださんは らいげつ てんきんするそうです。",
                    "english": "I heard that Yamada is transferring jobs next month."
                }
            ]
        },
        {
            "title": "〜ようです (appearance)",
            "structure": "Plain form (Verb/い-Adj, な-Adj+な, Noun+の) + ようです",
            "meaning": "It seems / appears that... (based on sensory observation)",
            "sentences": [
                {
                    "japanese": "外で人が話しているようです。",
                    "reading": "そとで ひとが はなしているようです。",
                    "english": "It seems people are talking outside."
                },
                {
                    "japanese": "風邪をひいたようです。",
                    "reading": "かぜを ひいたようです。",
                    "english": "It seems I have caught a cold."
                }
            ]
        },
        {
            "title": "〜Causative form 〜させます",
            "structure": "Gr1: a-stem + せる | Gr2: stem + させる | Gr3: する→させる, 来る→こさせる",
            "meaning": "Make or let someone do something (Causative)",
            "sentences": [
                {
                    "japanese": "母は子供に野菜を食べさせます。",
                    "reading": "ははは こどもに やさいを たべさせます。",
                    "english": "The mother makes her child eat vegetables."
                },
                {
                    "japanese": "先生は学生を早く帰らせました。",
                    "reading": "せんせいは がくせいを はやく かえらせました。",
                    "english": "The teacher let the students go home early."
                }
            ]
        },
        {
            "title": "〜は〜に〜を〜Causative form",
            "structure": "Causer + は + Causee + に + Object + を + Verb [Causative]",
            "meaning": "Causer makes/lets Causee do action on Object",
            "sentences": [
                {
                    "japanese": "部長は山田さんに資料をコピーさせました。",
                    "reading": "ぶちょうは やまださんに しりょうを コピーさせました。",
                    "english": "The manager had Yamada copy the documents."
                },
                {
                    "japanese": "両親は私に好きな大学を選ばせてくれました。",
                    "reading": "りょうしんは わたしに すきな だいがくを えらばせてくれました。",
                    "english": "My parents let me choose my favorite university."
                }
            ]
        },
        {
            "title": "〜Causative formて いただけませんか",
            "structure": "Verb [Causative て-form] + いただけませんか",
            "meaning": "Could you please let me do...? (very polite permission request)",
            "sentences": [
                {
                    "japanese": "すみませんが、明日休ませていただけませんか。",
                    "reading": "すみませんが、あした やすませて いただけませんか。",
                    "english": "Excuse me, could you please let me take tomorrow off?"
                },
                {
                    "japanese": "この仕事を私にやらせていただけませんか。",
                    "reading": "この しごとを わたしに やらせて いただけませんか。",
                    "english": "Could you please let me do this job?"
                }
            ]
        },
        {
            "title": "Honorific verbs (尊敬語)",
            "structure": "いらっしゃる / おっしゃる / なさる / お + Verb [ます-stem] + になる",
            "meaning": "Respectful language elevating the listener's or superior's actions",
            "sentences": [
                {
                    "japanese": "社長はもうお帰りになりました。",
                    "reading": "しゃちょうは もう おかえりに なりました。",
                    "english": "The company president has already gone home."
                },
                {
                    "japanese": "先生は何とおっしゃいましたか。",
                    "reading": "せんせいは なんと おっしゃいましたか。",
                    "english": "What did the teacher say?"
                }
            ]
        },
        {
            "title": "Humble verbs & expressions (謙譲語)",
            "structure": "まいる / いたす / 申す / 拝見する / お + Verb [ます-stem] + する",
            "meaning": "Humble language lowering one's own actions to show respect",
            "sentences": [
                {
                    "japanese": "明日、お宅へ伺います。",
                    "reading": "あした、おたくへ うかがいます。",
                    "english": "I will visit your home tomorrow."
                },
                {
                    "japanese": "お荷物を私がお持ちします。",
                    "reading": "おにもつを わたしが おもちします。",
                    "english": "Let me carry your luggage for you."
                }
            ]
        },
        {
            "title": "Polite verbs (丁寧語)",
            "structure": "です / ます / でございます",
            "meaning": "Polite expressions used to maintain respectful tone in general conversation",
            "sentences": [
                {
                    "japanese": "お手洗いは2階でございます。",
                    "reading": "おてあらいは にかいで ございます。",
                    "english": "The restroom is on the second floor."
                },
                {
                    "japanese": "こちらが新しいパンフレットでございます。",
                    "reading": "こちらが あたらしい パンフレットで ございます。",
                    "english": "Here is the new brochure."
                }
            ]
        }
    ],
    "N3": [
        {
            "title": "〜わけではない",
            "structure": "Plain form (Verb/Adj/Noun+な/である) + わけではない",
            "meaning": "It doesn't mean that / It is not necessarily the case that...",
            "sentences": [
                {
                    "japanese": "辛い食べ物が嫌いなわけではありませんが、あまり食べません。",
                    "reading": "からい たべものが きらいなわけでは ありませんが、あまり たべません。",
                    "english": "It doesn't mean I dislike spicy food, but I don't eat it often."
                },
                {
                    "japanese": "高いものがすべて良いものというわけではない。",
                    "reading": "たかいものが すべて よいものという わけではない。",
                    "english": "It is not necessarily true that expensive things are all good."
                },
                {
                    "japanese": "日本語が全く話せないわけではありません。",
                    "reading": "にほんごが まったく はなせない わけでは ありません。",
                    "english": "It is not that I cannot speak Japanese at all."
                }
            ]
        }
    ]
}

SEED_SPEAKING = {
    "N5": [
        {
            "title": "私の楽しい一日 (My Fun Day)",
            "target_text": "私は毎朝七時に起きます。朝ご飯にパンと卵を食べて、温かいお茶を飲みます。八時に友達と一緒に学校へ行きます。教室で日本語を一生懸命勉強します。先生はとても親切です。放課後は図書館で面白い本を読みます。夜は家族と美味しい晩ご飯を食べます。今日はとても楽しかったです。",
            "furigana_text": "<ruby>私<rt>わたし</rt></ruby>は<ruby>毎朝<rt>まいあさ</rt></ruby><ruby>七時<rt>しちじ</rt></ruby>に<ruby>起<rt>お</rt></ruby>きます。<ruby>朝<rt>あさ</rt></ruby>ご<ruby>飯<rt>はん</rt></ruby>にパンと<ruby>卵<rt>たまご</rt></ruby>を<ruby>食<rt>た</rt></ruby>べて、<ruby>温<rt>あたた</rt></ruby>かいお<ruby>茶<rt>ちゃ</rt></ruby>を<ruby>飲<rt>の</rt></ruby>みます。<ruby>八時<rt>はちじ</rt></ruby>に<ruby>友達<rt>ともだち</rt></ruby>と<ruby>一緒<rt>いっしょ</rt></ruby>に<ruby>学校<rt>がっこう</rt></ruby>へ<ruby>行<rt>い</rt></ruby>きます。<ruby>教室<rt>きょうしつ</rt></ruby>で<ruby>日本語<rt>にほんご</rt></ruby>を<ruby>一生懸命<rt>いっしょうけんめい</rt></ruby><ruby>勉強<rt>べんきょう</rt></ruby>します。<ruby>先生<rt>せんせい</rt></ruby>はとても<ruby>親切<rt>しんせつ</rt></ruby>です。<ruby>放課後<rt>ほうかご</rt></ruby>は<ruby>図書館<rt>としょかん</rt></ruby>で<ruby>面白<rt>おもしろ</rt></ruby>い<ruby>本<rt>ほん</rt></ruby>を<ruby>読<rt>よ</rt></ruby>みます。<ruby>夜<rt>よる</rt></ruby>は<ruby>家族<rt>かぞく</rt></ruby>と<ruby>美味<rt>おい</rt></ruby>しい<ruby>晩<rt>ばん</rt></ruby>ご<ruby>飯<rt>はん</rt></ruby>を<ruby>食<rt>た</rt></ruby>べます。<ruby>今日<rt>きょう</rt></ruby>はとても<ruby>楽<rt>たの</rt></ruby>しかったです。",
            "english_translation": "I wake up at seven every morning. For breakfast I eat bread and eggs, and drink warm green tea. At eight, I go to school together with my friend. In the classroom, I study Japanese very hard. The teacher is very kind. After school, I read interesting books in the library. At night, I eat a delicious dinner with my family. Today was very enjoyable.",
            "vocabulary_notes": ["毎朝 (まいあさ - every morning)", "食べる (たべる - to eat)", "学校 (がっこう - school)", "勉強 (べんきょう - study)", "友達 (ともだち - friend)"]
        },
        {
            "title": "日本の四季 (Four Seasons in Japan)",
            "target_text": "日本には美しい四季があります。春には桜の花が咲いて、公園で花見をします。夏は海で泳いだり、花火を見たりします。秋は木の葉が赤や黄色になってとても綺麗です。冬は雪が降って少し寒いですが、温かい鍋料理がとても美味しいです。私は日本の四季が大好きです。",
            "furigana_text": "<ruby>日本<rt>にほん</rt></ruby>には<ruby>美<rt>うつく</rt></ruby>しい<ruby>四季<rt>しき</rt></ruby>があります。<ruby>春<rt>はる</rt></ruby>には<ruby>桜<rt>さくら</rt></ruby>の<ruby>花<rt>はな</rt></ruby>が<ruby>咲<rt>さ</rt></ruby>いて、<ruby>公園<rt>こうえん</rt></ruby>で<ruby>花見<rt>はなみ</rt></ruby>をします。<ruby>夏<rt>なつ</rt></ruby>は<ruby>海<rt>うみ</rt></ruby>で<ruby>泳<rt>およ</rt></ruby>いだり、<ruby>花火<rt>はなび</rt></ruby>を<ruby>見<rt>み</rt></ruby>たりします。<ruby>秋<rt>あき</rt></ruby>は<ruby>木<rt>き</rt></ruby>の<ruby>葉<rt>は</rt></ruby>が<ruby>赤<rt>あか</rt></ruby>や<ruby>黄色<rt>きいろ</rt></ruby>になってとても<ruby>綺麗<rt>きれい</rt></ruby>です。<ruby>冬<rt>ふゆ</rt></ruby>は<ruby>雪<rt>ゆき</rt></ruby>が<ruby>降<rt>ふ</rt></ruby>って<ruby>少<rt>すこ</rt></ruby>し<ruby>寒<rt>さむ</rt></ruby>いですが、<ruby>温<rt>あたた</rt></ruby>かい<ruby>鍋<rt>なべ</rt></ruby><ruby>料理<rt>りょうり</rt></ruby>がとても<ruby>美味<rt>おい</rt></ruby>しいです。<ruby>私<rt>わたし</rt></ruby>は<ruby>日本<rt>にほん</rt></ruby>の<ruby>四季<rt>しき</rt></ruby>が<ruby>大好<rt>だいす</rt></ruby>きです。",
            "english_translation": "Japan has four beautiful seasons. In spring, cherry blossoms bloom, and people do hanami (flower viewing) in parks. In summer, we swim in the ocean or watch fireworks. In autumn, tree leaves turn red and yellow, becoming very pretty. In winter, snow falls and it is a little cold, but hot pot dishes are very delicious. I love Japan's four seasons.",
            "vocabulary_notes": ["四季 (しき - four seasons)", "春 (はる - spring)", "桜 (さくら - cherry blossom)", "冬 (ふゆ - winter)", "雪 (ゆき - snow)"]
        }
    ],
    "N4": [
        {
            "title": "初めての京都旅行 (First Trip to Kyoto)",
            "target_text": "先週、新幹線に乗って初めて京都へ旅行に行きました。京都には古いお寺や神社がたくさんあって、歴史を感じることができました。有名な金閣寺を見たとき、その美しさに感動しました。伝統的な旅館に泊まって、美味しい懐石料理をいただきました。着物を着て街を散歩した経験は、忘れられない思い出になりました。",
            "furigana_text": "<ruby>先週<rt>せんしゅう</rt></ruby>、<ruby>新幹線<rt>しんかんせん</rt></ruby>に<ruby>乗<rt>の</rt></ruby>って<ruby>初<rt>はじ</rt></ruby>めて<ruby>京都<rt>きょうと</rt></ruby>へ<ruby>旅行<rt>りょこう</rt></ruby>に<ruby>行<rt>い</rt></ruby>きました。<ruby>京都<rt>きょうと</rt></ruby>には<ruby>古<rt>ふる</rt></ruby>いお<ruby>寺<rt>てら</rt></ruby>や<ruby>神社<rt>じんじゃ</rt></ruby>がたくさんあって、<ruby>歴史<rt>れきし</rt></ruby>を<ruby>感<rt>かん</rt></ruby>じることができました。<ruby>有名<rt>ゆうめい</rt></ruby>な<ruby>金閣寺<rt>きんかくじ</rt></ruby>を<ruby>見<rt>み</rt></ruby>たとき、その<ruby>美<rt>うつく</rt></ruby>しさに<ruby>感動<rt>かんどう</rt></ruby>しました。<ruby>伝統的<rt>でんとうてき</rt></ruby>な<ruby>旅館<rt>りょかん</rt></ruby>に<ruby>泊<rt>と</rt></ruby>まって、<ruby>美味<rt>おい</rt></ruby>しい<ruby>懐石<rt>かいせき</rt></ruby><ruby>料理<rt>りょうり</rt></ruby>をいただきました。<ruby>着物<rt>きもの</rt></ruby>を<ruby>着<rt>き</rt></ruby>て<ruby>街<rt>まち</rt></ruby>を<ruby>散歩<rt>さんぽ</rt></ruby>した<ruby>経験<rt>けいけん</rt></ruby>は、<ruby>忘<rt>わす</rt></ruby>れられない<ruby>思<rt>おも</rt></ruby>い<ruby>出<rt>で</rt></ruby>になりました。",
            "english_translation": "Last week, I took the Shinkansen and traveled to Kyoto for the first time. Kyoto has many old temples and shrines, and I could feel the history. When I saw the famous Kinkaku-ji (Golden Pavilion), I was deeply moved by its beauty. I stayed at a traditional inn and enjoyed delicious Kaiseki dining. The experience of walking through the town wearing a kimono became an unforgettable memory.",
            "vocabulary_notes": ["旅行 (りょこう - travel)", "新幹線 (しんかんせん - bullet train)", "歴史 (れきし - history)", "旅館 (りょかん - traditional inn)", "経験 (けいけん - experience)"]
        }
    ],
    "N3": [
        {
            "title": "言葉の力とコミュニケーション (The Power of Words and Communication)",
            "target_text": "言語を学ぶということは、単に新しい単語や文法を覚えることだけではありません。その言葉が生まれた背景にある文化や、相手の感情を理解しようとする姿勢が大切です。意見が異なる場合でも、相手の立場に立って耳を傾けることで、思わぬ誤解を防ぐことができます。日々のコミュニケーションを通じて、より深い人間関係を築いていきたいと考えています。",
            "furigana_text": "<ruby>言語<rt>げんご</rt></ruby>を<ruby>学<rt>まな</rt></ruby>ぶということは、<ruby>単<rt>たん</rt></ruby>に<ruby>新<rt>あたら</rt></ruby>しい<ruby>単語<rt>たんご</rt></ruby>や<ruby>文法<rt>ぶんぽう</rt></ruby>を<ruby>覚<rt>おぼ</rt></ruby>えることだけではありません。その<ruby>言葉<rt>ことば</rt></ruby>が<ruby>生<rt>う</rt></ruby>まれた<ruby>背景<rt>はいけい</rt></ruby>にある<ruby>文化<rt>ぶんか</rt></ruby>や、<ruby>相手<rt>あいて</rt></ruby>の<ruby>感情<rt>かんじょう</rt></ruby>を<ruby>理解<rt>りかい</rt></ruby>しようとする<ruby>姿勢<rt>しせい</rt></ruby>が<ruby>大切<rt>たいせつ</rt></ruby>です。<ruby>意見<rt>いけん</rt></ruby>が<ruby>異<rt>こと</rt></ruby>なる<ruby>場合<rt>ばあい</rt></ruby>でも、<ruby>相手<rt>あいて</rt></ruby>の<ruby>立場<rt>たちば</rt></ruby>に<ruby>立<rt>た</rt></ruby>って<ruby>耳<rt>みみ</rt></ruby>を<ruby>傾<rt>かたむ</rt></ruby>けることで、<ruby>思<rt>おも</rt></ruby>わぬ<ruby>誤解<rt>ごかい</rt></ruby>を<ruby>防<rt>ふせ</rt></ruby>ぐことができます。<ruby>日々<rt>ひび</rt></ruby>のコミュニケーションを<ruby>通<rt>つう</rt></ruby>じて、より<ruby>深<rt>ふか</rt></ruby>い<ruby>人間<rt>にんげん</rt></ruby><ruby>関係<rt>かんけい</rt></ruby>を<ruby>築<rt>きず</rt></ruby>いていきたいと<ruby>考<rt>かんが</rt></ruby>えています。",
            "english_translation": "Learning a language is not simply memorizing new vocabulary and grammar. Understanding the culture behind the language and adopting an attitude of empathizing with the other person's emotions is crucial. Even when opinions differ, listening from the other person's perspective can prevent unexpected misunderstandings. Through daily communication, I want to build deeper relationships.",
            "vocabulary_notes": ["言語 (げんご - language)", "文法 (ぶんぽう - grammar)", "感情 (かんじょう - feelings/emotions)", "誤解 (ごかい - misunderstanding)", "人間関係 (にんげんかんけい - interpersonal relationships)"]
        }
    ]
}
