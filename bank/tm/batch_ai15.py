# tm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd085', 'food_brand', 'A', 'beach', 'ബ്രാൻഡ് പേര് ഉണ്ടല്ലോ\nപിന്നെ എന്തിനാണ് ഈ\nട്രേഡ്മാർക്ക് ജേണൽ?', [('A', 'wide', 'നിഖിലേ, നമ്മുടെ ബ്രാൻഡ് പേര് ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിൽ ഫയൽ ചെയ്തു കഴിഞ്ഞു.'), ('V', 'V', 'ദിവ്യേ, അത് കഴിഞ്ഞാൽ പിന്നെ ഒന്നും നോക്കണ്ടല്ലോ എല്ലാം സേഫ് അല്ലേ?'), ('A', 'A', 'അല്ല ജേണലിൽ വന്നാൽ നാല് മാസം ആരെങ്കിലും എതിർക്കുന്നുണ്ടോ എന്ന് നോക്കും.'), ('V', 'wide', 'അപ്പൊ ഓപ്പോസിഷൻ വന്നാൽ മറുപടി കൊടുക്കാൻ റെഡി ആയിരിക്കണം.')],
 'ജേണൽ വന്നാൽ\nനാല് മാസം ശ്രദ്ധിക്കണം', topics.CTAS['tm'][1], theme='faq',
 cap_ml='നിങ്ങളുടെ ബ്രാൻഡ് പേര് ഫയൽ ചെയ്തത് കൊണ്ട് മാത്രം കാര്യമായില്ല. ട്രേഡ്മാർക്ക് ജേണലിൽ പ്രസിദ്ധീകരിച്ച് നാല് മാസത്തിനുള്ളിൽ ആരെങ്കിലും എതിർപ്പ് അറിയിച്ചാൽ അത് നേരിടണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Filing your brand name is just the start. Once it appears in the Trade Marks Journal, there is a 4 months window for opposition. Are you tracking your application status regularly?',
 cap_mg='Ningalude brand name file cheythathu kondu mathram karyamilla. Trademark journalil vannal 4 months opposition window undakum. Ithinne kurichu kooduthal ariyanamo?')

duo('tmd086', 'd2c_brand', 'A', 'office', 'കമ്പനി പേര് കിട്ടി\nഇനി ലേബലിൽ ആർ\nചിഹ്നം വെക്കാമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ കമ്പനി പേര് ROC അംഗീകരിച്ചു ഇനി ലേബലിൽ ആർ വെക്കാം.'), ('V', 'V', 'നേഹ, അത് പറ്റില്ല കമ്പനി പേര് കിട്ടുന്നത് കൊണ്ട് ബ്രാൻഡ് സംരക്ഷിക്കപ്പെടില്ല.'), ('A', 'A', 'അപ്പൊ ട്രേഡ്മാർക്ക് രജിസ്\u200cട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടുന്നത് വരെ എന്ത് ചെയ്യും?'), ('V', 'wide', 'രജിസ്\u200cട്രേഷൻ കിട്ടും വരെ ടിഎം എന്നും കിട്ടി കഴിഞ്ഞാൽ ആർ എന്നും വെക്കാം.')],
 'സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ മാത്രം\nആർ ചിഹ്നം ഉപയോഗിക്കൂ', topics.CTAS['tm'][0], theme='new',
 cap_ml='കമ്പനി രജിസ്\u200cട്രേഷൻ കിട്ടിയത് കൊണ്ട് മാത്രം ബ്രാൻഡ് പേര് സുരക്ഷിതമാകില്ല. ട്രേഡ് മാർക്ക് രജിസ്\u200cട്രിയിൽ നിന്ന് സർട്ടിഫിക്കറ്റ് ലഭിച്ച ശേഷം മാത്രമേ ആർ ചിഹ്നം ഉപയോഗിക്കാൻ പാടുള്ളൂ. നിങ്ങളുടെ ബ്രാൻഡ് പേര് ഫയൽ ചെയ്തോ?',
 cap_en='Company name approval from ROC is not brand protection. Use the R symbol only after getting the registration certificate from the Trade Marks Registry. Have you filed for your trademark yet?',
 cap_mg='Company registration kittiyathu kondu mathram brand name safe akilla. Trademark registration certificate kittiya shesham mathrame R symbol upayogikkan padulloo. Ningalude brand name file cheytho?')

