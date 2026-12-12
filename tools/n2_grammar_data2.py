# Ngữ pháp N2, phần 2. Cách viết: xem tools/n3_grammar_data.py

L5 = ("Khả năng, suy đoán", [
    ("Vます　かねない", "có thể sẽ (gây hậu quả xấu)",
     "Có khả năng dẫn đến điều xấu. Dù có dạng phủ định nhưng nghĩa là khẳng định.",
     [("そんなに{無理|むり}をしたら、{体|からだ}を{壊|こわ}しかねない。", "Cố quá sức như vậy thì có thể hỏng sức khỏe đấy.",
       """そんなに無理をしたら | nếu cố quá sức như vậy
体を{壊|こわ}し | làm hỏng cơ thể. Vます bỏ ます
かねない | có thể sẽ (xấu)
> 壊します → 壊し ＋ かねない"""),
      ("{一言|ひとこと}の{失言|しつげん}が{大|おお}きな{問題|もんだい}になりかねない。", "Một câu lỡ lời có thể trở thành vấn đề lớn.")]),
    ("Vます　かねる", "khó mà, không thể (lịch sự)",
     "Từ chối khéo: về lý do nào đó nên không thể làm. Hay dùng trong kinh doanh.",
     [("その{件|けん}については、お{答|こた}えしかねます。", "Về việc đó, chúng tôi khó có thể trả lời.",
       """その件については | về việc đó
お{答|こた}えし | trả lời. お ＋ Vます ＋ する (khiêm nhường)
かねます | khó mà (từ chối lịch sự)"""),
      ("{申|もう}し{訳|わけ}ございませんが、ご{希望|きぼう}には{応|おう}じかねます。", "Rất xin lỗi nhưng chúng tôi khó đáp ứng yêu cầu của quý khách.")]),
    ("Vます　{得|う}る／{得|え}ない", "có thể…／không thể…",
     "Khả năng xảy ra (không phải năng lực). 得る đọc うる hoặc える; phủ định chỉ đọc えない.",
     [("{地震|じしん}はいつでも{起|お}こり{得|う}る。", "Động đất có thể xảy ra bất cứ lúc nào.",
       """地震は | động đất
いつでも | bất cứ lúc nào
{起|お}こり{得|う}る | có thể xảy ra. Vます ＋ 得る
! Phủ định: あり得ない (không thể có)."""),
      ("そんなことはあり{得|え}ない。", "Chuyện như thế là không thể có.")]),
    ("Vる　っこない", "không đời nào…",
     "Phủ định mạnh khả năng, văn nói thân mật. ≈ わけがない.",
     [("こんな{難|むずか}しい{問題|もんだい}、{子|こ}どもに{分|わ}かりっこない。", "Bài khó thế này trẻ con không đời nào hiểu được.",
       """こんな難しい問題 | bài khó thế này
子どもに | với trẻ con
{分|わ}かりっこない | không đời nào hiểu. Vます ＋ っこない"""),
      ("{一日|いちにち}で{終|お}わりっこないよ。", "Không đời nào xong trong một ngày đâu.")]),
    ("Vる　ようがない", "không có cách nào để…",
     "Muốn làm nhưng không có phương pháp, cách thức.",
     [("{連絡先|れんらくさき}が{分|わ}からないので、{連絡|れんらく}のしようがない。", "Vì không biết thông tin liên lạc nên không có cách nào liên lạc.",
       """連絡先が{分|わ}からないので | vì không biết thông tin liên lạc
{連絡|れんらく}のしようがない | không có cách liên lạc. N ＋ の ＋ しようがない
> する → しよう (Vます bỏ ます: し ＋ よう)"""),
      ("ここまで{壊|こわ}れたら、{直|なお}しようがない。", "Hỏng đến mức này thì không có cách nào sửa.")]),
    ("Thể thông thường　に{相違|そうい}ない", "chắc chắn là (văn viết)",
     "Văn viết của に違いない.",
     [("これは{彼|かれ}の{仕業|しわざ}に{相違|そうい}ない。", "Đây chắc chắn là việc làm của hắn.",
       """これは | cái này
{彼|かれ}の{仕業|しわざ} | việc làm của hắn
に相違ない | chắc chắn là"""),
      ("{犯人|はんにん}は{内部|ないぶ}の{人間|にんげん}に{相違|そうい}ない。", "Thủ phạm chắc chắn là người nội bộ.")]),
])

