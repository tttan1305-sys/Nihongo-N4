# Ngữ pháp N3 theo chủ đề. Sinh assets/n3/grammar.json bằng: python3 tools/gen_level.py n3
#
# Mỗi mẫu: (mẫu câu, nghĩa, giải thích, [câu ví dụ…]).
# Câu ví dụ: (tiếng Nhật có furigana đầy đủ, nghĩa[, phân tích]).
# Phân tích: dòng "cụm | nghĩa", dòng "> bước chia/cấu trúc", dòng "! lưu ý"
# (chữ Hán viết trơn được tự thêm furigana, chữ nhiều cách đọc thì viết {漢字|かな}).

from n3_grammar_data2 import LESSONS_2

L1 = ("Thời điểm, thời gian", [
    ("Vる／Vている／Vない／Aい／Aな／Nの　うちに", "trong lúc, nhân lúc (còn…)",
     "Làm việc gì đó khi trạng thái hiện tại vẫn còn, vì sau đó sẽ khó làm. Thường đi với Vない (trước khi… thì), {若|わか}い, {元気|げんき}な, {暑|あつ}い.",
     [("{若|わか}いうちに、いろいろな{国|くに}へ{行|い}ってみたい。", "Nhân lúc còn trẻ, tôi muốn thử đi nhiều nước.",
       """{若|わか}いうちに | nhân lúc còn trẻ. Aい ＋ うちに
いろいろな国へ | đến nhiều nước
行ってみたい | muốn đi thử. Vて ＋ みる ＋ たい
! Ý ngầm: về già sẽ khó đi, nên phải đi bây giờ."""),
      ("{暗|くら}くならないうちに、{家|いえ}に{帰|かえ}りましょう。", "Hãy về nhà trước khi trời tối."),
      ("{話|はな}しているうちに、{二人|ふたり}は{仲良|なかよ}くなった。", "Trong lúc nói chuyện, hai người đã trở nên thân nhau.")]),
    ("Vている／Nの　{間|あいだ}（に）", "trong suốt (lúc)…, trong khoảng…",
     "{間|あいだ}: suốt khoảng thời gian đó, hành động kéo dài cả quãng. {間|あいだ}に: một việc xảy ra tại một điểm nào đó trong quãng thời gian.",
     [("{母|はは}が{寝|ね}ている{間|あいだ}に、{部屋|へや}を{掃除|そうじ}した。", "Trong lúc mẹ ngủ, tôi đã dọn phòng.",
       """母が寝ている{間|あいだ}に | trong lúc mẹ đang ngủ. Vている ＋ {間|あいだ}に
部屋を掃除した | đã dọn phòng. Việc xảy ra một lần trong quãng đó
! {間|あいだ} (không có に): việc kéo dài suốt quãng. Ví dụ: 夏休みの{間|あいだ}、ずっと国にいた."""),
      ("{夏休|なつやす}みの{間|あいだ}、ずっとアルバイトをしていた。", "Suốt kỳ nghỉ hè tôi đã làm thêm.")]),
    ("Vている／Nの　{最中|さいちゅう}に", "đúng lúc đang…",
     "Nhấn mạnh việc đang diễn ra ở cao điểm thì có chuyện bất ngờ (thường không mong muốn) xen vào.",
     [("{会議|かいぎ}の{最中|さいちゅう}に、{電話|でんわ}が{鳴|な}った。", "Đúng lúc đang họp thì điện thoại reo.",
       """会議の最中に | đúng lúc đang họp. Nの ＋ 最中に
電話が鳴った | điện thoại reo. 鳴る: kêu, reo
! Vế sau thường là sự việc bất ngờ, làm gián đoạn."""),
      ("{料理|りょうり}を{作|つく}っている{最中|さいちゅう}に、{停電|ていでん}した。", "Đang nấu ăn thì bị mất điện.")]),
    ("Vた　とたん（に）", "vừa mới… thì ngay lập tức",
     "Hai việc xảy ra gần như cùng lúc, việc sau thường bất ngờ, ngoài ý muốn. Vế sau không dùng ý chí của người nói.",
     [("{立|た}ち{上|あ}がったとたん、{頭|あたま}が{痛|いた}くなった。", "Vừa đứng dậy thì đầu đau.",
       """{立|た}ち{上|あ}がった | đã đứng dậy. Vた
とたん | ngay lúc đó
{頭|あたま}が{痛|いた}くなった | đầu trở nên đau. Aい → く ＋ なる
> {立|た}ち{上|あ}がる → {立|た}ち{上|あ}がった: nhóm I, る → った
! Không nói 家に帰ったとたん、シャワーを浴びよう (vế sau là ý chí)."""),
      ("ドアを{開|あ}けたとたん、{猫|ねこ}が{飛|と}び{出|だ}してきた。", "Vừa mở cửa thì con mèo lao ra.")]),
    ("Vる／Nの　たびに", "mỗi lần… là (lại)…",
     "Cứ mỗi khi làm A thì lại xảy ra B. Giống いつも nhưng nhấn mạnh tính lặp lại.",
     [("この{歌|うた}を{聞|き}くたびに、{国|くに}の{家族|かぞく}を{思|おも}い{出|だ}す。", "Mỗi lần nghe bài hát này, tôi lại nhớ đến gia đình ở quê.",
       """この歌を聞く | nghe bài hát này. Vる
たびに | mỗi lần
国の家族を | gia đình ở quê
{思|おも}い{出|だ}す | nhớ lại. 思う ＋ 出す
! Nの たびに: 旅行のたびに (mỗi lần đi du lịch)."""),
      ("{出張|しゅっちょう}のたびに、お{土産|みやげ}を{買|か}ってくる。", "Mỗi lần đi công tác, tôi lại mua quà về.")]),
    ("Vて　からでないと／からでなければ", "nếu chưa… thì không thể…",
     "Phải làm A trước thì mới làm được B. Vế sau mang nghĩa phủ định hoặc khó khăn.",
     [("{代金|だいきん}を{払|はら}ってからでないと、{商品|しょうひん}を{送|おく}れません。", "Nếu chưa thanh toán thì chúng tôi không thể gửi hàng.",
       """代金を払って | trả tiền hàng. Vて
からでないと | nếu chưa (làm xong) thì
商品を送れません | không thể gửi hàng. 送る → 送れる (thể khả năng)
> 払う → 払って: nhóm I, う → って"""),
      ("{実際|じっさい}に{見|み}てからでなければ、{決|き}められない。", "Nếu chưa xem tận mắt thì không quyết được.")]),
    ("Vる／Vている／Vた　ところに／ところへ／ところを", "đúng lúc (sắp, đang, vừa)… thì",
     "ところ là thời điểm. ところに／へ: có ai đến, việc gì xảy ra đúng lúc đó. ところを: bị ai thấy, giúp đúng lúc đó.",
     [("{出|で}かけようとしたところに、{友達|ともだち}が{来|き}た。", "Đúng lúc tôi định ra ngoài thì bạn đến.",
       """{出|で}かけようとした | đã định ra ngoài. Vよう ＋ とする
ところに | đúng lúc đó thì
{友達|ともだち}が{来|き}た | bạn đến
> 出かける → 出かけよう: nhóm II, bỏ る ＋ よう"""),
      ("たばこを{吸|す}っているところを{先生|せんせい}に{見|み}られた。", "Tôi bị thầy giáo bắt gặp đúng lúc đang hút thuốc.")]),
    ("Vた　かと{思|おも}ったら／と{思|おも}ったら", "vừa mới… thì đã…",
     "Diễn tả việc thay đổi rất nhanh, gây ngạc nhiên. Chỉ dùng cho người khác hoặc sự việc, không dùng cho bản thân.",
     [("{空|そら}が{暗|くら}くなったかと{思|おも}ったら、{雨|あめ}が{降|ふ}り{出|だ}した。", "Bầu trời vừa tối lại thì mưa đã bắt đầu rơi.",
       """空が暗くなった | trời tối lại. Aい → く ＋ なった
かと思ったら | vừa mới… thì
雨が{降|ふ}り{出|だ}した | mưa bắt đầu rơi. Vます ＋ 出す: bắt đầu (bất chợt)
! Không dùng cho hành động của chính mình."""),
      ("{子|こ}どもは{泣|な}いていたかと{思|おも}ったら、もう{笑|わら}っている。", "Đứa bé vừa khóc xong thì đã cười rồi.")]),
])

