# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

desk('uk008', 'grant_seeker', 'A', 'സ്റ്റാർട്ടപ്പ് രജിസ്ട്രേഷൻ\nടാക്സ് ഒഴിവ് തരുമോ?', [('W', 'wide', 'സ്റ്റാർട്ടപ്പ് രജിസ്ട്രേഷൻ കിട്ടിയാൽ ടാക്സ് ഒഴിവ് തനിയെ കിട്ടുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ അതിന് നീ തന്നെ വേറെ ഒരു അപേക്ഷ നൽകണം.'), ('W', 'close', 'അതെങ്ങനെയാ ശരിയാവുക? ഞാൻ എവിടെ നിന്ന് അപേക്ഷിക്കണം?'), ('K', 'panel:certificate', 'കാവ്യ ഇതിനായി പ്രത്യേക അപേക്ഷ നൽകി, രേഖകളും ഒപ്പം ചേർത്തു.'), ('K', 'panel:approved', 'ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡ് എന്ന സമിതി അത് പരിശോധിച്ച് തീരുമാനിക്കും.'), ('W', 'think:laptop', 'എല്ലാ കമ്പനികൾക്കും ഇത് കിട്ടുമോ? ആർക്കൊക്കെ അർഹതയുണ്ട്?'), ('K', 'panel:office', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയോ എൽ എൽ പി എന്ന പങ്കാളിത്ത സ്ഥാപനമോ ആകണം.'), ('K', 'panel:tick', 'ആദ്യ പത്ത് വർഷത്തിൽ തുടർച്ചയായ മൂന്ന് വർഷത്തെ ലാഭത്തിന് പൂർണ ഇളവിന് അപേക്ഷിക്കാം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ഉണ്ടോ ഇതിൽ! ഞാൻ എങ്ങനെ തുടങ്ങും?'), ('K', 'react:laugh', 'ശരിയായ രീതിയിൽ അപേക്ഷിച്ചാൽ മതി, രേഖകൾ കൃത്യമായി വേണം.')],
 'തനിയെ കിട്ടില്ല\nപ്രത്യേക അപേക്ഷ', topics.CTAS['sui'][1], example='കാവ്യ', theme='faq', opener='docs',
 cap_ml='സ്റ്റാർട്ടപ്പ് രജിസ്ട്രേഷൻ കിട്ടിയാൽ ടാക്സ് ഒഴിവ് തനിയെ കിട്ടില്ല. ഇതിനായി പ്രത്യേക അപേക്ഷ നൽകേണ്ടതുണ്ട്. കൂടുതൽ അറിയാൻ BENEFITS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Tax holiday for startups requires a separate application, not automatic with registration. Comment BENEFITS to learn more.',
 cap_mg='സ്റ്റാർട്ടപ്പ് ടാക്സ് ഒഴിവ് ലഭിക്കാൻ പ്രത്യേക അപേക്ഷ വേണം.')