L6 = ("Phạm vi, bổ sung", [
    ("N　に{限|かぎ}らず", "không chỉ… (mà cả)",
     "Không giới hạn ở N, mà phạm vi rộng hơn.",
     [("この{歌|うた}は{若者|わかもの}に{限|かぎ}らず、{大人|おとな}にも{人気|にんき}がある。", "Bài hát này không chỉ giới trẻ mà cả người lớn cũng thích.",
       """この歌は | bài hát này
若者に限らず | không chỉ giới trẻ
大人にも人気がある | cả người lớn cũng yêu thích"""),
      ("{日本|にほん}に{限|かぎ}らず、{多|おお}くの{国|くに}で{高齢化|こうれいか}が{進|すす}んでいる。", "Không chỉ Nhật mà ở nhiều nước, già hóa dân số đang tiến triển.")]),
    ("N　に{限|かぎ}って", "riêng…, đúng lúc… thì lại",
     "Riêng trường hợp N thì đặc biệt (thường là điều xấu bất ngờ, hoặc tin tưởng: うちの子に限って).",
     [("{急|いそ}いでいる{時|とき}に{限|かぎ}って、{電車|でんしゃ}が{遅|おく}れる。", "Đúng lúc đang vội thì tàu lại trễ.",
       """{急|いそ}いでいる{時|とき}に | lúc đang vội
限って | đúng lúc đó thì lại
電車が遅れる | tàu trễ"""),
      ("うちの{子|こ}に{限|かぎ}って、そんなことはしない。", "Riêng con tôi thì không làm chuyện như thế đâu.")]),
    ("N　はもとより／はもちろん", "… thì đương nhiên rồi, (cả)… cũng",
     "N là đương nhiên, ngoài ra còn mở rộng. はもとより trang trọng hơn.",
     [("この{店|みせ}は{味|あじ}はもとより、{雰囲気|ふんいき}も{素晴|すば}らしい。", "Quán này vị ngon thì khỏi nói, không khí cũng tuyệt vời.",
       """この店は | quán này
味はもとより | vị thì đương nhiên rồi
雰囲気も素晴らしい | không khí cũng tuyệt vời"""),
      ("{英語|えいご}はもちろん、{中国語|ちゅうごくご}も{話|はな}せる。", "Tiếng Anh thì đương nhiên rồi, tôi còn nói được cả tiếng Trung.")]),
    ("Thể thông thường　ばかりか／ばかりでなく", "không những… mà còn",
     "Bổ sung thêm điều mức độ cao hơn, thường bất ngờ.",
     [("{彼|かれ}は{遅刻|ちこく}したばかりか、{宿題|しゅくだい}も{忘|わす}れた。", "Cậu ta không những đến muộn mà còn quên bài tập.",
       """{彼|かれ}は | cậu ta
遅刻したばかりか | không những đến muộn
宿題も{忘|わす}れた | còn quên bài tập"""),
      ("この{薬|くすり}は{効|き}かないばかりか、{副作用|ふくさよう}もある。", "Thuốc này không những không hiệu quả mà còn có tác dụng phụ.")]),
    ("Thể thông thường　{上|うえ}（に）", "hơn nữa, thêm vào đó",
     "Bổ sung cùng chiều (tốt + tốt, xấu + xấu).",
     [("この{部屋|へや}は{広|ひろ}い{上|うえ}に、{家賃|やちん}も{安|やす}い。", "Căn phòng này đã rộng lại còn rẻ.",
       """この部屋は | căn phòng này
広い上に | đã rộng hơn nữa
家賃も安い | tiền thuê cũng rẻ"""),
      ("{道|みち}に{迷|まよ}った{上|うえ}に、{雨|あめ}まで{降|ふ}ってきた。", "Đã lạc đường lại còn mưa nữa.")]),
    ("N　に{至|いた}るまで", "cho đến tận…",
     "Phạm vi rộng, bao gồm cả đến chi tiết nhỏ nhất.",
     [("{彼|かれ}は{服装|ふくそう}から{話|はな}し{方|かた}に{至|いた}るまで、{父親|ちちおや}にそっくりだ。", "Từ cách ăn mặc cho đến cách nói chuyện, anh ấy giống hệt bố.",
       """服装から | từ trang phục
{話|はな}し{方|かた}に至るまで | cho đến tận cách nói
父親にそっくりだ | giống hệt bố"""),
      ("{子|こ}どもから{老人|ろうじん}に{至|いた}るまで、{誰|だれ}でも{参加|さんか}できる。", "Từ trẻ em đến người già, ai cũng có thể tham gia.")]),
])

