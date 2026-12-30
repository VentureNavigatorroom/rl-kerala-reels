# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd130', 'messy_docs', 'A', 'home', 'ഫയലുകൾ ചിതറി കിടന്നാൽ പ്രശ്നമാണ്', [('A', 'wide', 'അരുണേ, ഡാറ്റ റൂമിലെ രേഖകൾ അലങ്കോലമായാൽ.'), ('V', 'V', 'സ്നേഹേ, ഇൻവെസ്റ്റർ പരിശോധന മുടങ്ങും.'), ('A', 'A', 'പെൻഡിംഗ് ഫയലുകൾ റെഡ് ഫ്ലാഗ് ആണ്.'), ('V', 'wide', 'എല്ലാം സമയത്ത് അപ്ഡേറ്റ് ചെയ്യുക.')],
 'രേഖകളുടെ കൃത്യത\nവളരെ പ്രധാനമാണ്', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ഡാറ്റ റൂമിലെ രേഖകൾ ചിതറി കിടന്നാൽ എന്ത് സംഭവിക്കും? നിക്ഷേപകർ പരിശോധിക്കുന്ന പ്രധാന റെഡ് ഫ്ലാഗുകൾ ഏവ?',
 cap_en='What happens if your data room files are messy or incomplete? Learn how pending filings create red flags for investors.',
 cap_mg='Files ellam chithari kidakkukayanel data room parajayamakum. Ith engane thiruthuam?')

desk('drk001', 'raising_first', 'A', 'ഡാറ്റ റൂം തയ്യാറാക്കാൻ\nഎന്ത് ചെയ്യണം?', [('W', 'wide', 'ഡാറ്റ റൂം ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ ഫയലുകൾ വെക്കണം?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ അമല കമ്പനി രേഖകൾ എല്ലാം ശരിയാക്കി.'), ('W', 'close', 'ഇൻവെസ്റ്റർക്ക് കൊടുക്കാൻ ഏതൊക്കെ വേണം?'), ('K', 'panel:docs', 'ഇൻകോർപ്പറേഷൻ സർടിഫിക്കറ്റ്, എംഒഎ, പാൻ വെക്കണം.'), ('K', 'panel:growth', 'പിന്നെ ക്യാപ് ടേബിളും ഷെയർ രേഖകളും ഉൾപ്പെടുത്തണം.'), ('W', 'think:laptop', 'ബാങ്ക് സ്റ്റേറ്റ്മെന്റും പ്രൊജക്ഷനും വെക്കണോ?'), ('K', 'panel:bank', 'ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റും ബിസിനസ് പ്രൊജക്ഷനും വേണം.'), ('K', 'panel:notice', 'ജിഎസ്ടി റിട്ടേണും ആർഒസി ഫയലിങ്ങും പെൻഡിംഗ് പാടില്ല.'), ('W', 'gag:shake', 'ഇത്രയും രേഖകൾ ശരിയാക്കുമ്പോഴേക്കും തലവേദന എടുക്കും!'), ('K', 'react:laugh', 'ആദ്യം വേണ്ട പ്രധാന ഫയലുകൾ ഘട്ടമായി ഓർഗനൈസ് ചെയ്യൂ.'), ('W', 'close', 'ശരി, ഈ ലിസ്റ്റ് വെച്ച് ഞാൻ തുടങ്ങാം.')],
 'ഡാറ്റ റൂം സുരക്ഷിതം\nനിക്ഷേപകർക്ക് എളുപ്പമാകും', topics.CTAS['dr'][1], example='അമല', theme='faq', opener='notice',
 cap_ml='ഡാറ്റ റൂം തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന രേഖകൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Essential documents needed for your first funding data room setup.',
 cap_mg='ഫണ്ടിംഗ് ഡാറ്റ റൂം തയ്യാറാക്കുന്നത് എങ്ങനെയെന്ന് അറിയാം.')

