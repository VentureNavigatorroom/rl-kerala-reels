# room: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rmd018', 'investor_ready', 'B', 'office', 'ഇൻവെസ്റ്റർ ചോദിച്ച 3 വർഷത്തെ\nപ്രോഫിറ്റ് ഷീറ്റ്', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ ചോദിച്ച 3 വർഷത്തെ പ്രോഫിറ്റ് ഷീറ്റ്'), ('V', 'V', 'നേഹ, അത് വാട്സാപ്പിൽ പരതി നടക്കുകയാണോ?'), ('A', 'A', 'എല്ലാ രേഖകളും ഒരിടത്ത് സൂക്ഷിക്കാൻ ഒരു ഓൺലൈൻ റൂം നോക്കൂ.'), ('V', 'wide', 'കൃത്യസമയത്ത് രേഖകൾ കിട്ടാൻ റൂം സഹായിക്കും.')],
 'രേഖകൾ നഷ്ടപ്പെടാതെ\nസൂക്ഷിക്കൂ', topics.CTAS['room'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർ രേഖകൾ ചോദിക്കുമ്പോൾ വാട്സാപ്പിൽ പരതി സമയം കളയേണ്ടി വരാറുണ്ടോ? എല്ലാ കമ്പനി രേഖകളും ഒരിടത്ത് സൂക്ഷിക്കാം.',
 cap_en='Struggling to find documents when investors ask? Keep everything organized in one place.',
 cap_mg='Investors documents chodikkumbol whatsapp-il parathi samayam kalayunundo? Ellam oridam sookshikkam.')

duo('rmd019', 'loan_ready', 'A', 'rooftop', 'ബാങ്ക് ലോണിനായി ജിഎസ്ടി ഫയലിംഗ്\nതപ്പിയപ്പോൾ', [('A', 'wide', 'ശ്യാമേ, ബാങ്ക് ലോണിനായി ജിഎസ്ടി ഫയലിംഗ് തപ്പിയപ്പോൾ'), ('V', 'V', 'ആര്യേ, പാസ്വേഡ് മറന്നുപോയോ?'), ('A', 'A', 'ആവശ്യമായ ഫയലുകൾ എല്ലാം ഒരു ഡിജിറ്റൽ റൂമിൽ സൂക്ഷിക്കുക.'), ('V', 'wide', 'ബാങ്ക് ആവശ്യപ്പെടുമ്പോൾ നിമിഷങ്ങൾക്കകം എടുക്കാം.')],
 'ലോൺ നടപടികൾ\nഎളുപ്പമാക്കൂ', topics.CTAS['room'][0], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് ആവശ്യമായ രേഖകൾ സമയത്ത് കിട്ടാതെ ബുദ്ധിമുട്ടാറുണ്ടോ? കൃത്യമായ ഡിജിറ്റൽ സൂക്ഷ്മത വേണം.',
 cap_en='Need documents ready for bank loans? Keep your digital room updated.',
 cap_mg='Bank loan-inu avashyamulla രേഖകൾ samayath kittathe buddimuttundo? Digital room upayogikkuka.')

duo('rmd020', 'deadline_misser', 'A', 'library', 'കമ്പനി കംപ്ലയൻസ് ഡെഡ്\u200cലൈൻ\nകഴിഞ്ഞുപോയോ?', [('A', 'wide', 'അനൂപേ, കമ്പനി കംപ്ലയൻസ് ഡെഡ്\u200cലൈൻ കഴിഞ്ഞുപോയോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പിഴ ഒടുക്കേണ്ടി വരുമോ?'), ('A', 'A', 'ഓരോ തീയതിയും ഓർമ്മിപ്പിക്കാൻ റൂം നിങ്ങളെ സഹായിക്കും.'), ('V', 'wide', 'ഡെഡ്\u200cലൈൻ തെറ്റിക്കാതെ ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാം.')],
 'പിഴ ഒഴിവാക്കാൻ\nഡെഡ്\u200cലൈൻ ശ്രദ്ധിക്കൂ', topics.CTAS['room'][0], theme='new',
 cap_ml='കമ്പനി കംപ്ലയൻസ് തീയതികൾ മറന്നുപോകാറുണ്ടോ? കൃത്യസമയത്ത് ഓർമ്മപ്പെടുത്തലുകൾ ലഭിക്കാൻ റൂം നോക്കൂ.',
 cap_en='Never miss a compliance deadline again with proper reminders.',
 cap_mg='Compliance dates marannu pokarundo? Samayathu ormപ്പെടുത്തലുകൾ labhikkam.')