L2 = ("Nguyên nhân, lý do", [
    ("Thể thông thường／Nの　ため（に）", "vì, do (nguyên nhân)",
     "Văn trang trọng, hay gặp trong thông báo, tin tức. Aな → な ため, N → の ため.",
     [("{事故|じこ}のため、{電車|でんしゃ}が{遅|おく}れています。", "Do tai nạn nên tàu điện đang bị trễ.",
       """事故のため | do tai nạn. Nの ＋ ため
電車が遅れています | tàu đang bị trễ. 遅れる ＋ ている
! ため còn có nghĩa mục đích (để): 留学するために貯金する. Phân biệt bằng ngữ cảnh."""),
      ("{大雪|おおゆき}が{降|ふ}ったため、{学校|がっこう}が{休|やす}みになった。", "Vì tuyết rơi dày nên trường được nghỉ.")]),
    ("Thể thông thường／Nの　おかげで", "nhờ (có)…",
     "Nguyên nhân dẫn đến kết quả tốt, kèm lòng biết ơn. Kết quả xấu thì dùng せいで.",
     [("{先生|せんせい}のおかげで、{試験|しけん}に{合格|ごうかく}できました。", "Nhờ thầy mà em đã đỗ kỳ thi.",
       """先生のおかげで | nhờ thầy. Nの ＋ おかげで
試験に合格できました | đã có thể đỗ kỳ thi. 合格する → 合格できる
! Mỉa mai cũng dùng được: あなたのおかげで遅刻したよ (tại cậu đấy)."""),
      ("{薬|くすり}を{飲|の}んだおかげで、{熱|ねつ}が{下|さ}がった。", "Nhờ uống thuốc nên đã hạ sốt.")]),
    ("Thể thông thường／Nの　せいで／せいだ", "tại, do (lỗi của)…",
     "Nguyên nhân gây ra kết quả xấu, mang ý trách móc. せいか: có lẽ tại… (không chắc chắn).",
     [("{寝坊|ねぼう}したせいで、{会議|かいぎ}に{遅|おく}れた。", "Tại ngủ quên nên tôi bị trễ họp.",
       """寝坊した | đã ngủ quên. 寝坊する (nhóm III) → した
せいで | tại, do (kết quả xấu)
会議に遅れた | trễ họp. 遅れる: trễ
! Kết quả tốt thì dùng おかげで, không dùng せいで."""),
      ("{年|とし}のせいか、{最近|さいきん}{疲|つか}れやすい。", "Có lẽ tại tuổi tác mà gần đây tôi dễ mệt.")]),
    ("Thể thông thường　ものだから／もので", "vì (lý do để thanh minh)",
     "Nêu lý do để giải thích, xin lỗi một cách nhẹ nhàng. Văn nói: もんだから. Vế sau không dùng mệnh lệnh, nhờ vả.",
     [("{道|みち}が{込|こ}んでいたものですから、{遅|おく}れてしまいました。", "Vì đường đông quá nên tôi đã đến muộn.",
       """道が込んでいた | đường đã đông. 込む ＋ ていた
ものですから | vì (thanh minh). Lịch sự của ものだから
遅れてしまいました | lỡ đến muộn. Vて ＋ しまう: lỡ, tiếc
! Không nói: 時間がないものだから、急いでください."""),
      ("{初|はじ}めてなもので、よく{分|わ}かりません。", "Vì là lần đầu nên tôi không rõ lắm.")]),
    ("Thể thông thường　のだから", "vì (rõ ràng) là… nên đương nhiên…",
     "Nêu một sự thật cả hai đều biết làm lý do, vế sau là đánh giá, yêu cầu, khuyên nhủ của người nói.",
     [("もう{大人|おとな}なのだから、{自分|じぶん}のことは{自分|じぶん}でしなさい。", "Đã là người lớn rồi thì việc của mình tự làm đi.",
       """もう大人なのだから | vì đã là người lớn rồi. N ＋ な ＋ のだから
自分のことは | việc của bản thân
自分でしなさい | hãy tự làm. Vます ＋ なさい: mệnh lệnh nhẹ
! Aな/N ＋ な ＋ のだから."""),
      ("{約束|やくそく}したのだから、ちゃんと{守|まも}ってください。", "Đã hứa rồi thì hãy giữ lời nhé.")]),
    ("Thể thông thường　わけだ", "thảo nào, hèn chi; tức là…",
     "Kết luận hợp lý rút ra từ thông tin đã biết. Hay dùng với どうりで (thảo nào).",
     [("{毎日|まいにち}{練習|れんしゅう}しているのか。どうりで{上手|じょうず}なわけだ。", "Ngày nào cũng luyện tập à. Thảo nào giỏi thế.",
       """毎日練習しているのか | ngày nào cũng luyện tập à
どうりで | thảo nào
上手なわけだ | giỏi là phải. Aな ＋ な ＋ わけだ
! わけだ là kết luận tự nhiên; khác わけではない (không hẳn là)."""),
      ("{時差|じさ}が2{時間|じかん}あるから、{日本|にほん}は{今|いま}{夜|よる}の9{時|じ}というわけだ。", "Lệch múi giờ 2 tiếng, tức là ở Nhật bây giờ là 9 giờ tối.")]),
])

