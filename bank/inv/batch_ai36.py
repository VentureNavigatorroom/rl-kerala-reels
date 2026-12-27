# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd198', 'founder_raising', 'A', 'office', 'കസിൻ തന്ന 10 ലക്ഷം രൂപ.\nകമ്പനിയിൽ ഷെയർ കൊടുത്തു.\nപേപ്പർ വർക്ക് ചെയ്തില്ല!', [('A', 'wide', 'രാഹുലേ, കൂട്ടുകാരുടെയും ബന്ധുക്കളുടെയും പണം കിട്ടുമ്പോൾ.'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്റ്മെന്റ് ആയി കണക്കാക്കുമോ?'), ('A', 'A', 'തീർച്ചയായും ഷെയറും അഗ്രിമെന്റും വേണം.'), ('V', 'wide', 'കുടുംബ പണമാണെങ്കിലും നിയമപരമായ രേഖകൾ വേണം.')],
 'ബന്ധുക്കളുടെ പണവും\nകണക്കിൽ പെടണം', topics.CTAS['inv'][0], theme='crm',
 cap_ml='കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങുമ്പോൾ ഷെയറും അഗ്രിമെന്റും നിർബന്ധമാണ്. വിശദമായി അറിയാൻ.',
 cap_en='Family and friends funding also requires proper shares and legal agreements. Comment below to know more.',
 cap_mg='Family ninnu panam vangumbol sharesum agreementsum venam. Comment cheyyu.')

duo('vd200', 'angel', 'B', 'library', 'ടേം ഷീറ്റ് ഒപ്പിട്ടു.\nപണം ഇതുവരെ അക്കൗണ്ടിൽ\nവന്നില്ല!', [('A', 'wide', 'അനൂപേ, ടേം ഷീറ്റ് ഒപ്പിട്ട ഉടനെ പണം വരുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ടേം ഷീറ്റ് പൊതുവെ നോൺ ബൈൻഡിംഗ് ആണ്.'), ('A', 'A', 'കൺഫിഡൻഷ്യാലിറ്റിയും എക്സ്ക്ലൂസിവിറ്റിയും മാത്രമാണ് ബാധകം.'), ('V', 'wide', 'അടുത്തതായി ഷെയർ സബ്സ്ക്രിപ്ഷൻ അഗ്രിമെന്റ് വേണം.')],
 'ടേം ഷീറ്റിന് ശേഷം\nഅഗ്രിമെന്റുകൾ വരും', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ടേം ഷീറ്റും അഗ്രിമെന്റുകളും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='What is the difference between a term sheet and agreements? Comment below.',
 cap_mg='Term sheetum agreementsum thammilulla vyathyasam entanu? Comment cheyyu.')

desk('vk010', 'cofounder_split', 'A', 'സുജിത് ടേം ഷീറ്റ് ഒപ്പിട്ടു.\nപണം ഉടൻ ചെലവാക്കാമോ?', [('W', 'wide', 'സുജിത് ടേം ഷീറ്റ് ഒപ്പിട്ടു. പണം ഉടൻ ചെലവാക്കാമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നിക്ഷേപകന്റെ പണം അക്കൗണ്ടിൽ വരണം.'), ('W', 'close', 'ടേം ഷീറ്റ് വന്നില്ലേ പിന്നെ എന്താണ്?'), ('K', 'panel:docs', 'സുജിത് ടേം ഷീറ്റും തുടർന്ന് എസ്.എസ്.എയും ഒപ്പിട്ടു.'), ('K', 'panel:bank', 'നിക്ഷേപകന്റെ ബാങ്ക് അക്കൗണ്ടിൽ നിന്ന് പണം പ്രത്യേക അക്കൗണ്ടിലേക്ക് വന്നു.'), ('W', 'think:clock', 'അടുത്തതായി എന്ത് ചെയ്യണം?'), ('K', 'panel:calendar', 'പണം ലഭിച്ച് 60 ദിവസത്തിനുള്ളിൽ ഷെയർ അലോട്ട് ചെയ്യണം.'), ('K', 'panel:notice', 'അതുകഴിഞ്ഞ് 15 ദിവസത്തിനകം പാസ്-ത്രി ഫയൽ ചെയ്യണം.'), ('W', 'gag:shake', 'ഈ ഫയലിംഗിന് മുൻപ് പണം തൊടാമോ?'), ('K', 'react:laugh', 'പാസ്-ത്രി ഫയൽ ചെയ്യുന്നത് വരെ പണം ഉപയോഗിക്കാൻ പാടില്ല.'), ('W', 'close', 'ശരി, നിയമം മനസ്സിലായി.')],
 'പാസ്-ത്രി ഫയൽ ചെയ്യുക\nപണം ഉപയോഗിക്കും മുൻപ്', topics.CTAS['inv'][0], example='സുജിത്', theme='faq', opener='bank',
 cap_ml='പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റിൽ പണം ലഭിച്ച് 60 ദിവസത്തിനകം അലോട്ട്മെന്റ് നടത്തണം. പാസ്-ത്രി ഫയൽ ചെയ്യുന്നത് വരെ ഈ പണം ഉപയോഗിക്കാൻ പാടില്ല. വിശദമായി അറിയൂ.',
 cap_en='Complete allotment within 60 days of receiving funds and file PAS-3 before using the investment amount.',
 cap_mg='ടേം ഷീറ്റും നിക്ഷേപവും.')