duo('rmd021', 'paper_chaos', 'A', 'home', 'മേശപ്പുറത്ത് ചിതറിക്കിടക്കുന്ന\nകമ്പനി ഫയലുകൾ', [('A', 'wide', 'അരുണേ, മേശപ്പുറത്ത് ചിതറിക്കിടക്കുന്ന കമ്പനി ഫയലുകൾ'), ('V', 'V', 'സ്നേഹേ, ആവശ്യത്തിന് കിട്ടുന്നില്ലേ?'), ('A', 'A', 'എല്ലാ പേപ്പറുകളും സ്കാൻ ചെയ്ത് ഓൺലൈൻ റൂമിൽ വെക്കൂ.'), ('V', 'wide', 'ഏത് സമയത്തും എവിടെനിന്നും എടുത്തു നോക്കാം.')],
 'പേപ്പർ നഷ്ടപ്പെടാതെ\nസൂക്ഷിക്കൂ', topics.CTAS['room'][0], theme='crm',
 cap_ml='മേശപ്പുറത്ത് ഫയലുകൾ ചിതറിക്കിടന്ന് ആവശ്യസമയത്ത് കിട്ടാതെ വിഷമിക്കാറുണ്ടോ? ഡിജിറ്റൽ റൂം ഉപയോഗിക്കൂ.',
 cap_en='Tired of scattered paper files? Move to a digital room.',
 cap_mg='Files chitharikkidannu avashyasamayath kittathirikkarundo? Digital roomil sookshikkam.')

duo('rmd022', 'investor_ready', 'A', 'metro', 'ഗ്രാന്റ് ഓഫീസർ ആവശ്യപ്പെട്ട പ്രധാന\nരേഖകൾ', [('A', 'wide', 'കിരണേ, ഗ്രാന്റ് ഓഫീസർ ആവശ്യപ്പെട്ട പ്രധാന രേഖകൾ'), ('V', 'V', 'അഞ്ജലീ, കയ്യിൽ റെഡിയാണോ?'), ('A', 'A', 'ചെക്ക്ലിസ്റ്റ് ഉപയോഗിച്ച് എന്തൊക്കെ കുറവുണ്ടെന്ന് നോക്കാം.'), ('V', 'wide', 'ഓഫീസർ ചോദിക്കുമ്പോൾ ഒട്ടും പേടിക്കേണ്ടി വരില്ല.')],
 'ഗ്രാന്റ് ലഭിക്കാൻ\nരേഖകൾ റെഡിയാക്കൂ', topics.CTAS['room'][0], theme='faq',
 cap_ml='ഗ്രാന്റ് അപേക്ഷയ്ക്ക് ആവശ്യമായ രേഖകൾ കയ്യിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കാൻ ഒരു ചെക്ക്ലിസ്റ്റ് വേണം.',
 cap_en='Keep your grant documents ready with a clear checklist.',
 cap_mg='Grant applications-nu avashyamulla രേഖകൾ checklist vechu parishodhikkuka.')

duo('rmd024', 'deadline_misser', 'B', 'office', 'ഓഡിറ്റ് സമയത്ത് മുക്കിയ മുങ്ങുന്ന\nകമ്പനി ഫയലുകൾ', [('A', 'wide', 'രാഹുലേ, ഓഡിറ്റ് സമയത്ത് മുക്കിയ മുങ്ങുന്ന കമ്പനി ഫയലുകൾ'), ('V', 'V', 'നേഹ, ആരാണ് ഇത് കൂട്ടിവെക്കുക?'), ('A', 'A', 'മാസം ചെറിയ തുകയ്ക്ക് എല്ലാ ഡോക്യുമെന്റുകളും ഒരിടത്ത് വെക്കാം.'), ('V', 'wide', 'സുഹൃത്തുക്കളെ ചേർത്താൽ ആദ്യ 2 മാസം സൗജന്യമായി നേടാം.')],
 'സുഹൃത്തുക്കൾക്കായി\nഇത് ഷെയർ ചെയ്യൂ', topics.CTAS['room'][0], theme='new',
 cap_ml='കമ്പനി രേഖകൾ കൃത്യസമയത്ത് കണ്ടെത്താൻ ബുദ്ധിമുട്ടുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Share this with a friend who struggles to keep company documents organized.',
 cap_mg='Company രേഖകൾ samayathu kandethan buddimuttunna friend-inu ithu ayachukodukku.')