L7 = ("Căn cứ, quan hệ", [
    ("N　をめぐって／をめぐる", "xoay quanh (vấn đề tranh luận)",
     "Đối tượng của tranh luận, tranh chấp.",
     [("{新|あたら}しい{空港|くうこう}の{建設|けんせつ}をめぐって、{住民|じゅうみん}が{反対|はんたい}している。", "Xoay quanh việc xây sân bay mới, người dân đang phản đối.",
       """新しい空港の建設 | việc xây sân bay mới
をめぐって | xoay quanh
住民が反対している | người dân đang phản đối"""),
      ("{遺産|いさん}をめぐる{争|あらそ}いが{続|つづ}いている。", "Tranh chấp xoay quanh tài sản thừa kế vẫn tiếp diễn.")]),
    ("N　に{応|おう}じて", "tùy theo, đáp ứng…",
     "Thay đổi tương ứng theo N.",
     [("{能力|のうりょく}に{応|おう}じて{給料|きゅうりょう}が{決|き}まる。", "Lương được quyết định tùy theo năng lực.",
       """能力に応じて | tùy theo năng lực
給料が{決|き}まる | lương được quyết định"""),
      ("お{客様|きゃくさま}の{予算|よさん}に{応|おう}じて、プランを{提案|ていあん}します。", "Chúng tôi đề xuất gói phù hợp với ngân sách của quý khách.")]),
    ("N　に{基|もと}づいて／に{基|もと}づく", "dựa trên, căn cứ vào…",
     "Lấy N (dữ liệu, luật, kinh nghiệm) làm cơ sở.",
     [("この{映画|えいが}は{事実|じじつ}に{基|もと}づいて{作|つく}られた。", "Bộ phim này được làm dựa trên sự thật.",
       """この映画は | bộ phim này
事実に基づいて | dựa trên sự thật
{作|つく}られた | đã được làm. 作る → 作られる (bị động)"""),
      ("{調査|ちょうさ}の{結果|けっか}に{基|もと}づいて、{計画|けいかく}を{立|た}てる。", "Lập kế hoạch dựa trên kết quả khảo sát.")]),
    ("N　をもとに（して）", "lấy… làm cơ sở, dựa vào…",
     "Dùng N làm chất liệu, gợi ý để tạo ra cái mới.",
     [("この{小説|しょうせつ}は{作者|さくしゃ}の{体験|たいけん}をもとに{書|か}かれた。", "Cuốn tiểu thuyết này được viết dựa trên trải nghiệm của tác giả.",
       """この小説は | cuốn tiểu thuyết này
作者の体験をもとに | dựa trên trải nghiệm của tác giả
{書|か}かれた | đã được viết"""),
      ("アンケートをもとに、{新商品|しんしょうひん}を{開発|かいはつ}した。", "Dựa trên phiếu khảo sát, chúng tôi đã phát triển sản phẩm mới.")]),
    ("N　を{中心|ちゅうしん}に（して）", "lấy… làm trung tâm",
     "N là trung tâm, trọng tâm.",
     [("{駅|えき}を{中心|ちゅうしん}に{町|まち}が{発展|はってん}した。", "Thị trấn phát triển lấy nhà ga làm trung tâm.",
       """駅を中心に | lấy nhà ga làm trung tâm
町が発展した | thị trấn đã phát triển"""),
      ("{今回|こんかい}の{会議|かいぎ}は{予算|よさん}の{問題|もんだい}を{中心|ちゅうしん}に{話|はな}し{合|あ}われた。", "Cuộc họp lần này thảo luận chủ yếu về vấn đề ngân sách.")]),
    ("N　を{通|つう}じて／を{通|とお}して", "thông qua…; suốt (thời gian)",
     "Phương tiện, trung gian. Với thời gian: suốt cả (一年を通じて).",
     [("{友人|ゆうじん}を{通|つう}じて、{彼女|かのじょ}と{知|し}り{合|あ}った。", "Tôi quen cô ấy thông qua một người bạn.",
       """友人を通じて | thông qua bạn
彼女と | với cô ấy
{知|し}り{合|あ}った | đã quen biết"""),
      ("この{地方|ちほう}は{一年|いちねん}を{通|つう}じて{暖|あたた}かい。", "Vùng này ấm áp suốt cả năm.")]),
    ("N　をこめて", "gửi gắm, với cả (tấm lòng)",
     "Đặt cảm xúc, tấm lòng vào hành động.",
     [("{感謝|かんしゃ}の{気持|きも}ちをこめて、{手紙|てがみ}を{書|か}いた。", "Tôi đã viết thư với tất cả lòng biết ơn.",
       """感謝の気持ちを | tấm lòng biết ơn
こめて | gửi gắm
手紙を{書|か}いた | đã viết thư"""),
      ("{母|はは}が{心|こころ}をこめて{作|つく}ったお{弁当|べんとう}だ。", "Đây là hộp cơm mẹ làm bằng cả tấm lòng.")]),
    ("N　にかけては", "về mặt…, riêng về…(thì giỏi nhất)",
     "Về lĩnh vực N thì có năng lực vượt trội.",
     [("{料理|りょうり}の{腕|うで}にかけては、{彼|かれ}の{右|みぎ}に{出|で}る{者|もの}はいない。", "Về tay nghề nấu ăn thì không ai vượt được anh ấy.",
       """料理の{腕|うで}にかけては | về tay nghề nấu ăn
{彼|かれ}の{右|みぎ}に{出|で}る{者|もの}はいない | không ai vượt qua anh ấy. Thành ngữ"""),
      ("{足|あし}の{速|はや}さにかけては、{誰|だれ}にも{負|ま}けない。", "Về tốc độ chạy thì tôi không thua ai.")]),
])

