# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('gd119', 'online_seller', 'A', 'rooftop', 'ഓൺലൈൻ കച്ചവടത്തിന്\nPAN നമ്പർ മാത്രം മതിയോ?', [('A', 'wide', 'ശ്യാമേ, കേരളത്തിനകത്ത് മാത്രം ഓൺലൈനായി വിറ്റാൽ GST വേണമെന്നുണ്ടോ?'), ('V', 'V', 'ആര്യേ, പരിധിക്ക് താഴെയാണെങ്കിൽ PAN എൻറോൾമെന്റ് നമ്പർ മതിയാകും.'), ('A', 'A', 'എല്ലാ ഓൺലൈൻ സൈറ്റിലും ഇത് ലഭിക്കുമോ?'), ('V', 'wide', 'പോർട്ടൽ അനുവദിക്കുകയാണെങ്കിൽ ഈ സൗകര്യം ഉപയോഗിക്കാം.')],
 'കേരളത്തിനകത്താണോ ഓൺലൈൻ വിൽപന?\nനിയമങ്ങൾ മനസ്സിലാക്കൂ', topics.CTAS['gst'][1], theme='crm',
 cap_ml='കേരളത്തിനകത്ത് മാത്രം ഓൺലൈൻ വിൽപന നടത്തുന്ന ചെറിയ വ്യാപാരികൾക്ക് PAN അടിസ്ഥാനമാക്കിയുള്ള എൻറോൾമെന്റ് മതിയാകും. പ്ലാറ്റ്\u200cഫോം ഇത് പിന്തുണയ്ക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Intra-state online sellers below the turnover threshold can use a PAN-based enrolment number if supported by the marketplace. Ask your doubts below.',
 cap_mg='Keralathinakathu mathram online sales ullavarkku PAN enrolment mathi. Doubts ullavar comment cheyyu.')

duo('gt122', 'trader', 'B', 'beach', '3 കാര്യം:\nGST അപേക്ഷിക്കും മുമ്പ് ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'നിഖിലേ, GST അപേക്ഷ നൽകുന്നതിന് മുമ്പ് എന്തൊക്കെ തയ്യാറാക്കണം?'), ('V', 'V', 'ദിവ്യേ, ആധാർ ലിങ്ക് ചെയ്ത ഫോൺ നമ്പറും PAN കാർഡും വേണം.'), ('A', 'A', 'വാടകക്കരാർ ഉണ്ടെങ്കിൽ ഉടമസ്ഥന്റെ NOC ആവശ്യമാണോ?'), ('V', 'wide', 'അതെ, വാടകക്കരാറിനൊപ്പം NOC യും കറന്റ് ബില്ലും നിർബന്ധമാണ്.')],
 'രേഖകൾ മുൻകൂട്ടി കരുതൂ\nതടസ്സങ്ങളില്ലാതെ GST എടുക്കൂ', topics.CTAS['gst'][0], theme='tip',
 cap_ml='GST രജിസ്ട്രേഷൻ അപേക്ഷിക്കുന്നതിന് മുമ്പ് ആവശ്യമായ എല്ലാ രേഖകളും തയ്യാറാണെന്ന് ഉറപ്പാക്കുക. ആധാർ OTP ലഭിക്കുന്ന മൊബൈൽ നമ്പർ പ്രധാനമാണ്. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Before applying for GST, ensure your Aadhaar-linked mobile number and business address proofs are ready to avoid delays. Comment for help.',
 cap_mg='GST apekshikkum munp aavashyamaya documents ellaam urappaakku. Doubts ullavar comment cheyyoo.')

