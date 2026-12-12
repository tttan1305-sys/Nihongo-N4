# Ngữ pháp N2 theo chủ đề. Sinh assets/n2/grammar.json bằng: python3 tools/gen_level.py n2
# Cách viết: xem tools/n3_grammar_data.py

from n2_grammar_data2 import LESSONS_2

L1 = ("Thời điểm, cơ hội", [
    ("Vる／Vた／Nの　{際|さい}（に）", "khi, lúc (trang trọng)",
     "Cách nói trang trọng của {時|とき}, hay dùng trong thông báo, hướng dẫn.",
     [("お{降|お}りの{際|さい}は、{足元|あしもと}にご{注意|ちゅうい}ください。", "Khi xuống xe, xin quý khách chú ý dưới chân.",
       """お{降|お}りの{際|さい}は | khi xuống xe. お ＋ Vます ＋ の ＋ 際
{足元|あしもと}に | dưới chân
ご{注意|ちゅうい}ください | xin hãy chú ý. ご ＋ N ＋ ください (tôn kính)
! 際 trang trọng hơn {時|とき}, không dùng trong hội thoại thân mật."""),
      ("{本|ほん}を{借|か}りる{際|さい}には、{学生証|がくせいしょう}が{必要|ひつよう}です。", "Khi mượn sách cần có thẻ sinh viên.")]),
    ("Vる／N　に{際|さい}して", "nhân dịp, khi (bắt đầu việc trọng đại)",
     "Dùng cho dịp đặc biệt, quan trọng: 入学, 卒業, 出発, 開店…",
     [("{留学|りゅうがく}に{際|さい}して、{両親|りょうしん}が{色々|いろいろ}と{準備|じゅんび}してくれた。", "Nhân dịp đi du học, bố mẹ đã chuẩn bị cho tôi đủ thứ.",
       """留学に際して | nhân dịp đi du học. N ＋ に際して
両親が | bố mẹ
色々と準備してくれた | đã chuẩn bị đủ thứ cho tôi. Vて ＋ くれる"""),
      ("{開店|かいてん}に{際|さい}して、{記念品|きねんひん}を{配|くば}ります。", "Nhân dịp khai trương, chúng tôi phát quà kỷ niệm.")]),
    ("Vる／N　にあたって", "khi, trước khi (bắt tay vào việc lớn)",
     "Gần nghĩa に際して, nhấn mạnh sự chuẩn bị, quyết tâm khi bắt đầu việc quan trọng.",
     [("{新|あたら}しい{事業|じぎょう}を{始|はじ}めるにあたって、{市場|しじょう}を{調査|ちょうさ}した。", "Trước khi bắt đầu dự án kinh doanh mới, chúng tôi đã khảo sát thị trường.",
       """新しい事業を | dự án kinh doanh mới
始めるにあたって | khi bắt đầu. Vる ＋ にあたって
{市場|しじょう}を調査した | đã khảo sát thị trường"""),
      ("{卒業|そつぎょう}にあたって、{先生|せんせい}にお{礼|れい}の{手紙|てがみ}を{書|か}いた。", "Nhân lúc tốt nghiệp, tôi đã viết thư cảm ơn thầy.")]),
    ("Vます　{次第|しだい}", "ngay sau khi… (sẽ)",
     "Ngay khi A xong thì làm B. Vế sau là ý chí, yêu cầu; không dùng cho quá khứ.",
     [("{結果|けっか}が{分|わ}かり{次第|しだい}、ご{連絡|れんらく}いたします。", "Ngay khi có kết quả, tôi sẽ liên lạc ạ.",
       """結果が{分|わ}かり | kết quả được biết. Vます bỏ ます
次第 | ngay sau khi
ご{連絡|れんらく}いたします | tôi xin liên lạc. Khiêm nhường ngữ
> 分かります → 分かり ＋ 次第
! Không nói 雨が{止|や}み次第、出かけた (quá khứ)."""),
      ("{準備|じゅんび}ができ{次第|しだい}、{出発|しゅっぱつ}しましょう。", "Chuẩn bị xong là chúng ta xuất phát ngay.")]),
    ("Vて　{以来|いらい}", "kể từ khi…",
     "Từ một mốc trong quá khứ, trạng thái kéo dài đến nay.",
     [("{日本|にほん}に{来|き}て{以来|いらい}、{一度|いちど}も{国|くに}に{帰|かえ}っていない。", "Kể từ khi đến Nhật, tôi chưa về nước lần nào.",
       """日本に{来|き}て以来 | kể từ khi đến Nhật. Vて ＋ 以来
一度も | dù một lần
国に帰っていない | chưa về nước. Vている (phủ định): trạng thái"""),
      ("{入社|にゅうしゃ}{以来|いらい}、ずっと{営業|えいぎょう}を{担当|たんとう}している。", "Từ khi vào công ty, tôi phụ trách kinh doanh suốt.")]),
    ("Vて　{初|はじ}めて", "phải đến khi… mới (nhận ra)",
     "Chỉ sau khi trải qua A thì mới nhận ra, hiểu được B.",
     [("{病気|びょうき}になって{初|はじ}めて、{健康|けんこう}のありがたさが{分|わ}かった。", "Phải đến khi bị bệnh tôi mới hiểu sức khỏe quý giá thế nào.",
       """病気になって | bị bệnh
初めて | rồi mới (lần đầu)
健康のありがたさが | sự quý giá của sức khỏe
{分|わ}かった | đã hiểu"""),
      ("{親|おや}になって{初|はじ}めて、{親|おや}の{気持|きも}ちが{分|わ}かる。", "Phải làm cha mẹ rồi mới hiểu lòng cha mẹ.")]),
    ("N　をきっかけに（して）／を{機|き}に", "nhân cơ hội, từ việc… (bắt đầu thay đổi)",
     "Một sự kiện trở thành cơ hội, khởi đầu cho thay đổi. を機に trang trọng hơn.",
     [("{留学|りゅうがく}をきっかけに、{日本|にほん}の{文化|ぶんか}に{興味|きょうみ}を{持|も}つようになった。", "Từ dịp du học, tôi bắt đầu quan tâm đến văn hóa Nhật.",
       """留学をきっかけに | nhân dịp du học
日本の文化に | đến văn hóa Nhật
興味を持つようになった | đã bắt đầu có hứng thú. Vる ＋ ようになる"""),
      ("{結婚|けっこん}を{機|き}に、{会社|かいしゃ}を{辞|や}めた。", "Nhân dịp kết hôn, tôi đã nghỉ việc.")]),
    ("Vた　ところ", "khi (thử) làm… thì (phát hiện)",
     "Làm A thì phát hiện kết quả B (thường bất ngờ). Vế sau ở quá khứ.",
     [("{店|みせ}に{問|と}い{合|あ}わせたところ、もう{売|う}り{切|き}れだった。", "Khi tôi hỏi cửa hàng thì đã bán hết rồi.",
       """店に | cửa hàng
{問|と}い{合|あ}わせた | đã hỏi. 問い合わせる ＋ た
ところ | thì (kết quả)
もう{売|う}り{切|き}れだった | đã bán hết rồi"""),
      ("{先生|せんせい}に{相談|そうだん}したところ、{快|こころよ}く{引|ひ}き{受|う}けてくれた。", "Khi tôi bàn với thầy thì thầy vui vẻ nhận lời.")]),
])

