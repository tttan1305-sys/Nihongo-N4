# Ngữ pháp N3, phần 2 (bài 5–12). Cách viết: xem tools/n3_grammar_data.py

L5 = ("Đối lập, nhượng bộ", [
    ("Thể thông thường　のに", "vậy mà, thế mà (bất mãn, tiếc)",
     "Kết quả trái với mong đợi, kèm cảm xúc bất mãn hoặc tiếc nuối. Aな/N ＋ な ＋ のに.",
     [("{一生懸命|いっしょうけんめい}{勉強|べんきょう}したのに、{試験|しけん}に{落|お}ちてしまった。", "Đã học hết sức vậy mà vẫn trượt.",
       """一生懸命勉強した | đã học hết sức
のに | vậy mà
試験に落ちてしまった | lỡ trượt kỳ thi. 落ちる ＋ てしまう
! Vế sau không dùng mệnh lệnh, ý chí. Khác けど (chỉ nối trung tính)."""),
      ("{日曜日|にちようび}なのに、{会社|かいしゃ}へ{行|い}かなければならない。", "Chủ nhật mà vẫn phải đi làm.")]),
    ("Thể thông thường／Nの　くせに", "vậy mà, đã… còn (chê trách)",
     "Chê trách, coi thường người khác. Chủ ngữ hai vế là một người. Không dùng cho bản thân.",
     [("{彼|かれ}は{知|し}っているくせに、{教|おし}えてくれない。", "Anh ta biết vậy mà không chịu chỉ cho tôi.",
       """{彼|かれ}は | anh ta
{知|し}っているくせに | biết rõ vậy mà. Vている ＋ くせに
{教|おし}えてくれない | không chỉ cho (tôi)
! Ý chê mạnh hơn のに."""),
      ("{子|こ}どものくせに、{生意気|なまいき}なことを{言|い}うな。", "Trẻ con mà nói giọng hỗn láo thế.")]),
    ("Thể thông thường／N　にしては", "so với… thì (khác dự đoán)",
     "Đánh giá thực tế khác với điều thường thấy ở N. Thường là khen hoặc ngạc nhiên.",
     [("{初|はじ}めて{作|つく}ったにしては、よくできている。", "So với lần đầu làm thì như vậy là tốt lắm.",
       """初めて作った | lần đầu làm
にしては | so với… thì
よくできている | làm tốt
! Khác わりに: にしては đi với tiêu chuẩn cụ thể (lần đầu, người nước ngoài, giá này…)."""),
      ("{彼|かれ}は{外国人|がいこくじん}にしては{漢字|かんじ}をよく{知|し}っている。", "So với người nước ngoài, anh ấy biết nhiều chữ Hán.")]),
    ("Thể thông thường／Nの　わりに（は）", "so với… thì (không tương xứng)",
     "Kết quả không tương xứng với mức độ của A. Đi được với tính từ chỉ mức độ: 値段のわりに, {年|とし}のわりに.",
     [("この{店|みせ}は{値段|ねだん}のわりにおいしくない。", "Quán này so với giá thì không ngon.",
       """この店は | quán này
値段のわりに | so với giá cả. Nの ＋ わりに
おいしくない | không ngon
! Giá cao mà không ngon: kết quả không xứng."""),
      ("{彼女|かのじょ}はよく{食|た}べるわりに{太|ふと}らない。", "Cô ấy ăn nhiều vậy mà không béo.")]),
    ("たとえ　Vて／Aくて／Nで　も", "cho dù… cũng…",
     "Nhấn mạnh giả định: dù điều kiện có thế nào thì kết quả vẫn không đổi.",
     [("たとえ{反対|はんたい}されても、{私|わたし}は{留学|りゅうがく}します。", "Cho dù bị phản đối, tôi vẫn đi du học.",
       """たとえ | cho dù
反対されても | dù bị phản đối. 反対する → される (bị động) ＋ ても
私は留学します | tôi sẽ đi du học
> 反対する → 反対される: nhóm III, bị động là される"""),
      ("たとえ{雨|あめ}でも、{試合|しあい}は{行|おこな}われます。", "Cho dù mưa, trận đấu vẫn được tổ chức.")]),
    ("Vます／Aい／Aな／N　ながら（も）", "tuy… nhưng…",
     "Hai trạng thái trái ngược cùng tồn tại. Hay gặp: 残念ながら, 狭いながらも, 知っていながら.",
     [("この{家|いえ}は{狭|せま}いながらも、{住|す}みやすい。", "Ngôi nhà này tuy chật nhưng dễ sống.",
       """この家は | ngôi nhà này
{狭|せま}いながらも | tuy chật nhưng. Aい ＋ ながらも
{住|す}みやすい | dễ sống. Vます ＋ やすい
! Khác ながら (vừa… vừa): ở đây là đối lập."""),
      ("{残念|ざんねん}ながら、{今回|こんかい}は{参加|さんか}できません。", "Rất tiếc, lần này tôi không thể tham gia.")]),
    ("Thể thông thường／N　{一方|いっぽう}（で）", "mặt khác, trong khi đó",
     "So sánh hai mặt, hai sự việc tương phản. Aな → な／である, N → である.",
     [("{都会|とかい}は{便利|べんり}な{一方|いっぽう}で、{物価|ぶっか}が{高|たか}い。", "Thành phố tiện lợi, nhưng mặt khác giá cả lại đắt.",
       """都会は | thành phố
便利な一方で | tiện lợi, mặt khác. Aな ＋ な ＋ 一方で
物価が高い | giá cả đắt"""),
      ("{兄|あに}は{明|あか}るい{一方|いっぽう}、{弟|おとうと}はおとなしい。", "Người anh thì vui vẻ, trong khi người em lại trầm tính.")]),
    ("Thể thông thường　{反面|はんめん}", "ngược lại, mặt trái là",
     "Cùng một sự vật có hai mặt trái ngược nhau (tốt và xấu).",
     [("インターネットは{便利|べんり}な{反面|はんめん}、{危険|きけん}もある。", "Internet tiện lợi nhưng mặt khác cũng có nguy hiểm.",
       """インターネットは | Internet
便利な反面 | tiện lợi, mặt trái là. Aな ＋ な ＋ 反面
危険もある | cũng có nguy hiểm
! 反面 nói hai mặt của cùng một thứ; 一方 dùng được cho hai thứ khác nhau."""),
      ("この{仕事|しごと}は{給料|きゅうりょう}がいい{反面|はんめん}、{休|やす}みが{少|すく}ない。", "Công việc này lương tốt nhưng ngược lại ít ngày nghỉ.")]),
])