L8 = ("Xu hướng, trạng thái", [
    ("Vます／N　がちだ", "hay…, có xu hướng…",
     "Dễ xảy ra điều không tốt, thường xuyên như vậy.",
     [("{冬|ふゆ}は{風邪|かぜ}をひきがちだ。", "Mùa đông hay bị cảm.",
       """冬は | mùa đông
{風邪|かぜ}をひき | bị cảm. Vます bỏ ます
がちだ | hay, dễ"""),
      ("{最近|さいきん}、{彼|かれ}は{学校|がっこう}を{休|やす}みがちだ。", "Gần đây cậu ấy hay nghỉ học.")]),
    ("Vます／N　{気味|ぎみ}", "hơi có vẻ…",
     "Có chút dấu hiệu (thường xấu): 風邪気味, 疲れ気味, 太り気味.",
     [("{最近|さいきん}、{少|すこ}し{疲|つか}れ{気味|ぎみ}だ。", "Gần đây tôi hơi mệt.",
       """最近 | gần đây
少し | hơi
{疲|つか}れ{気味|ぎみ}だ | có vẻ mệt. Vます ＋ 気味"""),
      ("{風邪|かぜ}{気味|ぎみ}なので、{今日|きょう}は{早|はや}く{寝|ね}ます。", "Tôi hơi cảm nên hôm nay ngủ sớm.")]),
    ("Vます　つつある", "đang dần…",
     "Sự thay đổi đang diễn ra theo một hướng. Văn viết.",
     [("{地球|ちきゅう}の{気温|きおん}は{上昇|じょうしょう}しつつある。", "Nhiệt độ trái đất đang dần tăng.",
       """地球の気温は | nhiệt độ trái đất
上昇し | tăng. 上昇する → し
つつある | đang dần"""),
      ("{町|まち}の{様子|ようす}は{少|すこ}しずつ{変|か}わりつつある。", "Diện mạo thị trấn đang dần thay đổi.")]),
    ("Vます　きる／きれない", "làm hết, làm trọn／không thể làm hết",
     "Hoàn thành trọn vẹn đến cuối. きれない: không thể làm hết vì quá nhiều.",
     [("{一晩|ひとばん}でこの{本|ほん}を{読|よ}み{切|き}った。", "Tôi đã đọc hết cuốn sách này trong một đêm.",
       """一晩で | trong một đêm
この本を | cuốn sách này
{読|よ}み{切|き}った | đã đọc hết. Vます ＋ 切る"""),
      ("こんなにたくさん、{一人|ひとり}では{食|た}べきれない。", "Nhiều thế này một mình không ăn hết được.")]),
    ("Vます　{抜|ぬ}く", "làm đến cùng",
     "Vượt qua khó khăn để làm đến cùng.",
     [("{最後|さいご}まで{走|はし}り{抜|ぬ}いた。", "Tôi đã chạy đến tận đích.",
       """最後まで | đến cuối cùng
{走|はし}り{抜|ぬ}いた | đã chạy đến cùng. Vます ＋ 抜く"""),
      ("{考|かんが}え{抜|ぬ}いた{結果|けっか}、{転職|てんしょく}することにした。", "Sau khi suy nghĩ thấu đáo, tôi quyết định chuyển việc.")]),
    ("Vます／N　かけ", "đang dở, làm dở",
     "Hành động bắt đầu nhưng chưa xong. Vます ＋ かけの ＋ N.",
     [("{机|つくえ}の{上|うえ}に{飲|の}みかけのコーヒーがある。", "Trên bàn có cốc cà phê đang uống dở.",
       """机の上に | trên bàn
{飲|の}みかけの | đang uống dở. Vます ＋ かけ ＋ の
コーヒーがある | có cà phê"""),
      ("{読|よ}みかけの{本|ほん}を{電車|でんしゃ}に{忘|わす}れた。", "Tôi để quên cuốn sách đang đọc dở trên tàu.")]),
    ("N　だらけ", "toàn là, đầy (thứ không tốt)",
     "Đầy những thứ không mong muốn: ミスだらけ, 泥だらけ, {傷|きず}だらけ.",
     [("{子|こ}どもが{泥|どろ}だらけになって{帰|かえ}ってきた。", "Con tôi về nhà người dính đầy bùn.",
       """子どもが | đứa trẻ
{泥|どろ}だらけになって | lấm lem bùn đất
帰ってきた | đã về"""),
      ("この{作文|さくぶん}は{間違|まちが}いだらけだ。", "Bài văn này toàn lỗi sai.")]),
    ("Vた　きり", "từ khi… rồi không (thêm) nữa",
     "Vた きり: sau hành động đó thì tình trạng không thay đổi (không gặp lại, không quay về).",
     [("{彼|かれ}とは{去年|きょねん}{会|あ}ったきり、{連絡|れんらく}していない。", "Từ lần gặp anh ấy năm ngoái, tôi không liên lạc nữa.",
       """彼とは | với anh ấy
去年{会|あ}ったきり | gặp năm ngoái rồi thôi. Vた ＋ きり
連絡していない | không liên lạc"""),
      ("{息子|むすこ}は{朝|あさ}{出|で}かけたきり、まだ{帰|かえ}ってこない。", "Con trai tôi ra ngoài từ sáng đến giờ vẫn chưa về.")]),
])