desk('rmk001', 'investor_ready', 'A', 'ഇൻവെസ്റ്ററിന് വേണ്ട കമ്പനി രേഖകൾ\nകണ്ടില്ലെങ്കിൽ എന്ത് ചെയ്യും?', [('W', 'wide', 'ടീന, ഇൻവെസ്റ്റർ പെട്ടെന്ന് ഷെയർ സർട്ടിഫിക്കറ്റ് ചോദിച്ചാൽ ഞാൻ എന്ത് ചെയ്യും?'), ('K', 'react:mouth', 'പേടിക്കേണ്ട. ടീന കമ്പനി രേഖകൾ ഒരു ഓൺലൈൻ റൂമിൽ ഒതുക്കി വെച്ചു.'), ('W', 'close', 'എന്റെ ഫയലുകൾ വാട്സാപ്പിൽ പരതി സമയം കളയാനേ നേരമുള്ളൂ.'), ('K', 'panel:laptop', 'അവൾ ഇൻവെസ്റ്ററിനും ബാങ്കിനും വേണ്ട രേഖകൾ ഒരൊറ്റ ലിങ്കിൽ റെഡിയാക്കി.'), ('K', 'panel:tick', 'ഡെഡ്\u200cലൈൻ മുമ്പേ ഓർമ്മിപ്പിക്കാൻ ഒരു ചെക്ക്ലിസ്റ്റും അവൾ വെച്ചു.'), ('W', 'think:docs', 'എന്റെ ലാപ്ടോപ്പിലെ ചിതറിയ ഫയലുകൾ ഒന്ന് ഒതുക്കി വെക്കാൻ പറ്റിയെങ്കിൽ!'), ('K', 'panel:shield', 'റൂം വെയ്റ്റ്\u200cലിസ്റ്റ് തുറന്നിട്ടുണ്ട്; 50 പേർ ചേർന്നാൽ റൂം തുടങ്ങും. മാസം 199 രൂപ.'), ('K', 'panel:search', 'വൈകിപ്പിക്കാതെ ഇപ്പോൾ തന്നെ ROOM എന്ന് കമന്റ് ചെയ്ത് ചേരൂ.'), ('W', 'gag:papers', 'എന്റെ ഫയലുകൾ എങ്ങോട്ട് പോയി എന്ന് നോക്കട്ടെ!'), ('K', 'react:laugh', 'സാരമില്ല, ഇപ്പോൾ ROOM എന്ന് കമന്റ് ചെയ്താൽ വെയ്റ്റ്\u200cലിസ്റ്റിൽ ചേരാം.')],
 'ബിസിനസ് രേഖകൾ സുരക്ഷിതം\nഎപ്പോഴും കൈയെത്തും ദൂരത്ത്', topics.CTAS['room'][0], example='ടീന', theme='faq', opener='docs',
 cap_ml='ഇൻവെസ്റ്റർമാർ രേഖകൾ ചോദിക്കുമ്പോൾ വാട്സാപ്പിൽ പരതി നടക്കേണ്ടി വരാറുണ്ടോ? എല്ലാ പ്രധാന രേഖകളും ഒരു ഓൺലൈൻ റൂമിൽ എങ്ങനെ സുരക്ഷിതമായി സൂക്ഷിക്കാം എന്ന് നോക്കൂ. റൂം വെയ്റ്റ്\u200cലിസ്റ്റിൽ ചേരാൻ ROOM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Struggling to find company documents when investors ask? Keep everything organized in one secure online room. Comment ROOM to join the waitlist.',
 cap_mg='നിക്ഷേപകർ രേഖകൾ ചോദിക്കുമ്പോൾ ടെൻഷൻ അടിക്കാറുണ്ടോ? റൂം വെയ്റ്റ്\u200cലിസ്റ്റിൽ ചേരാൻ ROOM എന്ന് കമന്റ് ചെയ്യൂ.')