L6 = ("Suy đoán, phán đoán", [
    ("Thể thông thường　らしい", "nghe nói, hình như (có căn cứ bên ngoài)",
     "Suy đoán dựa trên thông tin nghe được hoặc nhìn thấy. Aな/N ＋ らしい (bỏ だ).",
     [("{天気予報|てんきよほう}によると、{明日|あした}は{雪|ゆき}らしい。", "Theo dự báo thời tiết, hình như mai có tuyết.",
       """天気予報によると | theo dự báo thời tiết
明日は雪らしい | hình như mai có tuyết. N ＋ らしい
! N ＋ らしい còn có nghĩa "đúng chất": 男らしい (ra dáng đàn ông)."""),
      ("{田中|たなか}さんは{会社|かいしゃ}を{辞|や}めるらしいよ。", "Nghe nói anh Tanaka sắp nghỉ việc đấy.")]),
    ("Thể thông thường　ようだ／みたいだ", "có vẻ như, hình như",
     "Suy đoán dựa trên cảm nhận, quan sát của chính mình. みたいだ là văn nói. Aな ＋ な ようだ, N ＋ の ようだ.",
     [("{誰|だれ}か{来|き}たようだ。", "Hình như có ai đến.",
       """{誰|だれ}か | ai đó
{来|き}た | đã đến. {来|く}る → {来|き}た
ようだ | có vẻ như (cảm nhận)
! N ＋ みたい (không có の): {夢|ゆめ}みたい."""),
      ("この{部屋|へや}、{誰|だれ}もいないみたいだね。", "Phòng này hình như không có ai nhỉ.")]),
    ("Vます／Aい／N　っぽい", "có vẻ…, hay…",
     "Có tính chất giống, hoặc có khuynh hướng. Văn nói. 子どもっぽい, 忘れっぽい, 熱っぽい.",
     [("{最近|さいきん}、{忘|わす}れっぽくなった。", "Gần đây tôi trở nên hay quên.",
       """最近 | gần đây
{忘|わす}れっぽく | hay quên. Vます ＋ っぽい → っぽく
なった | đã trở nên
> 忘れます → 忘れ ＋ っぽい"""),
      ("{彼|かれ}の{話|はな}し{方|かた}は{子|こ}どもっぽい。", "Cách nói chuyện của anh ấy trẻ con.")]),
    ("Thể thông thường　はずだ／はずがない", "chắc chắn là…／không thể nào…",
     "はずだ: suy luận chắc chắn dựa trên căn cứ. はずがない: khẳng định điều đó không thể xảy ra. Aな ＋ な, N ＋ の.",
     [("{荷物|にもつ}は{昨日|きのう}{送|おく}ったから、{今日|きょう}{着|つ}くはずだ。", "Hàng đã gửi hôm qua nên chắc chắn hôm nay sẽ đến.",
       """荷物は昨日送った | hôm qua đã gửi hàng
から | vì
今日着くはずだ | chắc chắn hôm nay đến. Vる ＋ はずだ
! はずだった: lẽ ra đã (nhưng thực tế khác)."""),
      ("あんなに{練習|れんしゅう}したのだから、{負|ま}けるはずがない。", "Đã luyện tập đến vậy thì không thể nào thua.")]),
    ("Thể thông thường／N　に{違|ちが}いない", "chắc chắn là, nhất định là",
     "Người nói tin chắc dựa trên trực giác hoặc căn cứ. Mạnh hơn だろう, văn viết.",
     [("{電気|でんき}が{消|き}えている。{彼|かれ}はもう{寝|ね}たに{違|ちが}いない。", "Đèn đã tắt. Chắc chắn anh ấy đã ngủ rồi.",
       """電気が消えている | đèn đã tắt. 消える ＋ ている
彼はもう寝た | anh ấy đã ngủ rồi
に違いない | chắc chắn là
! Aな/N ＋ に違いない (không có だ): 本当に違いない."""),
      ("あの{店|みせ}はいつも{混|こ}んでいるから、おいしいに{違|ちが}いない。", "Quán đó lúc nào cũng đông nên chắc chắn là ngon.")]),
    ("Vる／Nの　おそれがある", "có nguy cơ, e là…",
     "Khả năng xảy ra điều xấu. Văn trang trọng, dùng trong tin tức, dự báo.",
     [("{台風|たいふう}が{近|ちか}づいており、{大雨|おおあめ}のおそれがあります。", "Bão đang đến gần, có nguy cơ mưa lớn.",
       """台風が近づいており | bão đang tiến lại gần. ており = ていて (văn viết)
大雨のおそれがあります | có nguy cơ mưa lớn. Nの ＋ おそれがある
! Chỉ dùng cho việc xấu."""),
      ("この{薬|くすり}は{眠|ねむ}くなるおそれがあるので、{運転|うんてん}しないでください。", "Thuốc này có thể gây buồn ngủ nên đừng lái xe.")]),
    ("Thể thông thường　わけがない／わけではない", "không thể nào…／không hẳn là…",
     "わけがない: phủ định mạnh khả năng (≈ はずがない). わけではない: phủ định một phần, không hoàn toàn như vậy.",
     [("{毎日|まいにち}{遊|あそ}んでいて、{合格|ごうかく}できるわけがない。", "Ngày nào cũng chơi thì không thể nào đỗ được.",
       """毎日遊んでいて | ngày nào cũng chơi
合格できる | có thể đỗ
わけがない | không thể nào
! わけではない: 嫌いなわけではない (không phải là ghét)."""),
      ("{肉|にく}が{嫌|きら}いなわけではないが、あまり{食|た}べない。", "Không phải là tôi ghét thịt, nhưng tôi không ăn nhiều.")]),
    ("Vる／Vない　わけにはいかない", "không thể (vì lý do đạo lý, hoàn cảnh)",
     "Về lý thì làm được nhưng vì trách nhiệm, đạo lý nên không thể làm. Vない ＋ わけにはいかない: buộc phải làm.",
     [("{明日|あした}は{大事|だいじ}な{会議|かいぎ}があるから、{休|やす}むわけにはいかない。", "Mai có cuộc họp quan trọng nên tôi không thể nghỉ được.",
       """明日は大事な会議がある | mai có cuộc họp quan trọng
から | vì
休むわけにはいかない | không thể nghỉ (vì trách nhiệm)
! Khác 休めない: わけにはいかない nhấn mạnh lý do xã hội, đạo lý."""),
      ("{先輩|せんぱい}に{誘|さそ}われたら、{行|い}かないわけにはいかない。", "Được đàn anh rủ thì không thể không đi.")]),
])