L2 = ("Nguyên nhân, lý do", [
    ("Vる／Vた／Aい／Aな／Nの　あまり", "vì quá…",
     "Mức độ quá cao dẫn đến kết quả không bình thường, thường là xấu.",
     [("{緊張|きんちょう}のあまり、{声|こえ}が{出|で}なくなった。", "Vì quá căng thẳng, tôi không nói nên lời.",
       """緊張のあまり | vì quá căng thẳng. Nの ＋ あまり
声が{出|で}なくなった | không phát ra tiếng nữa. Vない → なく ＋ なる"""),
      ("{子|こ}どもを{心配|しんぱい}するあまり、{眠|ねむ}れなかった。", "Vì quá lo cho con, tôi không ngủ được.")]),
    ("Thể thông thường　だけに", "chính vì… nên (càng)…",
     "Chính vì có lý do A nên kết quả B càng đặc biệt, tương xứng hoặc trái ngược đáng tiếc.",
     [("{一生懸命|いっしょうけんめい}{練習|れんしゅう}しただけに、{負|ま}けて{本当|ほんとう}に{悔|くや}しい。", "Chính vì đã luyện tập hết sức nên thua thật sự rất cay cú.",
       """一生懸命練習した | đã luyện tập hết sức
だけに | chính vì vậy nên càng
負けて本当に{悔|くや}しい | thua nên thật sự tức"""),
      ("{有名|ゆうめい}なレストランだけに、{料理|りょうり}はさすがにおいしい。", "Đúng là nhà hàng nổi tiếng nên món ăn quả nhiên ngon.")]),
    ("Thể thông thường　ばかりに", "chỉ vì… mà (kết quả xấu)",
     "Chỉ vì một nguyên nhân nhỏ mà dẫn đến kết quả xấu, kèm hối tiếc.",
     [("{一言|ひとこと}{余計|よけい}なことを{言|い}ったばかりに、{彼女|かのじょ}を{怒|おこ}らせてしまった。", "Chỉ vì nói thừa một câu mà tôi đã làm cô ấy giận.",
       """一言余計なことを{言|い}った | đã nói thừa một câu
ばかりに | chỉ vì
彼女を{怒|おこ}らせてしまった | lỡ làm cô ấy giận. 怒る → 怒らせる (sai khiến)"""),
      ("パスポートを{忘|わす}れたばかりに、{飛行機|ひこうき}に{乗|の}れなかった。", "Chỉ vì quên hộ chiếu mà tôi không lên được máy bay.")]),
    ("Thể thông thường　からこそ", "chính vì…",
     "Nhấn mạnh lý do: chính vì A (chứ không phải gì khác).",
     [("{家族|かぞく}が{大切|たいせつ}だからこそ、{厳|きび}しいことも{言|い}うのだ。", "Chính vì gia đình quan trọng nên tôi mới nói cả những điều nghiêm khắc.",
       """家族が大切だ | gia đình quan trọng
からこそ | chính vì
厳しいことも言うのだ | mới nói cả điều nghiêm khắc. のだ: giải thích"""),
      ("{失敗|しっぱい}したからこそ、{学|まな}べたことがある。", "Chính vì thất bại nên mới học được điều quý.")]),
    ("Thể thông thường　{以上|いじょう}（は）／からには", "một khi đã… thì (phải)…",
     "Đã ở tình huống A thì đương nhiên phải B. Vế sau: quyết tâm, nghĩa vụ, phán đoán.",
     [("{約束|やくそく}した{以上|いじょう}、{守|まも}らなければならない。", "Một khi đã hứa thì phải giữ lời.",
       """約束した | đã hứa
以上 | một khi đã
守らなければならない | phải giữ
! からには gần nghĩa: やるからには、最後までやる."""),
      ("{試合|しあい}に{出|で}るからには、{優勝|ゆうしょう}を{目指|めざ}したい。", "Đã tham gia trận đấu thì tôi muốn nhắm đến chức vô địch.")]),
    ("Thể thông thường　ことだし", "vì… nữa (nên thôi thì)",
     "Nêu một lý do nhẹ nhàng (trong nhiều lý do) để đưa ra quyết định, rủ rê.",
     [("{雨|あめ}も{止|や}んだことだし、{散歩|さんぽ}に{行|い}こうか。", "Mưa cũng tạnh rồi, đi dạo chút nhé.",
       """雨も{止|や}んだ | mưa cũng đã tạnh
ことだし | vì… nữa
散歩に{行|い}こうか | đi dạo nhé. Vよう: rủ rê"""),
      ("みんな{揃|そろ}ったことだし、そろそろ{始|はじ}めましょう。", "Mọi người đã đủ rồi, ta bắt đầu thôi.")]),
])