L9 = ("Cảm xúc, nhấn mạnh", [
    ("Vない　ざるを{得|え}ない", "buộc phải…, đành phải…",
     "Không muốn nhưng do hoàn cảnh nên bắt buộc. する → せざるを得ない.",
     [("{台風|たいふう}のため、{旅行|りょこう}を{中止|ちゅうし}せざるを{得|え}なかった。", "Vì bão nên đành phải hủy chuyến du lịch.",
       """台風のため | vì bão
旅行を中止せざるを得なかった | đành phải hủy chuyến du lịch
> する → せざるを得ない (ngoại lệ)"""),
      ("{上司|じょうし}の{命令|めいれい}なら、{従|したが}わざるを{得|え}ない。", "Nếu là lệnh của cấp trên thì đành phải theo.")]),
    ("Vない　ずにはいられない／ないではいられない", "không thể không…, không kìm được",
     "Cảm xúc dâng lên không kìm được.",
     [("その{話|はなし}を{聞|き}いて、{笑|わら}わずにはいられなかった。", "Nghe chuyện đó tôi không nhịn được cười.",
       """その話を聞いて | nghe câu chuyện đó
{笑|わら}わずには | mà không cười. Vない bỏ ない ＋ ずには
いられなかった | không thể chịu được
> 笑う → 笑わない → 笑わずには"""),
      ("{困|こま}っている{人|ひと}を{見|み}ると、{助|たす}けないではいられない。", "Thấy người gặp khó khăn là tôi không thể không giúp.")]),
    ("Vて／Aくて　たまらない／しょうがない／ならない", "… không chịu nổi, vô cùng",
     "Cảm xúc, cảm giác rất mạnh. てならない trang trọng, thường với cảm xúc tự phát ({気|き}がする, 心配).",
     [("{試験|しけん}の{結果|けっか}が{心配|しんぱい}でたまらない。", "Tôi lo cho kết quả thi không chịu nổi.",
       """試験の結果が | kết quả kỳ thi
心配で | lo lắng. Aな → で
たまらない | không chịu nổi"""),
      ("{故郷|こきょう}の{母|はは}のことが{思|おも}い{出|だ}されてならない。", "Tôi cứ nhớ đến mẹ ở quê không nguôi.")]),
    ("Vる　ものか／もんか", "không đời nào (làm)…!",
     "Phủ định mạnh với cảm xúc, quyết tâm. Văn nói.",
     [("あんな{店|みせ}、{二度|にど}と{行|い}くものか。", "Cái quán đó không đời nào tôi quay lại lần nữa.",
       """あんな店 | cái quán như thế
二度と | lần thứ hai
{行|い}くものか | không đời nào đi"""),
      ("{負|ま}けるもんか。{最後|さいご}まで{頑張|がんば}る。", "Không đời nào thua. Tôi sẽ cố đến cùng.")]),
    ("Từ để hỏi ＋ Thể thông thường　ことか", "biết bao, biết chừng nào",
     "Cảm thán mạnh. Thường đi với どんなに, 何度, どれほど.",
     [("{合格|ごうかく}の{知|し}らせを{聞|き}いて、どんなに{嬉|うれ}しかったことか。", "Nghe tin đỗ, tôi đã vui biết bao.",
       """合格の知らせを聞いて | nghe tin đỗ
どんなに | biết bao
嬉しかったことか | đã vui biết chừng nào"""),
      ("{何度|なんど}{注意|ちゅうい}したことか。", "Tôi đã nhắc bao nhiêu lần rồi.")]),
    ("Vる　に{越|こ}したことはない", "tốt nhất là…",
     "Làm như vậy là tốt nhất (dù không bắt buộc).",
     [("{安|やす}いに{越|こ}したことはないが、{品質|ひんしつ}も{大切|たいせつ}だ。", "Rẻ thì tốt nhất rồi, nhưng chất lượng cũng quan trọng.",
       """安いに越したことはない | rẻ là tốt nhất
が | nhưng
品質も大切だ | chất lượng cũng quan trọng"""),
      ("{用心|ようじん}するに{越|こ}したことはない。", "Cẩn thận vẫn hơn.")]),
    ("Vる　ほか（は）ない／よりほかない", "đành phải, không còn cách nào khác",
     "Không có lựa chọn nào khác. Trang trọng hơn しかない.",
     [("{電車|でんしゃ}が{止|と}まっているので、{歩|ある}いて{帰|かえ}るほかない。", "Tàu đang dừng nên đành phải đi bộ về.",
       """電車が止まっているので | vì tàu đang dừng
歩いて帰る | đi bộ về
ほかない | đành phải"""),
      ("{誰|だれ}も{来|こ}ないなら、{自分|じぶん}でやるよりほかない。", "Nếu không ai đến thì đành tự làm thôi.")]),
])