L7 = ("Truyền đạt, trích dẫn", [
    ("Thể thông thường　そうだ", "nghe nói là…",
     "Truyền đạt lại thông tin nghe được. Nguồn tin: 〜によると／〜の{話|はなし}では. Khác そうだ (trông có vẻ) đi với Vます/Aい bỏ い.",
     [("ニュースによると、{来週|らいしゅう}ガソリンが{値上|ねあ}がりするそうです。", "Theo tin tức, nghe nói tuần sau giá xăng sẽ tăng.",
       """ニュースによると | theo tin tức
来週 | tuần sau
ガソリンが値上がりする | xăng tăng giá
そうです | nghe nói
! 雨が{降|ふ}りそうだ (trông như sắp mưa) khác 雨が{降|ふ}るそうだ (nghe nói sẽ mưa)."""),
      ("{山田|やまだ}さんは{来月|らいげつ}{結婚|けっこん}するそうだ。", "Nghe nói anh Yamada tháng sau cưới.")]),
    ("Thể thông thường　って", "nghe nói; (tên) là…, (cái) gọi là… (văn nói)",
     "Văn nói của と言っていた／そうだ／という. Cuối câu: truyền đạt. Sau danh từ: nêu chủ đề.",
     [("{田中|たなか}さん、{今日|きょう}は{来|こ}られないって。", "Anh Tanaka nói hôm nay không đến được đấy.",
       """田中さん | anh Tanaka
今日は | hôm nay
{来|こ}られない | không đến được. {来|く}る → {来|こ}られる (khả năng) → phủ định
って | (anh ấy) nói là"""),
      ("「ラーメン{二郎|じろう}」って{知|し}ってる？", "Cậu biết quán gọi là 'Ramen Jiro' không?")]),
    ("N　という／というのは", "(cái) gọi là…; …nghĩa là…",
     "という: giới thiệu tên gọi. というのは〜ことだ: định nghĩa, giải thích ý nghĩa.",
     [("「{積読|つんどく}」というのは、{本|ほん}を{買|か}っても{読|よ}まずに{積|つ}んでおくことです。", "'Tsundoku' nghĩa là mua sách rồi chất đống mà không đọc.",
       """「{積読|つんどく}」というのは | cái gọi là tsundoku thì
本を買っても | dù mua sách
読まずに | mà không đọc. Vない bỏ ない ＋ ずに
積んでおくことです | là việc chất đống để đó
> 読む → 読まない → 読まずに"""),
      ("さくら{商事|しょうじ}という{会社|かいしゃ}で{働|はたら}いています。", "Tôi làm ở một công ty tên là Sakura Shoji.")]),
    ("Thể thông thường　ということだ", "nghe nói (truyền đạt); tức là…",
     "Truyền đạt thông tin một cách trang trọng (≈ そうだ). Hoặc rút ra kết luận: tức là.",
     [("{部長|ぶちょう}は{今日|きょう}{午後|ごご}から{出社|しゅっしゃ}するということです。", "Được biết trưởng phòng sẽ đến công ty từ chiều nay.",
       """部長は | trưởng phòng
今日午後から | từ chiều nay
出社する | đến công ty
ということです | được biết là (truyền đạt trang trọng)"""),
      ("{返事|へんじ}がないということは、{反対|はんたい}ということですね。", "Không trả lời tức là phản đối nhỉ.")]),
    ("N　によると／によれば", "theo (nguồn tin)…",
     "Nêu nguồn thông tin. Cuối câu thường là そうだ／らしい／ということだ.",
     [("{医者|いしゃ}によると、{手術|しゅじゅつ}は{必要|ひつよう}ないそうだ。", "Theo bác sĩ thì không cần phẫu thuật.",
       """医者によると | theo bác sĩ
手術は | phẫu thuật thì
必要ない | không cần
そうだ | nghe nói"""),
      ("{調査|ちょうさ}によれば、{若者|わかもの}の{読書時間|どくしょじかん}が{減|へ}っているらしい。", "Theo khảo sát, thời gian đọc sách của giới trẻ hình như đang giảm.")]),
    ("Vる／Vない　ように　{言|い}う／{頼|たの}む／{注意|ちゅうい}する", "bảo (nhờ, nhắc) ai làm / đừng làm…",
     "Câu gián tiếp truyền đạt yêu cầu, mệnh lệnh của người khác.",
     [("{先生|せんせい}に{遅刻|ちこく}しないように{注意|ちゅうい}されました。", "Tôi bị thầy nhắc là đừng đến muộn.",
       """先生に | bởi thầy
遅刻しないように | để không đến muộn. Vない ＋ ように
注意されました | đã bị nhắc nhở. 注意する → される (bị động)"""),
      ("{母|はは}に{部屋|へや}を{片付|かたづ}けるように{言|い}われた。", "Tôi bị mẹ bảo dọn phòng.")]),
])

