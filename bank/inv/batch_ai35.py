# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd194', 'family_money', 'A', 'home', 'വീട്ടിൽ നിന്ന് വാങ്ങിയ പണം\nഇൻവെസ്റ്റ്മെന്റ് ആണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്ന് കുറച്ച് പണം വാങ്ങി ബിസിനസ്സ് തുടങ്ങി.'), ('V', 'V', 'സ്നേഹേ, അത് കടം അല്ലേ, പിന്നെ എന്തിനാണ് പേപ്പർ വർക്ക്?'), ('A', 'A', 'കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങിയാലും ഷെയറും രേഖകളും വേണം.'), ('V', 'wide', 'ഇൻവെസ്റ്റ്മെന്റ് എപ്പോഴും നിയമപരമായി ചെയ്യുക.')],
 'കുടുംബത്തിന്റെ പണവും\nനിയമപരമായി നിക്ഷേപിക്കൂ', topics.CTAS['inv'][0], theme='crm',
 cap_ml='കുടുംബത്തിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ പണം വാങ്ങുമ്പോൾ പോലും കൃത്യമായ കരാറുകളും രേഖകളും ഉണ്ടായിരിക്കണം. ഇത് ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.',
 cap_en='Even money from family and friends requires proper agreements and documents. This helps prevent future disputes.',
 cap_mg='Veettil ninnu panam vangumbolum sariyaya agreementsum documentsum venam. Ithu tharkkangal ozhivakkan sahajikum.')

duo('vd195', 'nri_investor', 'B', 'rooftop', 'വിദേശത്തു നിന്ന് പണം വന്നാൽ\nആർബിഐക്ക് റിപ്പോർട്ട് ചെയ്യണം', [('A', 'wide', 'ശ്യാമേ, ഗൾഫിൽ ഉള്ള കസിൻ കമ്പനിയിൽ പണം നിക്ഷേപിച്ചു.'), ('V', 'V', 'ആര്യേ, പൈസ അക്കൗണ്ടിൽ എത്തി, പിന്നെന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'റീപ്യാട്രിയേഷൻ അടിസ്ഥാനത്തിലുള്ള നിക്ഷേപത്തിന് FC-GPR റിപ്പോർട്ട് ചെയ്യണം.'), ('V', 'wide', 'അലോട്ട്മെന്റ് കഴിഞ്ഞ് മുപ്പത് ദിവസത്തിനകം ഇത് ചെയ്യണം.')],
 'വിദേശ നിക്ഷേപത്തിന്\nFC-GPR റിപ്പോർട്ട് നിർബന്ധം', topics.CTAS['inv'][1], theme='new',
 cap_ml='വിദേശ നിക്ഷേപകർ പണം തരുമ്പോൾ ആർബിഐയുടെ നിബന്ധനകൾ പാലിക്കണം. കൃത്യസമയത്ത് റിപ്പോർട്ട് ചെയ്തില്ലെങ്കിൽ നിയമപരമായ പ്രശ്നങ്ങൾ വരാം.',
 cap_en='Foreign investments require strict compliance with RBI rules. Failing to report on time can lead to legal issues.',
 cap_mg='Foreign investments varumbol RBI rules palikkanam. Samayathu report cheyyathirikunnavar legal issues നേരിടേണ്ടി വരും.')

duo('vd196', 'angel', 'A', 'library', 'ടേം ഷീറ്റിൽ ഒപ്പിട്ട ഉടനെ പണം\nചെലവാക്കാമോ?', [('A', 'wide', 'അനൂപേ, ഇൻവെസ്റ്റർ പണം തന്നു, ഇനി ബിസിനസ്സ് വലുതാക്കാം.'), ('V', 'V', 'ഗ്രീഷ്മേ, പണം കിട്ടിയ ഉടനെ അത് എടുത്തോളാമോ?'), ('A', 'A', 'പ്രൈവേറ്റ് പ്ലേസ്\u200cമെന്റിൽ PAS-3 ഫയൽ ചെയ്യുന്നത് വരെ പണം തൊടരുത്.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ പൂർത്തിയാക്കിയ ശേഷം മാത്രം പണം ഉപയോഗിക്കുക.')],
 'ഫയലിംഗ് കഴിയും മുമ്പ്\nനിക്ഷേപ തുക തൊടരുത്', topics.CTAS['inv'][1], theme='faq',
 cap_ml='നിക്ഷേപമായി ലഭിക്കുന്ന തുക കൃത്യമായ രേഖകളും ഫയലിംഗുകളും തീരുന്നത് വരെ ഉപയോഗിക്കാൻ പാടില്ല. നിയമങ്ങൾ കർശനമാണ്.',
 cap_en='Investment money should not be touched until proper filings and procedures are completed. Rules are strict.',
 cap_mg='Investment money proper filings theerunnathu vare use cheyyaruthu. Rules romba strict aanu.')

duo('vd197', 'cofounder_split', 'A', 'metro', 'SHA-യിലെ അവകാശങ്ങൾ കമ്പനിയെ\nബാധിക്കുമോ?', [('A', 'wide', 'കിരണേ, ഷെയർഹോൾഡേഴ്\u200cസ് ಅಗ്രീമെന്റിൽ എല്ലാം എഴുതിവെച്ചിട്ടുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഇനി കമ്പനി അതിനനുസരിച്ച് പ്രവർത്തിക്കില്ലേ?'), ('A', 'A', 'നിയമങ്ങൾ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ എഴുതിയാൽ മാത്രമേ കമ്പനിയെ ബാധിക്കൂ.'), ('V', 'wide', 'ആർട്ടിക്കിൾസ് ഭേദഗതി ചെയ്യാൻ മറക്കരുത്.')],
 'കമ്പനിയെ ബാധിക്കാൻ\nആർട്ടിക്കിൾസ് മാറ്റണം', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ഷെയർഹോൾഡേഴ്\u200cസ് കരാറിലെ പല വ്യവസ്ഥകളും കമ്പനിയെ ബാധിക്കണമെങ്കിൽ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ അത് ഉൾപ്പെടുത്തണം.',
 cap_en='SHA rights bind the company only if they are written into the Articles of Association. Amend the AoA.',
 cap_mg='SHA rights company-il apply cheyyanamengിൽ Articles of Association-ൽ adangiyirikkanam. AoA amend cheyyuka.')