L3 = ("Điều kiện, giả định", [
    ("Vない　ことには", "nếu không… thì không (thể)…",
     "Phải làm A thì mới có B. Vế sau mang nghĩa phủ định.",
     [("{実際|じっさい}に{使|つか}ってみないことには、{良|よ}いかどうか{分|わ}からない。", "Nếu không thử dùng thực tế thì không biết có tốt hay không.",
       """実際に{使|つか}ってみない | không thử dùng thực tế. Vて ＋ みる → phủ định
ことには | nếu không thì
良いかどうか{分|わ}からない | không biết có tốt hay không"""),
      ("{社長|しゃちょう}の{許可|きょか}がないことには、{何|なに}も{決|き}められない。", "Không có phép của giám đốc thì không quyết được gì.")]),
    ("Vる（可能形）　ものなら", "nếu có thể… thì (muốn) lắm",
     "Giả định điều khó thực hiện. Vよう ＋ ものなら: nếu lỡ làm… thì (hậu quả xấu).",
     [("{戻|もど}れるものなら、{学生時代|がくせいじだい}に{戻|もど}りたい。", "Nếu có thể quay lại thì tôi muốn trở về thời sinh viên.",
       """{戻|もど}れる | có thể quay lại. 戻る → 戻れる (khả năng)
ものなら | nếu có thể
学生時代に{戻|もど}りたい | muốn trở về thời sinh viên
! 遅刻しようものなら、すごく叱られる: nếu lỡ đi muộn thì bị mắng to."""),
      ("{彼|かれ}に{逆|さか}らおうものなら、{大変|たいへん}なことになる。", "Nếu lỡ cãi lại anh ta thì sẽ rắc rối to.")]),
    ("Thể thông thường　としても", "cho dù (giả sử)… thì cũng…",
     "Giả định A xảy ra thì kết quả vẫn không như mong đợi.",
     [("{今|いま}から{急|いそ}いだとしても、{間|ま}に{合|あ}わないだろう。", "Cho dù bây giờ có vội thì chắc cũng không kịp.",
       """今から{急|いそ}いだ | bây giờ vội. Vた
としても | cho dù
{間|ま}に{合|あ}わないだろう | chắc không kịp"""),
      ("{高|たか}いとしても、{必要|ひつよう}なものは{買|か}う。", "Dù có đắt, thứ cần thì vẫn mua.")]),
    ("Vた　ところで", "dù có… thì cũng (vô ích)",
     "Dù làm A thì cũng không mang lại kết quả, vô ích. Vế sau là đánh giá tiêu cực.",
     [("{今|いま}さら{謝|あやま}ったところで、{許|ゆる}してもらえないだろう。", "Giờ có xin lỗi thì cũng chẳng được tha thứ đâu.",
       """{今|いま}さら | đến giờ này
{謝|あやま}ったところで | dù có xin lỗi
{許|ゆる}してもらえないだろう | chắc không được tha thứ"""),
      ("いくら{考|かんが}えたところで、{答|こた}えは{出|で}ない。", "Nghĩ bao nhiêu cũng không ra câu trả lời.")]),
    ("Vる／Vている／Nの　{限|かぎ}り", "chừng nào còn…; trong phạm vi…",
     "Trong suốt khi điều kiện A còn duy trì thì B. Vない限り: chừng nào chưa… thì (không).",
     [("{体|からだ}が{元気|げんき}な{限|かぎ}り、{働|はたら}き{続|つづ}けたい。", "Chừng nào cơ thể còn khỏe, tôi muốn tiếp tục làm việc.",
       """{体|からだ}が{元気|げんき}な | cơ thể khỏe. Aな ＋ な
{限|かぎ}り | chừng nào còn
{働|はたら}き{続|つづ}けたい | muốn tiếp tục làm việc. Vます ＋ 続ける"""),
      ("{練習|れんしゅう}しない{限|かぎ}り、{上手|じょうず}にはならない。", "Chừng nào không luyện tập thì không giỏi lên được.")]),
    ("N　{次第|しだい}で／{次第|しだい}だ", "tùy vào…",
     "Kết quả được quyết định bởi N.",
     [("{合格|ごうかく}できるかどうかは、{努力|どりょく}{次第|しだい}だ。", "Có đỗ hay không là tùy vào nỗ lực.",
       """合格できるかどうかは | có đỗ được hay không thì
努力次第だ | tùy vào nỗ lực. N ＋ 次第だ"""),
      ("{天気|てんき}{次第|しだい}で、{予定|よてい}を{変|か}えるかもしれない。", "Tùy thời tiết, có thể chúng tôi sẽ đổi lịch.")]),
    ("N　を{抜|ぬ}きにしては", "nếu bỏ qua… thì không thể",
     "Không thể nói đến B nếu không có A. Nを抜きにして: bỏ qua N.",
     [("{彼|かれ}の{協力|きょうりょく}を{抜|ぬ}きにしては、この{成功|せいこう}はなかった。", "Nếu không có sự hợp tác của anh ấy thì đã không có thành công này.",
       """彼の協力を | sự hợp tác của anh ấy
抜きにしては | nếu bỏ qua thì
この成功はなかった | đã không có thành công này"""),
      ("{冗談|じょうだん}は{抜|ぬ}きにして、{真剣|しんけん}に{話|はな}そう。", "Bỏ đùa sang một bên, nói chuyện nghiêm túc nào.")]),
])