L10 = ("So sánh, mức độ", [
    ("Vる　くらいなら", "nếu phải… thì thà…",
     "Thà làm B còn hơn phải làm A (A là điều rất không muốn).",
     [("あんな{人|ひと}に{頼|たの}むくらいなら、{自分|じぶん}でやったほうがいい。", "Nếu phải nhờ người như thế thì thà tự làm còn hơn.",
       """あんな人に{頼|たの}む | nhờ người như thế
くらいなら | nếu phải… thì thà
自分でやったほうがいい | tự làm thì hơn"""),
      ("{途中|とちゅう}でやめるくらいなら、{最初|さいしょ}からやらないほうがいい。", "Nếu bỏ giữa chừng thì thà đừng làm từ đầu.")]),
    ("Thể thông thường　というより", "nói là… thì đúng hơn là…",
     "Diễn đạt chính xác hơn: không phải A mà đúng hơn là B.",
     [("{今日|きょう}は{暖|あたた}かいというより、{暑|あつ}いくらいだ。", "Hôm nay nói là ấm thì đúng hơn là nóng.",
       """今日は | hôm nay
暖かいというより | nói là ấm thì
暑いくらいだ | đúng hơn là nóng"""),
      ("{彼|かれ}は{友達|ともだち}というより{家族|かぞく}のような{存在|そんざい}だ。", "Anh ấy giống như gia đình hơn là bạn bè.")]),
    ("Thể thông thường／N　どころか", "chẳng những không… mà ngược lại",
     "Thực tế trái hẳn hoặc vượt xa điều được nói đến.",
     [("{薬|くすり}を{飲|の}んだのに、{良|よ}くなるどころか、{悪|わる}くなった。", "Đã uống thuốc mà chẳng những không đỡ, ngược lại còn tệ hơn.",
       """薬を飲んだのに | đã uống thuốc vậy mà
{良|よ}くなるどころか | chẳng những không đỡ
悪くなった | ngược lại tệ hơn"""),
      ("{貯金|ちょきん}どころか、{借金|しゃっきん}がある。", "Tiết kiệm gì chứ, tôi còn đang nợ.")]),
    ("Vる／N　どころではない", "không phải lúc để…",
     "Không có thời gian, tâm trí để làm việc đó.",
     [("{仕事|しごと}が{忙|いそが}しくて、{旅行|りょこう}どころではない。", "Công việc bận quá, chẳng phải lúc đi du lịch.",
       """仕事が忙しくて | công việc bận
旅行どころではない | không phải lúc du lịch"""),
      ("{明日|あした}が{試験|しけん}なので、{遊|あそ}ぶどころではない。", "Mai thi rồi nên chẳng phải lúc mà chơi.")]),
    ("Thể thông thường／N　にすぎない", "chỉ là…, chẳng qua là…",
     "Nhấn mạnh không có gì hơn mức đó, đánh giá thấp.",
     [("これは{私|わたし}の{個人的|こじんてき}な{意見|いけん}にすぎない。", "Đây chỉ là ý kiến cá nhân của tôi.",
       """これは | đây
私の個人的な意見 | ý kiến cá nhân của tôi
にすぎない | chỉ là"""),
      ("{彼|かれ}の{話|はなし}は{噂|うわさ}にすぎない。", "Chuyện anh ta nói chỉ là tin đồn.")]),
    ("Vる／N　に{限|かぎ}る", "… là nhất",
     "Người nói cho rằng đó là tốt nhất (chủ quan).",
     [("{疲|つか}れた{時|とき}は、{寝|ね}るに{限|かぎ}る。", "Lúc mệt thì ngủ là nhất.",
       """{疲|つか}れた{時|とき}は | lúc mệt
{寝|ね}るに{限|かぎ}る | ngủ là nhất. Vる ＋ に限る"""),
      ("{夏|なつ}はビールに{限|かぎ}る。", "Mùa hè thì bia là nhất.")]),
    ("N　ほど〜はない", "không có… nào… bằng N",
     "So sánh nhất: N là nhất.",
     [("{家族|かぞく}と{過|す}ごす{時間|じかん}ほど{幸|しあわ}せなことはない。", "Không có gì hạnh phúc bằng thời gian ở bên gia đình.",
       """家族と{過|す}ごす時間 | thời gian ở bên gia đình
ほど | bằng
幸せなことはない | không có điều gì hạnh phúc"""),
      ("{彼|かれ}ほど{仕事|しごと}が{早|はや}い{人|ひと}はいない。", "Không ai làm việc nhanh bằng anh ấy.")]),
])

