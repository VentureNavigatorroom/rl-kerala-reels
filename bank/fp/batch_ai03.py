# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd025', 'investor_pitch', 'A', 'office', 'നമ്പർ പെരുപ്പിച്ചു കാട്ടിയാൽ\nഇൻവെസ്റ്റർ വിശ്വസിക്കുമോ?', [('A', 'wide', 'രാഹുലേ, വലിയ കണക്കുകൾ കാണിച്ചാൽ എല്ലാവരും വീഴും എന്ന് കരുതരുത്.'), ('V', 'V', 'നേഹ, യഥാർത്ഥ ട്രാക്ഷനുമായി ബന്ധമില്ലാത്ത നമ്പറുകൾ വിശ്വാസ്യത തകർക്കും.'), ('A', 'A', 'കണക്കുകൾ റിയലിസ്റ്റിക് ആയിരിക്കണം, എങ്കിൽ മാത്രമേ വിലയുണ്ടാകൂ.'), ('V', 'wide', 'വിശ്വാസ്യതയാണ് ബിസിനസിന്റെ ഏറ്റവും വലിയ മൂലധനം.')],
 'റിയലിസ്റ്റിക് ആയ കണക്കുകൾ\nവിശ്വാസം ഉണ്ടാക്കും.', topics.CTAS['fp'][1], theme='faq',
 cap_ml='ഇൻവെസ്റ്ററുടെ മുന്നിൽ കണക്കുകൾ അവതരിപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? റിയലിസ്റ്റിക് ആയ പ്രൊജക്ഷനുകൾ എങ്ങനെ തയ്യാറാക്കാം? നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='How to present realistic financial projections to investors? What makes financial numbers trustworthy? Share your thoughts below.',
 cap_mg='Investors munnil projections vekkumbol enthellam shradhikkanam? Realistic aya numbers eppozhum nallathanu. Ningalude abhiprayam enthu?')

duo('fpd028', 'early_revenue', 'B', 'library', 'ആദ്യ വർഷത്തെ കണക്കുകൾ\nഎങ്ങനെ കാണിക്കണം?', [('A', 'wide', 'അനൂപേ, ആദ്യ വർഷം ഓരോ മാസത്തെയും വരവ് ചെലവുകൾ പ്രത്യേകം എഴുതണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, വരുമാനം ഉണ്ടാകുന്ന വഴികളും ചെലവുകളും കൃത്യമായി തിരിക്കണം.'), ('A', 'A', 'ബ്രേക്ക് ഈവൻ പോയിന്റ് എപ്പോഴാണെന്ന് മനസ്സിലാക്കാൻ ഇത് വേണം.'), ('V', 'wide', 'കേഷ് ഫ്ലോ കൃത്യമായി മനസ്സിലാക്കാൻ പ്രതിമാസ കണക്കുകൾ സഹായിക്കും.')],
 'പ്രതിമാസ കണക്കുകൾ\nവളർച്ചയെ കൃത്യമായി കാട്ടും.', topics.CTAS['fp'][1], theme='faq',
 cap_ml='ആദ്യ വർഷത്തെ പ്രൊജക്ഷൻ മാസം തോറും തയ്യാറാക്കുന്നത് എന്ത് കൊണ്ടാണ്? ഇത് ബിസിനസിന് എങ്ങനെ ഗുണം ചെയ്യും? കമന്റ് ചെയ്യൂ.',
 cap_en='Why should the first-year projection be done month-by-month? How does it help your business? Comment below.',
 cap_mg='First year projection month by month thayarakkunnathu enthu kondu thanne? Ithu businessinu engane gunam cheyyum? Comment cheyyu.')

duo('fpt029', 'pre_revenue', 'B', 'metro', '3 കാര്യം: പ്രൊജക്ഷനിൽ\nശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെ?', [('A', 'wide', 'കിരണേ, വരുമാന ഡ്രൈവർമാരായ കസ്റ്റമേഴ്സ്, പ്രൈസ്, ഗ്രോത്ത് എന്നിവ ഉൾപ്പെടുത്തുക.'), ('V', 'V', 'അഞ്ജലീ, ചെലവുകളും നിയമനങ്ങളും P&L സ്റ്റേറ്റ്മെന്റിൽ വ്യക്തമാക്കുക.'), ('A', 'A', 'കേഷ് ഫ്ലോയും ബ്രേക്ക് ഈവനും കൃത്യമായി കണക്കാക്കുക.'), ('V', 'wide', 'എഴുതി തയ്യാറാക്കിയ അനുമാനങ്ങൾ ഒപ്പം വെക്കുക.')],
 'കൃത്യമായ പ്രൊജക്ഷൻ\nവളർച്ചയ്ക്ക് അടിത്തറയാണ്.', topics.CTAS['fp'][1], theme='tip',
 cap_ml='ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ഓർക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='What are the key things to remember while making financial projections? Ask your doubts below.',
 cap_mg='Financial projections thayarakkumbol orkkanamulla mukhyapetta karyangal enthellam anu? Ningalude doubts thazhe chodikku.')

duo('fpd031', 'bank_loan', 'A', 'beach', 'മൂന്ന് വർഷത്തെ കണക്കുകൾ\nഎന്തുകൊണ്ട് ചോദിക്കുന്നു?', [('A', 'wide', 'നിഖിലേ, ബിസിനസിന്റെ ഭാവി വളർച്ച അറിയാനാണ് മൂന്ന് വർഷത്തെ കണക്ക്.'), ('V', 'V', 'ദിവ്യേ, ആദ്യ വർഷം ഓരോ മാസത്തെയും കണക്കുകൾ പരിശോധിക്കും.'), ('A', 'A', 'വരുമാനവും ചെലവുകളും കൃത്യമായ അനുമാനങ്ങളുടെ അടിസ്ഥാനത്തിൽ ആവണം.'), ('V', 'wide', 'റിയലിസ്റ്റിക് ആയ കണക്കുകൾ ആത്മവിശ്വാസം വർദ്ധിപ്പിക്കും.')],
 'ദീർഘകാല കണക്കുകൾ\nവളർച്ചയ്ക്ക് വഴിതെളിക്കും.', topics.CTAS['fp'][1], theme='faq',
 cap_ml='മൂന്ന് വർഷത്തെ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ ബാങ്കുകൾക്കും ഇൻവെസ്റ്റർമാർക്കും നൽകുന്ന സന്ദേശം എന്താണ്? താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='What does a 3-year financial projection convey to banks and investors? Comment below.',
 cap_mg='Moonu varshathe financial projection bankukalkkum investorskkum nalkunna sandesham enthanu? Comment cheyyu.')

