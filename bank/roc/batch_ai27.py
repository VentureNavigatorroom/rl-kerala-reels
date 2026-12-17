# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd163', 'late_filer', 'B', 'metro', 'വൈകിയ ഓരോ ദിവസവും പിഴ കൂടുന്ന കാര്യം', [('A', 'wide', 'കിരണേ, കണക്കുകൾ സമർപ്പിക്കാൻ വൈകിയാൽ എന്താകും?'), ('V', 'V', 'അഞ്ജലീ, കുറച്ചു തുക പിഴ അടച്ചാൽ പോരെ?'), ('A', 'A', 'ദിവസം തോറും പിഴ കൂടിക്കൊണ്ടേയിരിക്കും.'), ('V', 'wide', 'ഇതിന് പ്രത്യേക പരിധി ഒന്നും നിശ്ചയിച്ചിട്ടില്ല.')],
 'വൈകുംതോറും പിഴ തുക\nവർദ്ധിച്ചുകൊണ്ടേയിരിക്കും', topics.CTAS['roc'][0], theme='crm',
 cap_ml='രേഖകൾ സമർപ്പിക്കാൻ വൈകിയാൽ ഉണ്ടാകുന്ന ബുദ്ധിമുട്ടുകൾ എന്തൊക്കെയാണ്? ഈ വീഡിയോ കണ്ടു നോക്കൂ.',
 cap_en='What happens if you delay submitting documents? Check out this video.',
 cap_mg='Rekhakal samarpikkan vaikiyal undakunna budhimuttukal enthennu ariyammo? Indha video kandu nokku.')

duo('rcd164', 'llp_owner', 'A', 'rooftop', 'എൽഎൽപി കമ്പനിയുടെ വാർഷിക കണക്കുകൾ', [('A', 'wide', 'ശ്യാമേ, നമ്മുടേത് എൽഎൽപി അല്ലേ, പിന്നെ എന്തിനാണ്?'), ('V', 'V', 'ആര്യേ, കമ്പനിയല്ലെങ്കിലും കണക്കുകൾ നൽകേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഫോം പതിനൊന്നും എട്ടും കൃത്യസമയത്ത് നൽകണം.'), ('V', 'wide', 'പൂജ്യം ഇടപാടാണെങ്കിലും ഈ നിയമം ബാധകമാണ്.')],
 'എൽഎൽപികൾക്കും ബാധകമാണ്\nവാർഷിക ഫയലിംഗ് നിയമങ്ങൾ', topics.CTAS['roc'][1], theme='faq',
 cap_ml='എൽഎൽപി സംരംഭങ്ങൾക്ക് വാർഷിക ഫയലിംഗ് ആവശ്യമാണോ? ഈ പോസ്റ്റ് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is annual filing required for LLPs? Send this post to your friends.',
 cap_mg='LLP samrambhangalkku varshika filing avashyamano? Indha post ungal nanbargalukku ayachu kodukku.')

duo('rct166', 'late_filer', 'A', 'classroom', '3 കാര്യം: കൃത്യസമയത്ത് ഫയലിംഗ് ചെയ്യാൻ', [('A', 'wide', 'ആദർശേ, കണക്കുകൾ സമർപ്പിക്കാൻ അവസാന നിമിഷം വരെ കാക്കരുത്.'), ('V', 'V', 'നിമ്മീ, പിന്നെ എപ്പോഴാണ് ഇതിനായി തയ്യാറെടുക്കേണ്ടത്?'), ('A', 'A', 'ആദ്യം തന്നെ ഓഡിറ്റർ വഴി കണക്കുകൾ തയ്യാറാക്കുക.'), ('V', 'wide', 'തീയതികൾ ഓർമ്മിക്കാൻ കലണ്ടറിൽ കുറിപ്പ് വെക്കുക.')],
 'മുൻകൂട്ടി തയ്യാറെടുക്കുക\nപിഴവുകൾ ഒഴിവാക്കുക', topics.CTAS['roc'][1], theme='tip',
 cap_ml='കൃത്യസമയത്ത് രേഖകൾ സമർപ്പിക്കാൻ സഹായിക്കുന്ന മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വീഡിയോ ആർക്കൊക്കെ അയച്ചു കൊടുക്കണമെന്ന് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Three things to help submit documents on time. Comment below who you should send this video to.',
 cap_mg='Krithyasamathu rekhakal samarpikkan sahakkunna moondru karyangal enthennu ariyammo? Comment below.')