L8 = ("Kính ngữ, nhờ vả", [
    ("お　Vます　になる／ご　N　になる", "(tôn kính ngữ) ngài làm…",
     "Nâng cao hành động của người trên. Động từ gốc Hán dùng ご: ご{利用|りよう}になる, ご覧になる (xem).",
     [("{社長|しゃちょう}はもうお{帰|かえ}りになりました。", "Giám đốc đã về rồi ạ.",
       """社長は | giám đốc
もう | đã
お{帰|かえ}りになりました | (ngài) đã về. お ＋ Vます ＋ になる
> 帰ります → 帰り → お帰りになる
! Không dùng cho hành động của bản thân."""),
      ("この{資料|しりょう}をご{覧|らん}になりましたか。", "Ngài đã xem tài liệu này chưa ạ?")]),
    ("V（ら）れる（tôn kính）", "(tôn kính ngữ nhẹ) ngài làm…",
     "Dùng dạng bị động để tôn kính, mức độ nhẹ hơn お〜になる. Hay dùng trong công ty.",
     [("{部長|ぶちょう}は{何時|なんじ}に{来|こ}られますか。", "Trưởng phòng sẽ đến lúc mấy giờ ạ?",
       """部長は | trưởng phòng
何時に | lúc mấy giờ
{来|こ}られますか | (ngài) sẽ đến. {来|く}る → {来|こ}られる
! Cùng dạng với bị động và thể khả năng, phân biệt theo ngữ cảnh."""),
      ("{先生|せんせい}は{毎朝|まいあさ}{新聞|しんぶん}を{読|よ}まれます。", "Thầy mỗi sáng đều đọc báo.")]),
    ("お　Vます　する／ご　N　する", "(khiêm nhường ngữ) tôi xin làm…",
     "Hạ thấp hành động của mình khi làm việc gì có liên quan đến người trên. Lịch sự hơn: お〜いたします.",
     [("{重|おも}そうですね。お{持|も}ちしましょうか。", "Trông nặng quá. Để tôi xách giúp nhé.",
       """重そうですね | trông nặng nhỉ. Aい bỏ い ＋ そう
お{持|も}ちしましょうか | để tôi xách giúp nhé. お ＋ Vます ＋ する
> 持ちます → 持ち → お持ちする"""),
      ("{後|のち}ほど、ご{連絡|れんらく}いたします。", "Lát nữa tôi xin liên lạc lại.")]),
    ("Vさせて　いただく", "xin phép được (làm)…",
     "Xin phép một cách rất lịch sự, hoặc thông báo việc mình làm một cách khiêm tốn. Thể sai khiến ＋ ていただく.",
     [("{体調|たいちょう}が{悪|わる}いので、{今日|きょう}は{早退|そうたい}させていただけませんか。", "Vì không được khỏe, hôm nay cho phép tôi về sớm được không ạ?",
       """体調が悪いので | vì sức khỏe không tốt
今日は | hôm nay
早退させて | cho phép tôi về sớm. 早退する → させる (sai khiến)
いただけませんか | có thể cho tôi… được không ạ
> 早退する → 早退させる → 早退させていただく"""),
      ("それでは、{発表|はっぴょう}を{始|はじ}めさせていただきます。", "Vậy, tôi xin phép được bắt đầu phần thuyết trình.")]),
    ("Vて　いただけませんか／もらえませんか", "có thể (làm giúp) cho tôi… được không",
     "Nhờ vả lịch sự. いただけませんか lịch sự hơn もらえませんか, dùng với người trên.",
     [("すみません、もう{少|すこ}しゆっくり{話|はな}していただけませんか。", "Xin lỗi, anh có thể nói chậm hơn một chút được không ạ?",
       """すみません | xin lỗi
もう少しゆっくり | chậm hơn một chút
話して | nói. Vて
いただけませんか | có thể làm giúp tôi được không ạ"""),
      ("この{漢字|かんじ}の{読|よ}み{方|かた}を{教|おし}えてもらえませんか。", "Bạn chỉ giúp mình cách đọc chữ Hán này được không?")]),
    ("Vて　ほしい／Nが　ほしい", "muốn (người khác) làm…",
     "Mong muốn người khác làm gì cho mình. Người được mong muốn đi với に. Phủ định: Vないでほしい.",
     [("{子|こ}どもには{自由|じゆう}に{生|い}きてほしい。", "Tôi muốn con được sống tự do.",
       """子どもには | đối với con
自由に | một cách tự do
{生|い}きてほしい | muốn (con) sống. Vて ＋ ほしい
! Với người trên, dùng 〜ていただきたい cho lịch sự."""),
      ("この{話|はなし}は{誰|だれ}にも{言|い}わないでほしい。", "Tôi mong bạn đừng nói chuyện này với ai.")]),
])