duo('tmd087', 'copied_brand', 'B', 'metro', 'ഒരേ പേരിൽ രണ്ട്\nകടകൾ വന്നാൽ ആർക്കാണ്\nയഥാർത്ഥ അവകാശം?', [('A', 'wide', 'കിരണേ, എന്റെ കടയുടെ അതേ പേരിൽ തൊട്ടടുത്തും ഒരാൾ ബോർഡ് വെച്ചു.'), ('V', 'V', 'അഞ്ജലീ, നിങ്ങൾ ആ പേര് ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിൽ ഫയൽ ചെയ്തിട്ടുണ്ടോ?'), ('A', 'A', 'ഇല്ല പക്ഷെ ഞാൻ അഞ്ച് വർഷമായി ഈ പേരിൽ ബിസിനസ് ചെയ്യുന്നുണ്ട്.'), ('V', 'wide', 'ആദ്യം ഫയൽ ചെയ്തവർക്കാണ് മുൻഗണന കിട്ടാൻ കൂടുതൽ സാധ്യത.')],
 'പേര് സ്വന്തമാക്കാൻ\nആദ്യം ഫയൽ ചെയ്യുക', topics.CTAS['tm'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് പേര് മറ്റൊരാൾ ഉപയോഗിക്കാതിരിക്കാൻ ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യേണ്ടത് അത്യാവശ്യമാണ്. ആദ്യം ഫയൽ ചെയ്യുന്നവർക്കാണ് നിയമപരമായ മുൻഗണന ലഭിക്കുക. നിങ്ങളുടെ ബ്രാൻഡ് പേര് സുരക്ഷിതമാണോ?',
 cap_en='To stop others from using your business name, filing a trademark is essential. Priority is often given to those who file first. Is your brand name legally protected?',
 cap_mg='Ningalude business name mattoral upayogikkathirikkan trademark file cheyyendathund. Aadyam file cheyyunnavarkkanu munganana labhikkuka. Ningalude brand name safe aano?')

duo('tmd088', 'salon_clinic', 'A', 'hospital', 'ക്ലിനിക്കിന് ഒരു ക്ലാസ്\nമരുന്നിന് വേറെ ക്ലാസ്\nഇതെന്താ ഇങ്ങനെ?', [('A', 'wide', 'ജോസഫേ, നമ്മുടെ ക്ലിനിക്കിന്റെ പേരിൽ മരുന്ന് ഇറക്കാൻ പറ്റുന്നില്ലല്ലോ.'), ('V', 'V', 'ലക്ഷ്മീ, നിങ്ങൾ സർവീസ് നടത്തുന്ന ക്ലാസിൽ മാത്രമാണോ ട്രേഡ്മാർക്ക് എടുത്തത്?'), ('A', 'A', 'അതെ മൊത്തം നാൽപ്പത്തിയഞ്ച് ക്ലാസുകൾ ഉണ്ടെന്ന് ഇപ്പോഴാണ് അറിഞ്ഞത്.'), ('V', 'wide', 'വിൽക്കുന്ന സാധനങ്ങളുടെയും സേവനങ്ങളുടെയും ക്ലാസുകളിൽ ഫയൽ ചെയ്യണം.')],
 'ബിസിനസ് ചെയ്യുന്ന\nക്ലാസുകളിൽ മാത്രം ഫയൽ ചെയ്യൂ', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് നാൽപ്പത്തിയഞ്ച് ക്ലാസുകളിലായാണ് തരംതിരിച്ചിരിക്കുന്നത്. നിങ്ങളുടെ ഉൽപ്പന്നങ്ങളും സേവനങ്ങളും ഏത് ക്ലാസിൽ വരുമെന്ന് കൃത്യമായി അറിഞ്ഞ് വേണം ഫയൽ ചെയ്യാൻ. നിങ്ങളുടെ ബിസിനസ് ക്ലാസ് ഏതാണെന്ന് അറിയാമോ?',
 cap_en='Trademarks are divided into 45 classes. You must file in the specific classes that cover your products and services. Do you know which class your business falls into?',
 cap_mg='Trademark 45 classes aayi thirichitund. Ningalude products and services ethu classil varum ennu krithyamayi arinju venam file cheyyan. Ningalude business class ethannu ariyamoo?')

duo('tmd089', 'app_founder', 'B', 'library', 'ഒബ്ജക്ഷൻ വന്നാൽ\nമുപ്പത് ദിവസത്തിനുള്ളിൽ\nമറുപടി നൽകണം', [('A', 'wide', 'അനൂപേ, ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്ന മെയിൽ കണ്ടില്ല ഇനി എന്ത് ചെയ്യും?'), ('V', 'V', 'ഗ്രീഷ്മേ, മെയിൽ വന്ന് എത്ര ദിവസമായി എന്ന് നോക്കൂ മുപ്പത് ദിവസം കഴിഞ്ഞോ?'), ('A', 'A', 'ഇന്ന് ഇരുപത്തിയെട്ടാം ദിവസമാണ് ഇനി മറുപടി കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പെട്ടെന്ന് മറുപടി നൽകണം അല്ലെങ്കിൽ അപേക്ഷ ഉപേക്ഷിച്ചതായി കണക്കാക്കും.')],
 'ഒബ്ജക്ഷൻ മറുപടിക്ക്\nമുപ്പത് ദിവസം മാത്രം', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷയിൽ ഒബ്ജക്ഷൻ വന്നാൽ മുപ്പത് ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം. വൈകിയാൽ നിങ്ങളുടെ അപേക്ഷ റദ്ദാക്കപ്പെട്ടേക്കാം. നിങ്ങളുടെ ആപ്ലിക്കേഷൻ സ്റ്റാറ്റസ് ചെക്ക് ചെയ്യാറുണ്ടോ?',
 cap_en='If you receive a trademark objection, you must file a reply within 30 days. Failure to do so can lead to the abandonment of your application. Are you checking your status regularly?',
 cap_mg='Trademark applicationil objection vannal 30 daysinnulla marupadi nalkanam. Vaikiyal application abandon aakan sadhyathayund. Ningal application status check cheyyarundo?')
