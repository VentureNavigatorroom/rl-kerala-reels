# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd049', 'raising_first', 'A', 'library', 'ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂം വേണം', [('A', 'wide', 'അനൂപേ, ആദ്യ റൗണ്ട് ഫണ്ടിംഗിന് ഡാറ്റ റൂം ആവശ്യമുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, തീർച്ചയായും, ഇൻവെസ്റ്റർമാർ രേഖകൾ പരിശോധിക്കാൻ അത് ചോദിക്കും.'), ('A', 'A', 'എംഒഎയും പാൻ കാർഡും ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്\u200cമെന്റും വേണം.'), ('V', 'wide', 'എല്ലാം ഒരുമിച്ച് വെച്ചാൽ പരിശോധന എളുപ്പമാകും.')],
 'ഫണ്ടിംഗ് ചർച്ചകൾക്ക്\nഡാറ്റ റൂം വേണം', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ആദ്യ ഫണ്ടിംഗിനായി ഡാറ്റ റൂം തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What are the key documents needed in your first funding data room?',
 cap_mg='First fundingayi data room tharakkumbol enthokke sradhikkanam?')

duo('drd050', 'investor_asked', 'A', 'rooftop', 'ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ലിങ്ക് ചോദിച്ചു', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ പെട്ടെന്ന് ഡാറ്റ റൂം ലിങ്ക് ചോദിച്ചു.'), ('V', 'V', 'ആര്യേ, കമ്പനിയുടെ എല്ലാ രേഖകളും ഇപ്പോഴും ചിതറിക്കിടപ്പാണ്.'), ('A', 'A', 'ടാക്സ് ഫയലിംഗും ഓഡിറ്റ് റിപ്പോർട്ടും ഒപ്പമുണ്ടായിരിക്കണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായാൽ പരിശോധന വേഗത്തിൽ തീരും.')],
 'കൃത്യമായ രേഖകൾ\nസമയം ലാഭിക്കും', topics.CTAS['dr'][1], theme='new',
 cap_ml='ഇൻവെസ്റ്റർമാർ ഡാറ്റ റൂം ചോദിക്കുമ്പോൾ എന്തൊക്കെ ഫോൾഡറുകൾ തയ്യാറാക്കണം എന്ന് നോക്കാം.',
 cap_en='What folders should be ready when investors ask for your data room?',
 cap_mg='Investor data room chodhikkumbol enthokke folders ready aakkanam?')

duo('drd051', 'selling_business', 'B', 'beach', 'ബിസിനസ് വിൽക്കുമ്പോൾ ഡാറ്റ റൂം', [('A', 'wide', 'നിഖിലേ, കമ്പനിയുടെ ഓഹരികൾ വിൽക്കാൻ ആലോചിക്കുന്നുവോ?'), ('V', 'V', 'ദിവ്യേ, വാങ്ങുന്നയാൾ ആദ്യം ചോദിക്കുന്നത് ഡാറ്റ റൂമാണ്.'), ('A', 'A', 'ഷെയർ ഹോൾഡർ കരാറും ക്യാപ് ടേബിളും നൽകണം.'), ('V', 'wide', 'സുതാര്യതയായാൽ ഡീൽ പെട്ടെന്ന് നടക്കും.')],
 'ബിസിനസ് കൈമാറാൻ\nസുതാര്യത വേണം', topics.CTAS['dr'][1], theme='new',
 cap_ml='ഒരു ബിസിനസ് വിൽക്കുമ്പോൾ അല്ലെങ്കിൽ ഓഹരികൾ കൈമാറുമ്പോൾ ഡാറ്റ റൂമിന്റെ പ്രാധാന്യം എന്താണ്?',
 cap_en='Why is a data room crucial when selling a business or transferring shares?',
 cap_mg='Oru business vilkkumbol data room ethra pradhamaamanu?')

duo('drd052', 'messy_docs', 'A', 'classroom', 'രേഖകൾ എല്ലാം ചിതറിക്കിടക്കുന്നു', [('A', 'wide', 'ആദർശേ, കമ്പനിയുടെ പത്രങ്ങളും രേഖകളും എവിടെയാണെന്ന് ഓർമ്മയില്ല.'), ('V', 'V', 'നിമ്മീ, ഇൻകോർപ്പറേഷൻ സർട്ടിഫിക്കറ്റും എംഒഎയും കണ്ടെത്താൻ ബുദ്ധിമുട്ടാണ്.'), ('A', 'A', 'ഓരോ രേഖയും കൃത്യമായി ഫോൾഡറുകളിലാക്കി വെക്കണം.'), ('V', 'wide', 'അടിയന്തര ആവശ്യങ്ങൾക്ക് ഇത് വളരെ അത്യാവശ്യമാണ്.')],
 'കൃത്യമായ സൂക്ഷ്മത\nപ്രശ്നങ്ങൾ ഒഴിവാക്കും', topics.CTAS['dr'][0], theme='crm',
 cap_ml='കമ്പനി രേഖകൾ കൃത്യമായി സൂക്ഷിച്ചില്ലെങ്കിൽ എന്ത് പ്രശ്നങ്ങളാണ് ഉണ്ടാവുക എന്ന് നോക്കാം.',
 cap_en='What issues arise if company documents are not organized properly?',
 cap_mg='Company documents sradhichu sookshichillengil enthellum prasnangal varum?')

duo('drt053', 'unregistered_dr', 'A', 'metro', '3 കാര്യം: ഡാറ്റ റൂം രേഖകൾ', [('A', 'wide', 'കിരണേ, ഡാറ്റ റൂമിൽ ഒഴിവാക്കാനാവാത്ത മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെ?'), ('V', 'V', 'അഞ്ജലീ, ഒന്ന്, ഇൻകോർപ്പറേഷൻ രേഖകളും പാൻ കാർഡും.'), ('A', 'A', 'രണ്ട്, ജിഎസ്ടി റിട്ടേണും ടാക്സ് ഫയലിംഗും.'), ('V', 'wide', 'മൂന്ന്, ഷെയർ റെക്കോർഡുകളും അഗ്രിമെന്റുകളും.')],
 'ഈ മൂന്ന് കാര്യം\nശ്രദ്ധയോടെ ചെയ്യൂ', topics.CTAS['dr'][1], theme='tip',
 cap_ml='ഡാറ്റ റൂമിൽ നിർബന്ധമായും ഉണ്ടായിരിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് രേഖകൾ ഏതൊക്കെയാണെന്ന് അറിയാമോ?',
 cap_en='Do you know the three mandatory document categories needed in a data room?',
 cap_mg='Data roomil നിര്\u200dബന്ധമായും വേണ്ട മൂന്ന് document categories ethaannu ariyo?')