L3 = ("Mục đích, thay đổi, quyết định", [
    ("Vる／Vない　ように", "để (có thể)…, để không…",
     "Mục đích với động từ không ý chí (thể khả năng, わかる, 見える…) hoặc thể phủ định. Động từ ý chí thì dùng ために.",
     [("{後|うし}ろの{人|ひと}にも{聞|き}こえるように、{大|おお}きい{声|こえ}で{話|はな}してください。", "Hãy nói to để người phía sau cũng nghe được.",
       """{後|うし}ろの{人|ひと}にも | cả người phía sau
{聞|き}こえるように | để nghe được. 聞こえる: nghe thấy (không ý chí)
大きい声で | bằng giọng to
話してください | hãy nói
! Vる (ý chí) ＋ ために: 日本で働くために日本語を勉強する."""),
      ("{忘|わす}れないように、メモしておきます。", "Tôi ghi chú lại để không quên.")]),
    ("Vる／Vない　ようにする", "cố gắng (để)…, cố gắng không…",
     "Nỗ lực duy trì một thói quen hoặc chú ý làm (không làm) việc gì. ようにしている: đang cố gắng thành thói quen.",
     [("{健康|けんこう}のために、{毎日|まいにち}{野菜|やさい}を{食|た}べるようにしています。", "Vì sức khỏe, tôi cố gắng ngày nào cũng ăn rau.",
       """健康のために | vì sức khỏe. Nの ＋ ために
毎日野菜を食べる | ngày nào cũng ăn rau
ようにしています | đang cố gắng (thành thói quen)
! ようにしてください: nhờ người khác chú ý: 遅れないようにしてください."""),
      ("{夜|よる}は{甘|あま}いものを{食|た}べないようにしている。", "Buổi tối tôi cố gắng không ăn đồ ngọt.")]),
    ("Vる／Vない　ようになる", "trở nên (có thể)…, dần dần…",
     "Sự thay đổi năng lực hoặc thói quen theo thời gian. Phủ định: Vなく なる.",
     [("{日本|にほん}に{来|き}て、{納豆|なっとう}が{食|た}べられるようになった。", "Từ khi đến Nhật, tôi đã ăn được natto.",
       """日本に{来|き}て | đến Nhật rồi. Vて: trình tự
納豆が | natto. が đi với thể khả năng
食べられるようになった | đã trở nên ăn được
> 食べる → 食べられる: nhóm II, thể khả năng thêm られる"""),
      ("{子|こ}どもが{生|う}まれてから、{早|はや}く{起|お}きるようになった。", "Từ khi có con, tôi đã dậy sớm hơn.")]),
    ("Vる／Vない　ことにする", "quyết định (làm, không làm)…",
     "Quyết định do chính mình đưa ra. ことにしている: việc mình tự đặt ra thành quy tắc, thói quen.",
     [("{来年|らいねん}、{日本|にほん}の{大学院|だいがくいん}に{進学|しんがく}することにしました。", "Tôi đã quyết định năm sau học lên cao học ở Nhật.",
       """来年 | năm sau
日本の大学院に | lên cao học ở Nhật
進学することにしました | đã quyết định học lên. Vる ＋ ことにする
! Quyết định của người khác hoặc tổ chức: ことになる."""),
      ("{毎朝|まいあさ}30{分|ぷん}{歩|ある}くことにしている。", "Tôi đặt cho mình thói quen mỗi sáng đi bộ 30 phút.")]),
    ("Vる／Vない　ことになる／ことになっている", "được quyết định là…; theo quy định là…",
     "ことになる: việc được quyết định không phải do mình (công ty, hoàn cảnh). ことになっている: quy định, luật lệ, lịch đã định.",
     [("{来月|らいげつ}から{大阪|おおさか}{支社|ししゃ}で{働|はたら}くことになりました。", "Từ tháng sau tôi sẽ làm việc ở chi nhánh Osaka (theo quyết định của công ty).",
       """来月から | từ tháng sau
大阪支社で | ở chi nhánh Osaka
働くことになりました | đã được quyết định là sẽ làm việc
! Dùng ことになる để nói khiêm tốn cả khi chính mình quyết định, nghe nhẹ nhàng hơn."""),
      ("この{会社|かいしゃ}では、{遅刻|ちこく}したら{上司|じょうし}に{連絡|れんらく}することになっている。", "Ở công ty này, quy định là nếu đến muộn thì phải liên lạc với cấp trên.")]),
    ("Vよう　とする", "định…, sắp…, cố…",
     "Ngay trước khi một hành động bắt đầu, hoặc nỗ lực làm điều gì. Vようとしない: không chịu làm.",
     [("{家|いえ}を{出|で}ようとした{時|とき}、{雨|あめ}が{降|ふ}ってきた。", "Đúng lúc tôi định ra khỏi nhà thì trời đổ mưa.",
       """家を出ようとした{時|とき} | lúc định ra khỏi nhà
雨が降ってきた | trời đổ mưa. Vて ＋ くる: bắt đầu
> 出る → 出よう: nhóm II, bỏ る ＋ よう"""),
      ("{何度|なんど}{言|い}っても、{弟|おとうと}は{勉強|べんきょう}しようとしない。", "Nói bao nhiêu lần, em trai tôi cũng không chịu học.")]),
])

