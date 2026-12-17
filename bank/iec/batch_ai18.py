# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

desk('iek009', 'first_import', 'A', 'ഇറക്കുമതി ചെയ്യാനും\nIEC നിർബന്ധമാണോ?', [('W', 'wide', 'സത്യം പറ, ഇറക്കുമതി ചെയ്യാൻ IEC ഇല്ലാതെ നടക്കില്ലേ?'), ('K', 'react:shock', 'ഇല്ല. IEC ഇല്ലെങ്കിൽ കസ്റ്റംസിൽ നിന്ന് സാധനങ്ങൾ കിട്ടില്ല.'), ('W', 'close', 'ചൈനയിൽ നിന്ന് തുണി വരുമ്പോൾ ഇത് വേണം എന്ന് അറിഞ്ഞില്ല.'), ('K', 'panel:docs', 'ആഷിക് ഓർഡർ നൽകുന്നതിന് മുൻപേ തന്നെ IEC സ്വന്തമാക്കി.'), ('K', 'panel:bank', 'അവൻ കൃത്യമായി HS കോഡും ആവശ്യമായ എല്ലാ നികുതികളും നോക്കി.'), ('W', 'think:warning', 'എനിക്ക് GST രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ IGST തിരികെ കിട്ടില്ലേ?'), ('K', 'panel:notice', 'PAN അധിഷ്ഠിതമായ പത്ത് അക്ക നമ്പർ ആണ് ഈ IEC കോഡ്.'), ('K', 'panel:calendar', 'എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ ഇത് അപ്\u200cഡേറ്റ് ചെയ്യണം.'), ('W', 'gag:papers', 'അയ്യോ! ഇത് അപ്\u200cഡേറ്റ് ചെയ്തില്ലെങ്കിൽ വലിയ കുടുക്കാകുമല്ലോ!'), ('K', 'react:laugh', 'അതെ. അപ്\u200cഡേറ്റ് ചെയ്തില്ലെങ്കിൽ കോഡ് റദ്ദാകും, ഇറക്കുമതി നിൽക്കും.')],
 'IEC കൃത്യമായി പുതുക്കൂ\nഇറക്കുമതി സുഗമമാക്കൂ', topics.CTAS['iec'][0], example='ആഷിക്', theme='new', opener='shop',
 cap_ml='PAN അടിസ്ഥാനമാക്കിയുള്ള 10-ഡിജിറ്റ് കോഡാണ് IEC. എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള മാസങ്ങളിൽ ഇത് അപ്\u200cഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്. നിങ്ങളുടെ IEC സജീവമാണോ?',
 cap_en='The 10-digit IEC code is linked to your PAN. It must be updated every year between April and June or it gets deactivated. Is your IEC active?',
 cap_mg='ഇറക്കുമതി സുഗമമാക്കാൻ IEC കൃത്യമായി അപ്\u200cഡേറ്റ് ചെയ്യുക. IGST ക്രെഡിറ്റ് ലഭിക്കാൻ GST രജിസ്ട്രേഷനും ആവശ്യമാണ്. നിങ്ങളുടെ IEC സാധുവാണോ?')

