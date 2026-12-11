# hacks: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd006', 'idea_stage', 'B', 'home', 'സ്റ്റോക്ക് തീർത്ത്\nവലിയ കടലായോ?', [('A', 'wide', 'അരുണേ, ഉൽപ്പന്നം ഉണ്ടാക്കി വച്ചിട്ട് ആരും വാങ്ങുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, ആളുകളോട് ചോദിക്കാതെയാണോ സ്റ്റോക്ക് എടുത്തത്?'), ('A', 'A', '42 ശതമാനം ബിസിനസും പൂട്ടുന്നത് മാർക്കറ്റ് നീഡ് ഇല്ലാത്തതാണ്.'), ('V', 'wide', 'ആദ്യം കസ്റ്റമറോട് സംസാരിക്കൂ, പിന്നെ സാധനം വാങ്ങൂ.')],
 'കസ്റ്റമർ ചോദിക്കട്ടെ\nഎന്നിട്ട് തുടങ്ങൂ', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='ഉൽപ്പന്നം ഉണ്ടാക്കുന്നതിന് മുമ്പ് ആളുകൾക്ക് അത് ആവശ്യമുണ്ടോ എന്ന് ഉറപ്പാക്കണം. സിബി ഇൻസൈറ്റ്സ് പഠനപ്രകാരം 42 ശതമാനം സംരംഭങ്ങളും പൂട്ടുന്നത് ആവശ്യക്കാരില്ലാത്തതുകൊണ്ടാണ്. നിങ്ങളുടെ ബിസിനസ് ഐഡിയ ആളുകളോട് ചോദിച്ച് മനസ്സിലാക്കിയിട്ടുണ്ടോ?',
 cap_en='Before building or stocking up, ensure there is actual market demand. CB Insights study shows 42 percent of failed startups cited no market need as the main reason. Have you validated your business idea with real customers?',
 cap_mg='Ulppannam undakkunnathinu mumbu aalukalkku athu aavashyamundo enn urappakkanam. CB Insights padhanaprakaram 42 percent samrambhangalum poottunnathu aavashyakkarillathathukondaanu. Ningalude business idea aalukalodu chodichu manassilaakkittundo?')

duo('hkt008', 'student_founder', 'B', 'library', '3 കാര്യം:\nബിസിനസ് കാശ് സൂക്ഷിക്കാം', [('A', 'wide', 'അനൂപേ, ബാങ്ക് ബാലൻസ് പെട്ടെന്ന് തീർന്നുപോകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ക്യാഷ് ബഫർ എത്ര ദിവസത്തേക്ക് കൈയിലുണ്ട്?'), ('A', 'A', '29 ശതമാനം ബിസിനസും പൂട്ടുന്നത് ക്യാഷ് തീരുന്നതിനാലാണ്.'), ('V', 'wide', 'ആഴ്ചതോറും വരവുചെലവുകൾ കൃത്യമായി നോക്കൂ.')],
 'ക്യാഷ് ബഫർ വയ്ക്കൂ\nബിസിനസ് സുരക്ഷിതമാക്കൂ', topics.CTAS['hacks'][1], theme='tip',
 cap_ml='ജെപി മോർഗൻ ചേസ് ഇൻസ്റ്റിറ്റ്യൂട്ട് പഠനപ്രകാരം പകുതിയിലധികം ചെറുകിട ബിസിനസുകൾക്കും 27 ദിവസത്തെ ക്യാഷ് ബഫർ മാത്രമേ ഉള്ളൂ. സിബി ഇൻസൈറ്റ്സ് പഠനത്തിൽ 29 ശതമാനം തോൽവിക്കും കാരണം ക്യാഷ് തീരുന്നതാണ്. നിങ്ങളുടെ ബിസിനസിൽ എത്ര ദിവസത്തെ എമർജൻസി ഫണ്ടുണ്ട്?',
 cap_en='According to JPMorgan Chase Institute study, median small businesses hold only about 27 days of cash buffer. Running out of cash causes 29 percent of business failures per CB Insights. How many days of cash reserve do you keep?',
 cap_mg='JPMorgan Chase Institute padhanaprakaram cherukida businessukalkku 27 divasathuthe cash buffer maathramanu ullathu. Cash theerunnathaanu 29 percent tholvikku kaaranam. Ningalude businessil ethra divasathe reserve undu?')

duo('hkd009', 'freelancer', 'A', 'metro', 'പേഴ്സണൽ അക്കൗണ്ടിലാണോ\nബിസിനസ് പണം?', [('A', 'wide', 'കിരണേ, ബിസിനസ് കണക്കുകൾ എല്ലാം കൂട്ടിക്കുഴഞ്ഞു കിടക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ബിസിനസിന് വേറെ ബാങ്ക് അക്കൗണ്ട് തുടങ്ങിയില്ലേ?'), ('A', 'A', 'വേറെ അക്കൗണ്ട് വച്ചാൽ ടാക്സും കണക്കുകളും എളുപ്പമാകും.'), ('V', 'wide', 'ബിസിനസ് പണവും പേഴ്സണൽ പണവും വേർതിരിച്ചു സൂക്ഷിക്കൂ.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ബിസിനസിനായി പ്രത്യേക ബാങ്ക് അക്കൗണ്ട് ഉപയോഗിക്കുന്നത് സാമ്പത്തിക കാര്യങ്ങൾ വ്യക്തമായി സൂക്ഷിക്കാൻ സഹായിക്കും. ടാക്സ് ഓഡിറ്റും മറ്റ് കണക്കുകളും ലളിതമാക്കാൻ ഇത് അത്യാവശ്യമാണ്. പുതിയ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയക്കൂ.',
 cap_en='Keeping a separate business bank account keeps financial records clear and tax filing simple. It helps separate personal funds from company operations cleanly. Send this to a friend starting a business.',
 cap_mg='Businessinaayi prathyeka bank account upayogikkunnathu kaaryangal vyakthamayi sookshikkaan sahaayikkum. Tax filing ithinaal eluppamaakum. Puthiya business thudangunna koottukaaranu ithu ayakyoo.')
