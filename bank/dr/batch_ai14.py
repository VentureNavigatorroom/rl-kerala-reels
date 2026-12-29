# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd103', 'raising_first', 'A', 'library', 'ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂം\nഎങ്ങനെ തയ്യാറാക്കണം?', [('A', 'wide', 'അനൂപേ, ആദ്യമായി ഫണ്ട് ചോദിക്കുമ്പോൾ എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇൻവെസ്റ്റർ ചോദിക്കുന്നത് എല്ലാം ഒറ്റ ഫോൾഡറിൽ വേണം.'), ('A', 'A', 'നിയമപരമായ രേഖകളും പ്രൊജക്ഷനും നിർബന്ധമായും വെക്കണം.'), ('V', 'wide', 'വ്യക്തമായ ഡാറ്റ റൂം ഉണ്ടെങ്കിൽ വിശ്വാസ്യത കൂടും.')],
 'കൃത്യമായ രേഖകൾ\nഫണ്ടിംഗ് എളുപ്പമാക്കും.', topics.CTAS['dr'][0], theme='new',
 cap_ml='ആദ്യ ഫണ്ടിംഗിനായി ഡാറ്റ റൂം ഒരുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Things to keep in mind while preparing a data room for the first funding. Share this with others.',
 cap_mg='First funding-kagi data room orukkumbol shraddhikkenda karyangal. Share this reel.')

duo('drd104', 'investor_asked', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ ഡാറ്റ റൂം\nപെട്ടെന്ന് ചോദിച്ചാൽ?', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ പെട്ടെന്ന് ഡാറ്റ റൂം ലിങ്ക് ചോദിച്ചു.'), ('V', 'V', 'ആര്യേ, കയ്യിൽ ഉള്ള രേഖകൾ എല്ലാം ചിതറിക്കിടക്കുകയാണ്.'), ('A', 'A', 'ആവശ്യമായ ഫയലുകൾ എല്ലാം ഒരു ഓൺലൈൻ ഫോൾഡറിൽ വേണം.'), ('V', 'wide', 'അവസാന നിമിഷം തപ്പിയാൽ റെഡ് ഫ്ലാഗ് വീഴും.')],
 'എപ്പോഴും റെഡിയായിരിക്കൂ,\nഅവസാന നിമിഷം ഓടരുത്.', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിക്കുമ്പോൾ കയ്യിൽ രേഖകൾ ഇല്ലെങ്കിൽ എന്ത് ചെയ്യും? കമന്റ് ചെയ്യൂ.',
 cap_en="What to do if you don't have records when an investor asks? Comment below.",
 cap_mg='Investor data room chodikkumbol kayyil records illengil enthu cheyyum? Comment cheyyu.')

duo('drd107', 'messy_docs', 'A', 'gym', 'ഡാറ്റ റൂമിലെ രേഖകൾ\nചിതറി കിടന്നാൽ?', [('A', 'wide', 'ജസ്റ്റിനേ, ഫയലുകൾ ഒക്കെ കയ്യിലുണ്ട്, പക്ഷേ ഒന്നിനും ഒരു ക്രമവുമില്ല.'), ('V', 'V', 'റിയാ, ഇൻവെസ്റ്റർ നോക്കുമ്പോൾ ഒന്നും പെട്ടെന്ന് കിട്ടുന്നില്ല.'), ('A', 'A', 'ഫോൾഡറുകളും ഉപഫോൾഡറുകളും തിരിച്ചു വേണം സൂക്ഷിക്കാൻ.'), ('V', 'wide', 'വ്യക്തത ഇല്ലാത്ത രേഖകൾ സംശയങ്ങൾ ഉണ്ടാക്കും.')],
 'കൃത്യമായ ക്രമം\nവിശ്വാസ്യത കൂട്ടും.', topics.CTAS['dr'][1], theme='crm',
 cap_ml='രേഖകൾ കൃത്യമായി സൂക്ഷിക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം? കമന്റ് ചെയ്യൂ.',
 cap_en='What to keep in mind to maintain records properly? Comment below.',
 cap_mg='Records krityamayi sookshikkan entokke shraddhikkanam? Comment cheyyu.')
