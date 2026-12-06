# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('wbd146', 'service_business', 'B', 'office', 'സൈറ്റിൽ സ്വന്തം കമ്പനിയുടെ പേരില്ല.', [('A', 'wide', 'രാഹുലേ, മറ്റൊരു ഡൊമെയ്ൻ സഫിക്സിലാണ് ഞങ്ങളുടെ സൈറ്റ്.'), ('V', 'V', 'നേഹ, അത് കസ്റ്റമേഴ്സിന് വിശ്വാസം വരുത്തുമോ?'), ('A', 'A', 'ബിസിനസിന്റെ പേരിൽ തന്നെ സ്വന്തം ഡൊമെയ്ൻ വേണം.'), ('V', 'wide', 'എന്നാൽ മാത്രമേ ബ്രാൻഡ് വാല്യൂ ഉണ്ടാകൂ.')],
 'സ്വന്തം ഡൊമെയ്ൻ ഇല്ലാത്ത സൈറ്റ്\nആളുകൾക്ക് സംശയം ഉണ്ടാക്കും', topics.CTAS['web'][1], theme='new',
 cap_ml='സ്വന്തം പേരിൽ ഡൊമെയ്ൻ എടുക്കുന്നത് എങ്ങനെയെന്ന് അറിയാൻ WEBPLAN എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Want to know how to get a domain in your own name? Comment WEBPLAN.',
 cap_mg='Swantham peril domain edukunnathu enganeyenju ariyaan WEBPLAN ennu comment cheykoo.')

duo('wbt147', 'mvp_founder', 'B', 'gym', '3 കാര്യം: നല്ല വെബ്\u200cസൈറ്റിന് ഇവ വേണം.', [('A', 'wide', 'ജസ്റ്റിനേ, ആദ്യം സൈറ്റ് വേഗതയുള്ളതായിരിക്കണം.'), ('V', 'V', 'റിയാ, പിന്നെ കോൺടാക്റ്റ് വിവരങ്ങൾ കൃത്യമായി വേണം.'), ('A', 'A', 'മൊബൈലിൽ വ്യക്തമായി കാണുന്ന ഡിസൈനും വേണം.'), ('V', 'wide', 'ഇവ മൂന്നും ഉണ്ടെങ്കിൽ കസ്റ്റമർ സന്തോഷിക്കും.')],
 'വെബ്\u200cസൈറ്റ് ലളിതമാക്കുക\nബിസിനസ് വളർത്തുക', topics.CTAS['web'][1], theme='tip',
 cap_ml='വെബ്\u200cസൈറ്റ് നിർമ്മിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ അറിയാൻ WEBPLAN എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Want to know the key things to check when building a website? Comment WEBPLAN.',
 cap_mg='Website nirmikkumbol shraddakkenda pradhana karyangal ariyaan WEBPLAN ennu comment cheykoo.')