L9 = ("Mức độ, giới hạn, nhấn mạnh", [
    ("Vる／Aい／N　ほど／くらい（ぐらい）", "đến mức…, khoảng…",
     "Diễn tả mức độ bằng ví dụ cụ thể. ほど trang trọng hơn くらい. くらい còn dùng cho mức tối thiểu: {挨拶|あいさつ}くらいしなさい.",
     [("{足|あし}が{痛|いた}くて、{歩|ある}けないほどだ。", "Chân đau đến mức không đi được.",
       """足が痛くて | chân đau, nên. Aい → くて
歩けない | không đi được. 歩く → 歩ける (khả năng) → phủ định
ほどだ | đến mức"""),
      ("{泣|な}きたいくらい{嬉|うれ}しかった。", "Tôi vui đến mức muốn khóc.")]),
    ("N　ほど〜ない", "không… bằng N",
     "So sánh: A không bằng N. N ほど ＋ phủ định.",
     [("{今年|ことし}の{夏|なつ}は{去年|きょねん}ほど{暑|あつ}くない。", "Mùa hè năm nay không nóng bằng năm ngoái.",
       """今年の夏は | mùa hè năm nay
去年ほど | bằng năm ngoái
暑くない | không nóng
! N ほど 〜はない: không có gì… bằng N: 家族ほど大切なものはない."""),
      ("{健康|けんこう}ほど{大切|たいせつ}なものはない。", "Không có gì quý bằng sức khỏe.")]),
    ("Vて　ばかりいる／N　ばかり", "toàn là…, chỉ toàn…",
     "Lặp đi lặp lại một việc, mang ý phê phán. Vた ばかり (vừa mới) là nghĩa khác.",
     [("{弟|おとうと}はゲームをしてばかりいる。", "Em trai tôi chỉ toàn chơi game.",
       """弟は | em trai
ゲームをして | chơi game. Vて
ばかりいる | toàn là, suốt ngày
! Vたばかり: 日本に{来|き}たばかりです (tôi vừa mới đến Nhật)."""),
      ("{最近|さいきん}、{雨|あめ}ばかりで{洗濯|せんたく}ができない。", "Gần đây toàn mưa nên không giặt đồ được.")]),
    ("N　だけでなく", "không chỉ… mà còn…",
     "Bổ sung thêm thông tin. Vế sau thường có も. Văn trang trọng: のみならず.",
     [("この{店|みせ}は{味|あじ}だけでなく、サービスもいい。", "Quán này không chỉ vị ngon mà phục vụ cũng tốt.",
       """この店は | quán này
味だけでなく | không chỉ vị
サービスもいい | phục vụ cũng tốt"""),
      ("{彼|かれ}は{英語|えいご}を{話|はな}せるだけでなく、{中国語|ちゅうごくご}も{話|はな}せる。", "Anh ấy không chỉ nói được tiếng Anh mà còn nói được tiếng Trung.")]),
    ("N（で）　さえ", "ngay cả…, thậm chí…",
     "Nêu một ví dụ cực đoan để nói những cái khác càng như vậy.",
     [("{忙|いそが}しくて、{昼|ひる}ご{飯|はん}を{食|た}べる{時間|じかん}さえない。", "Bận đến mức không có cả thời gian ăn trưa.",
       """忙しくて | bận, nên
昼ご飯を食べる時間 | thời gian ăn trưa
さえない | ngay cả… cũng không có
! N(で)さえ: 先生でさえ分からない (ngay cả thầy cũng không biết)."""),
      ("この{問題|もんだい}は{先生|せんせい}でさえ{解|と}けなかった。", "Bài này ngay cả thầy giáo cũng không giải được.")]),
    ("N　こそ", "chính… (nhấn mạnh)",
     "Nhấn mạnh danh từ đứng trước: chính là cái này chứ không phải cái khác. 今度こそ: lần này nhất định.",
     [("{今度|こんど}こそ{合格|ごうかく}してみせる。", "Lần này nhất định tôi sẽ đỗ cho xem.",
       """今度こそ | chính lần này
合格して | đỗ
みせる | (làm) cho xem. Vて ＋ みせる: quyết tâm"""),
      ("こちらこそ、よろしくお{願|ねが}いします。", "Chính tôi mới phải nhờ anh giúp đỡ.")]),
    ("Vる　ことはない", "không cần phải…",
     "Khuyên ai đó không cần làm việc gì vì không cần thiết. Gần nghĩa với 〜なくてもいい.",
     [("{簡単|かんたん}な{手術|しゅじゅつ}だから、{心配|しんぱい}することはないよ。", "Là phẫu thuật đơn giản nên không cần lo đâu.",
       """簡単な手術だから | vì là phẫu thuật đơn giản
心配する | lo lắng
ことはないよ | không cần phải
! ことがある (thỉnh thoảng có khi) là mẫu khác."""),
      ("{謝|あやま}ることはない。あなたは{悪|わる}くないんだから。", "Không cần xin lỗi. Bạn đâu có lỗi.")]),
    ("Thể thông thường　ことがある／こともある", "có khi…, đôi khi cũng…",
     "Việc thỉnh thoảng xảy ra. Khác Vた ことがある (đã từng).",
     [("{忙|いそが}しい{時|とき}は、{夜|よる}{遅|おそ}くまで{働|はたら}くことがある。", "Lúc bận, có khi tôi làm đến khuya.",
       """忙しい時は | lúc bận
夜遅くまで | đến khuya
働くことがある | có khi làm việc. Vる ＋ ことがある
! Vた ことがある: kinh nghiệm (đã từng)."""),
      ("{雨|あめ}の{日|ひ}は、バスが{遅|おく}れることもある。", "Ngày mưa thì đôi khi xe buýt cũng đến muộn.")]),
])

