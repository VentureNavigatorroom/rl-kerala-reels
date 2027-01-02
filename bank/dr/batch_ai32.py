# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('drd181', 'unregistered_dr', 'B', 'office', 'കമ്പനി രജിസ്ട്രേഷൻ തീരാതെ\nഡാറ്റ റൂം ഉണ്ടാക്കാൻ നോക്കി', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ രേഖ ചോദിച്ചപ്പോൾ കയ്യിൽ കമ്പനി രേഖകൾ ഇല്ല.'), ('V', 'V', 'നേഹ, രജിസ്ട്രേഷൻ തീരാതെ ഡാറ്റ റൂം ഉണ്ടാക്കാൻ പറ്റുമോ?'), ('A', 'A', 'രജിസ്ട്രേഷൻ ഇല്ലാത്ത കമ്പനിയുടെ ഡാറ്റ റൂം സ്വീകരിക്കില്ല.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'രജിസ്ട്രേഷൻ ആദ്യം.\nപിന്നെ ഡാറ്റ റൂം.', topics.CTAS['dr'][0], theme='crm',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ തീരാതെ ഡാറ്റ റൂം ഉണ്ടാക്കാൻ നോക്കിയാൽ പണി കിട്ടും. ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?',
 cap_en='Trying to make a data room without company registration causes trouble. Have you faced this?',
 cap_mg='Kompani registration theerathe data room undakkan nokkiyaal pani kittum. Ith ningal neerittundō?')

duo('drd182', 'raising_first', 'B', 'library', 'ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂം\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'അനൂപേ, ആദ്യ റൗണ്ടല്ലേ, ഫോൾഡർ ഒന്നും വേണ്ടെന്ന് വെച്ചു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നെ എന്ത് വെച്ചാണ് ഇൻവെസ്റ്റർ വിലയിരുത്തുന്നത്?'), ('A', 'A', 'ആദ്യ ഫണ്ടിംഗിനും കൃത്യമായ ഡാറ്റ റൂം അത്യാവശ്യമാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ആദ്യ റൗണ്ടായാലും\nരേഖകൾ വേണം.', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂം ആവശ്യമുണ്ടോ? പലരും ഇത് ഒഴിവാക്കാറുണ്ട്.',
 cap_en='Is a data room needed for the first funding? Many skip this.',
 cap_mg='Aadhya fundinginu data room avashyamundo? Palarum ith ozhivakkarundu.')

duo('drd183', 'loan_dd', 'B', 'rooftop', 'ബാങ്ക് ലോണിന് ഡാറ്റ റൂം\nവേണമെന്ന് പറഞ്ഞപ്പോൾ', [('A', 'wide', 'ശ്യാമേ, ബാങ്കിൽ ലോണിന് കൊടുത്തപ്പോൾ രേഖകൾ മുഴുവൻ ചിതറി.'), ('V', 'V', 'ആര്യേ, ബാങ്ക് ഡ്യൂ ഡിലീജൻസിന് എന്ത് നൽകും?'), ('A', 'A', 'ബാങ്കുകൾക്കും എൻബിഎഫ്സികൾക്കും ഡാറ്റ റൂം പരിശോധനയുണ്ട്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ബാങ്ക് ലോണിനും\nഡാറ്റ റൂം വേണം.', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് ഡാറ്റ റൂം വേണമെന്ന് പറഞ്ഞപ്പോൾ എന്ത് ചെയ്യണം എന്നറിയാമോ?',
 cap_en='Know what to do when a bank loan requires a data room?',
 cap_mg='Bank loaninu data room venam ennu paranjaal enth cheyyanam ennu ariyamo?')