L11 = ("Lập trường, đánh giá", [
    ("N　からすると／からすれば", "xét từ (lập trường, căn cứ)…",
     "Nhìn từ lập trường, góc độ của N để đánh giá.",
     [("{親|おや}からすれば、{子|こ}どもはいくつになっても{子|こ}どもだ。", "Xét từ lập trường của cha mẹ, con cái bao nhiêu tuổi vẫn là con.",
       """親からすれば | từ lập trường cha mẹ
子どもは | con cái
いくつになっても | dù bao nhiêu tuổi
子どもだ | vẫn là con"""),
      ("{彼|かれ}の{話|はな}し{方|かた}からすると、{関西|かんさい}の{人|ひと}だろう。", "Xét từ cách nói chuyện, chắc anh ấy là người Kansai.")]),
    ("N　からして", "ngay cả (cái cơ bản nhất)…",
     "Lấy một ví dụ cơ bản để nói những cái khác càng như vậy.",
     [("この{映画|えいが}はタイトルからして{面白|おもしろ}そうだ。", "Bộ phim này ngay cả tựa đề đã thấy hay rồi.",
       """この映画は | bộ phim này
タイトルからして | ngay từ tựa đề
面白そうだ | có vẻ hay"""),
      ("{彼|かれ}は{態度|たいど}からして{失礼|しつれい}だ。", "Hắn ngay cả thái độ đã thất lễ rồi.")]),
    ("N　にしたら／にすれば", "đối với (người đó) mà nói",
     "Đứng ở vị trí của người khác để suy đoán cảm nghĩ.",
     [("{子|こ}どもにしたら、{親|おや}の{期待|きたい}は{重|おも}いものだ。", "Đối với con cái, kỳ vọng của bố mẹ là gánh nặng.",
       """子どもにしたら | đứng ở vị trí con cái
親の期待は | kỳ vọng của bố mẹ
{重|おも}いものだ | là thứ nặng nề"""),
      ("{店|みせ}にすれば、{雨|あめ}の{日|ひ}は{客|きゃく}が{少|すく}なくて{困|こま}るだろう。", "Với cửa hàng thì ngày mưa ít khách chắc khổ lắm.")]),
    ("Thể thông thường　だけあって", "quả không hổ danh, đúng là…",
     "Kết quả tương xứng với danh tiếng, nỗ lực (khen).",
     [("{十年|じゅうねん}も{住|す}んでいただけあって、{日本語|にほんご}がぺらぺらだ。", "Quả không hổ là đã sống mười năm, tiếng Nhật trôi chảy.",
       """十年も{住|す}んでいた | đã sống tận mười năm
だけあって | quả không hổ là
日本語がぺらぺらだ | tiếng Nhật trôi chảy"""),
      ("{高|たか}いだけあって、この{靴|くつ}は{丈夫|じょうぶ}だ。", "Đúng là đắt có khác, đôi giày này bền.")]),
    ("N　{上|じょう}／{上|うえ}で", "về mặt…; sau khi…",
     "N ＋ {上|じょう}: về mặt (法律{上|じょう}, 健康{上|じょう}). Vた ＋ {上|うえ}で: sau khi làm A rồi mới B (cẩn thận).",
     [("よく{考|かんが}えた{上|うえ}で、{返事|へんじ}をします。", "Sau khi suy nghĩ kỹ, tôi sẽ trả lời.",
       """よく{考|かんが}えた | đã suy nghĩ kỹ
{上|うえ}で | sau khi
返事をします | sẽ trả lời"""),
      ("{健康上|けんこうじょう}の{理由|りゆう}で{退職|たいしょく}した。", "Tôi đã nghỉ việc vì lý do sức khỏe.")]),
    ("Thể thông thường　というものだ／というものではない", "đó mới là…／không phải cứ… là",
     "というものだ: khẳng định bản chất. というものではない: phủ định quan niệm chung.",
     [("{高|たか}ければいいというものではない。", "Không phải cứ đắt là tốt.",
       """{高|たか}ければいい | nếu đắt là tốt. Aい → ければ
というものではない | không phải cứ là"""),
      ("{困|こま}っている{人|ひと}を{助|たす}けるのが{友達|ともだち}というものだ。", "Giúp người đang khó khăn, đó mới là bạn bè.")]),
    ("Vない　こともない", "không phải là không…",
     "Phủ định hai lần: có thể, nhưng không hoàn toàn tích cực.",
     [("{辛|から}い{料理|りょうり}は{食|た}べられないこともない。", "Món cay thì không phải là không ăn được.",
       """{辛|から}い{料理|りょうり}は | món cay thì
{食|た}べられない | không ăn được
こともない | không phải là"""),
      ("{急|いそ}げば、{間|ま}に{合|あ}わないこともない。", "Nếu vội thì không phải là không kịp.")]),
    ("Vる　まい", "sẽ không… (quyết tâm); chắc không…",
     "Quyết tâm không làm (= ないつもりだ), hoặc suy đoán phủ định (= ないだろう). Văn viết.",
     [("もう{二度|にど}とあの{店|みせ}には{行|い}くまい。", "Tôi sẽ không bao giờ đến quán đó nữa.",
       """もう二度と | không bao giờ nữa
あの店には | đến quán đó
{行|い}くまい | sẽ không đi. Vる ＋ まい"""),
      ("{彼|かれ}は{何|なに}も{言|い}うまい。", "Chắc anh ấy sẽ không nói gì đâu.")]),
])

LESSONS_2 = [L5, L6, L7, L8, L9, L10, L11]