L10 = ("Đối tượng, quan hệ (N ＋ に〜)", [
    ("N　について／に{関|かん}して", "về…, liên quan đến…",
     "Nêu chủ đề, đối tượng. に関して trang trọng hơn. Trước danh từ: についての／に関する.",
     [("{日本|にほん}の{歴史|れきし}について{調|しら}べています。", "Tôi đang tìm hiểu về lịch sử Nhật Bản.",
       """日本の歴史について | về lịch sử Nhật
調べています | đang tìm hiểu. 調べる ＋ ている"""),
      ("この{件|けん}に{関|かん}して、ご{質問|しつもん}はありますか。", "Về việc này, có ai có câu hỏi không ạ?")]),
    ("N　に{対|たい}して", "đối với…, ngược lại với…",
     "Hướng hành động, thái độ đến đối tượng. Còn dùng để so sánh tương phản.",
     [("お{客様|きゃくさま}に{対|たい}して{失礼|しつれい}なことを{言|い}ってはいけない。", "Không được nói điều thất lễ với khách hàng.",
       """お客様に対して | đối với khách hàng
失礼なことを | điều thất lễ
言ってはいけない | không được nói. Vて ＋ はいけない"""),
      ("{兄|あに}が{外向的|がいこうてき}なのに{対|たい}して、{弟|おとうと}は{内向的|ないこうてき}だ。", "Ngược với người anh hướng ngoại, em trai lại hướng nội.")]),
    ("N　にとって", "đối với (ai đó)…",
     "Đánh giá từ lập trường của N. Vế sau là nhận xét: 大切だ, 難しい… Không đi với hành động.",
     [("{私|わたし}にとって、{家族|かぞく}は{一番|いちばん}{大切|たいせつ}なものだ。", "Đối với tôi, gia đình là quan trọng nhất.",
       """私にとって | đối với tôi
家族は | gia đình
一番大切なものだ | là thứ quan trọng nhất
! Không nói 先生にとって話す, dùng に対して cho hành động."""),
      ("{外国人|がいこくじん}にとって、{敬語|けいご}は{難|むずか}しい。", "Đối với người nước ngoài, kính ngữ khó.")]),
    ("N　によって／による", "tùy theo…; bởi…; do…",
     "Nhiều nghĩa: khác nhau tùy theo ({人|ひと}によって), chủ thể của bị động (bởi), nguyên nhân, phương tiện.",
     [("{国|くに}によって{習慣|しゅうかん}が{違|ちが}う。", "Phong tục khác nhau tùy theo đất nước.",
       """国によって | tùy theo nước
習慣が違う | phong tục khác nhau
! Bị động: この{絵|え}はピカソによって{描|か}かれた (được vẽ bởi Picasso)."""),
      ("{地震|じしん}による{被害|ひがい}は{大|おお}きかった。", "Thiệt hại do động đất rất lớn.")]),
    ("N　として", "với tư cách là…, như là…",
     "Nêu vai trò, tư cách, mục đích sử dụng.",
     [("{彼|かれ}は{留学生|りゅうがくせい}として{日本|にほん}に{来|き}た。", "Anh ấy đến Nhật với tư cách là du học sinh.",
       """{彼|かれ}は | anh ấy
{留学生|りゅうがくせい}として | với tư cách du học sinh
{日本|にほん}に{来|き}た | đã đến Nhật"""),
      ("この{部屋|へや}は{会議室|かいぎしつ}として{使|つか}われている。", "Căn phòng này được dùng làm phòng họp.")]),
    ("N　に{比|くら}べて", "so với…",
     "So sánh hai đối tượng. Văn viết, trang trọng hơn より.",
     [("{去年|きょねん}に{比|くら}べて、{観光客|かんこうきゃく}が{増|ふ}えた。", "So với năm ngoái, khách du lịch đã tăng lên.",
       """去年に比べて | so với năm ngoái
観光客が増えた | khách du lịch tăng"""),
      ("{都会|とかい}に{比|くら}べて、{田舎|いなか}は{空気|くうき}がきれいだ。", "So với thành phố, không khí ở nông thôn trong lành hơn.")]),
    ("N　をはじめ（として）", "trước hết là…, tiêu biểu là…",
     "Nêu ví dụ tiêu biểu nhất rồi bao gồm cả những thứ khác cùng loại.",
     [("{東京|とうきょう}をはじめ、{日本|にほん}の{大都市|だいとし}は{家賃|やちん}が{高|たか}い。", "Các thành phố lớn của Nhật, tiêu biểu là Tokyo, giá thuê nhà đắt.",
       """東京をはじめ | trước hết là Tokyo
日本の大都市は | các thành phố lớn của Nhật
家賃が高い | tiền thuê nhà đắt"""),
      ("{社長|しゃちょう}をはじめ、{社員|しゃいん}{全員|ぜんいん}が{出席|しゅっせき}した。", "Toàn thể nhân viên, đứng đầu là giám đốc, đã có mặt.")]),
    ("N　に{加|くわ}えて", "thêm vào…, ngoài… ra còn…",
     "Bổ sung thêm yếu tố cùng chiều. Văn viết.",
     [("{雨|あめ}に{加|くわ}えて、{風|かぜ}も{強|つよ}くなってきた。", "Không chỉ mưa, gió cũng mạnh dần lên.",
       """雨に加えて | thêm vào mưa
風も強くなってきた | gió cũng mạnh dần lên. Vて ＋ くる: dần dần"""),
      ("{彼女|かのじょ}は{仕事|しごと}に{加|くわ}えて、{家事|かじ}も{全部|ぜんぶ}している。", "Cô ấy ngoài công việc còn làm hết việc nhà.")]),
])