L4 = ("Điều kiện, giả định", [
    ("Thể thông thường　としたら／とすれば", "giả sử…, nếu cho là…",
     "Giả định một tình huống (có thể không có thật) rồi suy luận. Hay đi với もし.",
     [("もし{宝|たから}くじが{当|あ}たったとしたら、{何|なに}をしますか。", "Nếu giả sử trúng xổ số, bạn sẽ làm gì?",
       """もし | nếu
宝くじが当たった | trúng xổ số. 当たる ＋ た
としたら | giả sử
何をしますか | sẽ làm gì
! Vế sau là suy luận, câu hỏi, ý muốn của người nói."""),
      ("{駅|えき}から{歩|ある}いて30{分|ぷん}かかるとすれば、バスのほうがいい。", "Nếu đi bộ từ ga mất 30 phút thì đi xe buýt tốt hơn.")]),
    ("Vる／Vない／Vた／Nの　{場合|ばあい}（は）", "trong trường hợp…",
     "Dùng trong hướng dẫn, quy định, thông báo. Không dùng cho việc chắc chắn xảy ra.",
     [("{火事|かじ}の{場合|ばあい}は、エレベーターを{使|つか}わないでください。", "Trong trường hợp hỏa hoạn, xin đừng dùng thang máy.",
       """火事の場合は | trong trường hợp cháy. Nの ＋ 場合
エレベーターを使わないでください | xin đừng dùng thang máy. Vない ＋ でください
! Không nói 夜になった場合 (việc chắc chắn xảy ra), dùng 夜になったら."""),
      ("{予定|よてい}が{変|か}わった{場合|ばあい}は、すぐに{連絡|れんらく}します。", "Trường hợp lịch thay đổi, tôi sẽ liên lạc ngay.")]),
    ("Nさえ　Vば／Aければ", "chỉ cần… là…",
     "Chỉ một điều kiện duy nhất đó là đủ để có kết quả. Vます ＋ さえ すれば cũng dùng.",
     [("この{薬|くすり}さえ{飲|の}めば、すぐ{治|なお}りますよ。", "Chỉ cần uống thuốc này là khỏi ngay thôi.",
       """この薬さえ | chỉ thuốc này thôi. N ＋ さえ
飲めば | nếu uống. Thể ば
すぐ治りますよ | sẽ khỏi ngay
> 飲む → 飲めば: nhóm I, む → め ＋ ば"""),
      ("{時間|じかん}さえあれば、もっと{旅行|りょこう}したい。", "Chỉ cần có thời gian là tôi muốn đi du lịch nhiều hơn.")]),
    ("Vば　よかった／Vなければ　よかった", "giá mà… thì tốt (hối tiếc)",
     "Tiếc nuối về việc đã (không) làm trong quá khứ. Văn nói: のに ở cuối để nhấn mạnh.",
     [("もっと{早|はや}く{家|いえ}を{出|で}ればよかった。", "Giá mà tôi ra khỏi nhà sớm hơn.",
       """もっと早く | sớm hơn
家を出れば | nếu ra khỏi nhà. Thể ば
よかった | thì đã tốt. Ý tiếc nuối
> 出る → 出れば: nhóm II, bỏ る ＋ れば"""),
      ("あんなことを{言|い}わなければよかった。", "Giá mà tôi đã không nói câu đó.")]),
    ("Vば　Vる　ほど／Aければ　Aい　ほど", "càng… càng…",
     "Mức độ của vế trước tăng thì vế sau cũng tăng theo. Lặp lại cùng một từ: Vば ＋ Vる ＋ ほど.",
     [("{日本語|にほんご}は{勉強|べんきょう}すればするほど{面白|おもしろ}くなる。", "Tiếng Nhật càng học càng thấy thú vị.",
       """日本語は | tiếng Nhật thì
勉強すれば | nếu học
するほど | càng (học)
面白くなる | trở nên thú vị
> する → すれば: nhóm III"""),
      ("{部屋|へや}は{広|ひろ}ければ{広|ひろ}いほどいい。", "Phòng càng rộng càng tốt.")]),
    ("Vない　と／なくちゃ／なきゃ", "phải… (văn nói)",
     "Dạng rút gọn của なければならない trong hội thoại thân mật.",
     [("もう{行|い}かなくちゃ。", "Tôi phải đi rồi.",
       """もう | đã, rồi
{行|い}かなくちゃ | phải đi. Rút gọn của 行かなくては(ならない)
> 行く → 行かない → 行かなくちゃ"""),
      ("{明日|あした}{試験|しけん}だから、{勉強|べんきょう}しないと。", "Mai thi rồi nên phải học thôi.")]),
])

LESSONS = [L1, L2, L3, L4] + LESSONS_2
