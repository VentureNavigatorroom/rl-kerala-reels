# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('wbd154', 'online_shop', 'A', 'rooftop', 'ഓൺലൈൻ പേയ്മെന്റ് ബട്ടൺ ലൈവ് അല്ലേ?', [('A', 'wide', 'ശ്യാമേ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ചോദിക്കുന്നത് വെബ്സൈറ്റ് വിവരങ്ങളാണ്.'), ('V', 'V', 'ആര്യേ, കെവൈസി ഡീറ്റെイル്സ് നൽകിയില്ലേ?'), ('A', 'A', 'സൈറ്റിൽ പേയ്മെന്റ് കൂട്ടാൻ ചില വിവരങ്ങൾ വേണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ നൽകി ഗേറ്റ്\u200cവേ ശരിയാക്കൂ.')],
 'സുരക്ഷിത പേയ്മെന്റ്\nവിശ്വസ്തത', topics.CTAS['web'][0], theme='new',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് തുടങ്ങും മുമ്പ് സൈറ്റിൽ എന്തൊക്കെ വേണം? ഗേറ്റ്\u200cവേ കെവൈസി വിവരങ്ങൾ.',
 cap_en='What does your site need before starting online payments? Gateway KYC details.',
 cap_mg='Online payment thudangum munbu site-il enthenkilum venam? Gateway KYC details.')

duo('wbd155', 'old_website', 'B', 'office', 'സൈറ്റിലെ കോൺടാക്റ്റ് നമ്പർ മാറിപ്പോയോ?', [('A', 'wide', 'രാഹുലേ, പഴയ നമ്പറിലേക്ക് വിളിച്ചിട്ട് കിട്ടുന്നില്ല.'), ('V', 'V', 'നേഹ, കസ്റ്റമേഴ്സ് വിളിക്കുമ്പോൾ ഫോൺ ഓഫാണോ?'), ('A', 'A', 'വെബ്സൈറ്റിലെ വിവരങ്ങൾ എപ്പോഴും പുതുക്കണം.'), ('V', 'wide', 'കൃത്യമായ കോൺടാക്റ്റ് വിവരങ്ങൾ നൽകുക.')],
 'പുതിയ വിവരങ്ങൾ\nനൽകുക', topics.CTAS['web'][1], theme='crm',
 cap_ml='വെബ്സൈറ്റിലെ പഴയ നമ്പറുകൾ കാരണം കസ്റ്റമേഴ്സിനെ നഷ്ടപ്പെടാം. കോൺടാക്റ്റ് വിവരങ്ങൾ എപ്പോൾ മാറ്റണം?',
 cap_en='Old numbers on your website can lose you customers. When should you update contact details?',
 cap_mg='Website-ile pazhaya numbers karanam customers-ne nashtappadam. Contact details eppol mattanam?')