L11 = ("Trạng thái, cách thức", [
    ("Vた／Vない／Nの　まま", "cứ để nguyên…, vẫn…",
     "Trạng thái không thay đổi, giữ nguyên như cũ, thường là điều không bình thường.",
     [("{電気|でんき}をつけたまま{寝|ね}てしまった。", "Tôi lỡ ngủ quên mà vẫn để đèn sáng.",
       """電気をつけた | đã bật đèn
まま | cứ để nguyên
寝てしまった | lỡ ngủ mất. Vて ＋ しまう"""),
      ("{靴|くつ}を{履|は}いたまま{部屋|へや}に{入|はい}らないでください。", "Xin đừng đi giày vào phòng.")]),
    ("Vます　っぱなし", "để nguyên (bỏ đó, không xử lý)",
     "Làm xong rồi bỏ mặc, mang ý phê phán; hoặc trạng thái kéo dài liên tục.",
     [("{水|みず}を{出|だ}しっぱなしにしないで。", "Đừng để nước chảy mãi như thế.",
       """水を | nước
{出|だ}しっぱなしにしないで | đừng để chảy nguyên vậy. Vます ＋ っぱなし ＋ にする
> 出します → 出し ＋ っぱなし"""),
      ("{今日|きょう}は{一日中|いちにちじゅう}{立|た}ちっぱなしで{疲|つか}れた。", "Hôm nay đứng suốt cả ngày nên mệt.")]),
    ("Vない　ずに", "mà không…",
     "Văn viết của ないで. する → せずに.",
     [("{朝|あさ}ご{飯|はん}を{食|た}べずに{学校|がっこう}へ{行|い}った。", "Tôi đi học mà không ăn sáng.",
       """朝ご飯を | bữa sáng
{食|た}べずに | mà không ăn. Vない bỏ ない ＋ ずに
学校へ行った | đã đi học
! する → せずに: 勉強せずに."""),
      ("{誰|だれ}にも{相談|そうだん}せずに{決|き}めてしまった。", "Tôi đã quyết định mà không bàn với ai.")]),
    ("Vる／Vた／Nの　ふりをする", "giả vờ…",
     "Giả bộ làm ra vẻ như vậy dù thực tế không phải.",
     [("{彼|かれ}は{聞|き}こえないふりをした。", "Anh ta giả vờ không nghe thấy.",
       """{彼|かれ}は | anh ta
{聞|き}こえない | không nghe thấy
ふりをした | giả vờ"""),
      ("{知|し}らないのに{知|し}っているふりをするのはよくない。", "Không biết mà giả vờ biết là không tốt.")]),
    ("Vる／N　{一方|いっぽう}だ", "ngày càng… (một chiều)",
     "Sự thay đổi chỉ theo một hướng, thường là xấu.",
     [("{物価|ぶっか}は{上|あ}がる{一方|いっぽう}だ。", "Giá cả ngày càng tăng.",
       """物価は | giá cả
{上|あ}がる一方だ | chỉ có tăng lên. Vる ＋ 一方だ"""),
      ("{彼|かれ}の{病気|びょうき}は{悪|わる}くなる{一方|いっぽう}だった。", "Bệnh của anh ấy ngày càng xấu đi.")]),
    ("Vた　つもり／Vる　つもりで", "cứ coi như đã…, tưởng là đã…",
     "Vた つもり: tưởng là đã làm (nhưng thực tế không), hoặc coi như đã làm. Khác Vる つもりだ (định làm).",
     [("{鍵|かぎ}をかけたつもりだったが、かかっていなかった。", "Tôi tưởng đã khóa cửa nhưng hóa ra chưa khóa.",
       """{鍵|かぎ}をかけた | đã khóa
つもりだった | tưởng là. Vた ＋ つもり
が | nhưng
かかっていなかった | chưa được khóa. Tự động từ かかる ＋ ている"""),
      ("{旅行|りょこう}に{行|い}ったつもりで、お{金|かね}を{貯金|ちょきん}した。", "Coi như đã đi du lịch, tôi để dành số tiền đó.")]),
])