L4 = ("Đối lập, nhượng bộ", [
    ("Thể thông thường　ものの", "tuy… nhưng",
     "Thừa nhận A nhưng kết quả B không như mong đợi. Văn viết.",
     [("{免許|めんきょ}は{取|と}ったものの、{一度|いちど}も{運転|うんてん}していない。", "Tuy đã lấy bằng lái nhưng tôi chưa lái lần nào.",
       """免許は{取|と}った | đã lấy bằng
ものの | tuy… nhưng
一度も運転していない | chưa lái lần nào"""),
      ("{留学|りゅうがく}したいものの、お{金|かね}がない。", "Tuy muốn du học nhưng không có tiền.")]),
    ("Thể thông thường／N　にもかかわらず", "mặc dù, bất chấp",
     "Văn viết. Dù có A nhưng vẫn B, mang sắc thái ngạc nhiên hoặc khen chê.",
     [("{雨|あめ}にもかかわらず、{大勢|おおぜい}の{人|ひと}が{集|あつ}まった。", "Mặc dù trời mưa nhưng rất đông người đã tụ tập.",
       """雨にもかかわらず | mặc dù mưa
大勢の人が | rất đông người
集まった | đã tụ tập"""),
      ("{注意|ちゅうい}したにもかかわらず、{同|おな}じミスを{繰|く}り{返|かえ}した。", "Mặc dù đã nhắc nhưng lại lặp lại cùng một lỗi.")]),
    ("Thể thông thường　からといって", "không phải cứ vì… mà…",
     "Chỉ vì lý do A thì chưa chắc B. Vế sau thường là phủ định một phần (とは限らない, わけではない).",
     [("{高|たか}いからといって、{品質|ひんしつ}がいいとは{限|かぎ}らない。", "Không phải cứ đắt là chất lượng tốt.",
       """高いからといって | dù là vì đắt
品質がいい | chất lượng tốt
とは限らない | chưa chắc là"""),
      ("{忙|いそが}しいからといって、{食事|しょくじ}を{抜|ぬ}くのはよくない。", "Dù bận cũng không nên bỏ bữa.")]),
    ("Thể thông thường　といっても", "nói là… nhưng thật ra",
     "Điều chỉnh lại kỳ vọng: thực tế không nhiều, không lớn như lời nói.",
     [("{料理|りょうり}ができるといっても、{簡単|かんたん}なものしか{作|つく}れません。", "Nói là biết nấu ăn nhưng tôi chỉ nấu được món đơn giản.",
       """料理ができる | biết nấu ăn
といっても | nói vậy nhưng
簡単なものしか作れません | chỉ nấu được món đơn giản"""),
      ("{休|やす}みといっても、{二日|ふつか}だけです。", "Nói là nghỉ, nhưng chỉ có hai ngày.")]),
    ("Vます　つつ（も）", "tuy (biết)… nhưng; vừa… vừa",
     "つつも: tuy… nhưng (≈ ながらも), văn viết. つつ: vừa làm A vừa B. つつある: đang dần.",
     [("{体|からだ}に{悪|わる}いと{知|し}りつつも、たばこがやめられない。", "Dù biết có hại cho sức khỏe nhưng tôi vẫn không bỏ được thuốc lá.",
       """体に悪いと | rằng có hại cho cơ thể
{知|し}りつつも | dù biết. Vます ＋ つつも
たばこがやめられない | không bỏ được thuốc lá
> 知ります → 知り ＋ つつも"""),
      ("{景気|けいき}は{回復|かいふく}しつつある。", "Nền kinh tế đang dần phục hồi.")]),
    ("Thể thông thường／N　にしても／にせよ／にしろ", "cho dù… (đi nữa) thì",
     "Dù là trường hợp A thì cũng… Hai vế đối nhau: AにしろBにしろ (dù A hay B).",
     [("{冗談|じょうだん}にしても、そんなことを{言|い}ってはいけない。", "Dù là đùa thì cũng không được nói những điều như vậy.",
       """冗談にしても | dù là đùa
そんなことを | điều như thế
{言|い}ってはいけない | không được nói"""),
      ("{行|い}くにせよ{行|い}かないにせよ、{早|はや}く{連絡|れんらく}してください。", "Dù đi hay không đi thì cũng hãy liên lạc sớm.")]),
])

LESSONS = [L1, L2, L3, L4] + LESSONS_2