L12 = ("Khuyên bảo, đánh giá cuối câu", [
    ("Vる　べきだ／べきではない", "nên (theo lẽ phải)…／không nên…",
     "Đánh giá về nghĩa vụ, lẽ phải, mạnh hơn ほうがいい. する → するべき／すべき.",
     [("{約束|やくそく}は{守|まも}るべきだ。", "Lời hứa thì nên giữ.",
       """約束は | lời hứa
守るべきだ | nên giữ. Vる ＋ べきだ
! Không dùng べき với luật lệ bắt buộc, dùng なければならない."""),
      ("{人|ひと}の{悪口|わるぐち}を{言|い}うべきではない。", "Không nên nói xấu người khác.")]),
    ("Vる／Vない　ことだ", "nên… (lời khuyên)",
     "Lời khuyên dựa trên kinh nghiệm của người nói, dùng với người dưới hoặc ngang hàng.",
     [("{日本語|にほんご}が{上手|じょうず}になりたければ、{日本人|にほんじん}と{話|はな}すことだ。", "Nếu muốn giỏi tiếng Nhật thì nên nói chuyện với người Nhật.",
       """日本語が上手になりたければ | nếu muốn giỏi tiếng Nhật. たい → たければ
日本人と話す | nói chuyện với người Nhật
ことだ | nên (lời khuyên)"""),
      ("{風邪|かぜ}の{時|とき}は、{無理|むり}をしないことだ。", "Khi bị cảm thì không nên cố quá.")]),
    ("Vる／Vた／Aい　ものだ", "vốn dĩ là…; (hồi trước) thường hay…",
     "Vる ものだ: bản chất, lẽ thường. Vた ものだ: hồi tưởng thói quen trong quá khứ.",
     [("{子|こ}どもの{頃|ころ}は、よくこの{川|かわ}で{泳|およ}いだものだ。", "Hồi nhỏ tôi thường hay bơi ở con sông này.",
       """子どもの頃は | hồi nhỏ
よく | thường
この川で泳いだ | đã bơi ở sông này
ものだ | (hồi đó) hay… Vた ＋ ものだ: hồi tưởng
> 泳ぐ → 泳いだ: nhóm I, ぐ → いだ"""),
      ("{時間|じかん}が{経|た}つのは{早|はや}いものだ。", "Thời gian trôi qua thật nhanh.")]),
    ("Vる　しかない", "chỉ còn cách…",
     "Không còn lựa chọn nào khác ngoài cách đó.",
     [("{終電|しゅうでん}がないから、タクシーで{帰|かえ}るしかない。", "Hết chuyến tàu cuối rồi nên chỉ còn cách về bằng taxi.",
       """終電がない | không còn chuyến tàu cuối
から | vì
タクシーで帰る | về bằng taxi
しかない | chỉ còn cách"""),
      ("{誰|だれ}も{手伝|てつだ}ってくれないなら、{一人|ひとり}でやるしかない。", "Nếu không ai giúp thì chỉ còn cách tự làm một mình.")]),
    ("Thể thông thường　に{決|き}まっている", "chắc chắn là, đương nhiên là",
     "Người nói tin chắc chắn, mang tính chủ quan, văn nói. Aな/N không cần だ.",
     [("そんなに{食|た}べたら、お{腹|なか}を{壊|こわ}すに{決|き}まっている。", "Ăn nhiều thế thì chắc chắn đau bụng.",
       """そんなに食べたら | nếu ăn nhiều như vậy
お腹を壊す | đau bụng
に決まっている | chắc chắn là"""),
      ("{高|たか}いほうがいいに{決|き}まってるよ。", "Đắt hơn thì tốt hơn là đương nhiên rồi.")]),
    ("Vた　らどうですか／らどう？", "thử… xem sao? (gợi ý)",
     "Gợi ý, đề xuất nhẹ nhàng. Lịch sự hơn: 〜たらいかがですか.",
     [("{疲|つか}れているなら、{少|すこ}し{休|やす}んだらどう？", "Nếu mệt thì nghỉ một chút xem sao?",
       """疲れているなら | nếu đang mệt
少し | một chút
{休|やす}んだらどう | nghỉ xem sao. Vた ＋ ら ＋ どう
> 休む → 休んだ: nhóm I, む → んだ"""),
      ("{一度|いちど}{医者|いしゃ}に{診|み}てもらったらいかがですか。", "Anh thử đi khám bác sĩ một lần xem sao ạ?")]),
])

LESSONS_2 = [L5, L6, L7, L8, L9, L10, L11, L12]
