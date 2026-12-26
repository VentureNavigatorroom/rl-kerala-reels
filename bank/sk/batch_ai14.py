# sk: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('md123', 'kerala_registered', 'A', 'library', 'കമ്പനി രജിസ്ട്രേഷന് എന്തെല്ലാം\nരേഖകളാണ് വേണ്ടത്?', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനി തുടങ്ങാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യം തിരിച്ചറിയൽ രേഖകളും വിലാസവും ഉറപ്പാക്കണം.'), ('A', 'A', 'MCA പോർട്ടൽ വഴി പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയോ എൽഎൽപിയോ രജിസ്റ്റർ ചെയ്യാം.'), ('V', 'wide', 'ശരിയായ രേഖകൾ ഉണ്ടെങ്കിൽ നടപടികൾ വേഗത്തിലാക്കാം.')],
 'രേഖകൾ കൃത്യമായാൽ\nതടസ്സങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['sk'][0], theme='crm',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ നടപടികൾ എളുപ്പമാക്കാൻ ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണെന്ന് അറിയുക.',
 cap_en='Know the essential documents needed to register your new company easily.',
 cap_mg='Company registration documents enthellokkeyanu ennariyaam.')

duo('mt125', 'campus', 'B', 'classroom', '3 കാര്യം: സ്റ്റാർട്ടപ്പ് ആശയങ്ങൾ\nവിജയിപ്പിക്കാൻ', [('A', 'wide', 'ആദർശേ, പഠനകാലത്ത് തന്നെ സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ആദ്യം വിപണിയിലെ ആവശ്യം എന്താണെന്ന് കണ്ടെത്തണം.'), ('A', 'A', 'ഒരു ലളിതമായ പ്രൊട്ടോടൈപ്പ് തയ്യാറാക്കി ഉപഭോക്താക്കളെ കാണിക്കുക.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ KSUM പോർട്ടലിൽ അപേക്ഷിക്കുക.')],
 'ആശയങ്ങൾ വ്യക്തമായാൽ\nവിജയം ഉറപ്പിക്കാം', topics.CTAS['sk'][0], theme='tip',
 cap_ml='ക്യാമ്പസ് കാലത്ത് തന്നെ സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്കായി ചില പ്രധാന ടിപ്പുകൾ.',
 cap_en='Great tips for students planning to launch a startup during campus days.',
 cap_mg='Campus startup thudangAn aagrahikkunnavarkku ee tip sradhikkuka.')

duo('md126', 'women_founder', 'B', 'metro', 'വനിതാ സംരംഭകർക്ക്\nഅറിയേണ്ട പ്രധാന വിവരങ്ങൾ', [('A', 'wide', 'കിരണേ, സ്വന്തമായി ഒരു സംരംഭം തുടങ്ങാൻ ആഗ്രഹിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഏത് തരത്തിലുള്ള രജിസ്ട്രേഷനാണ് എനിക്ക് അനുയോജ്യം?'), ('A', 'A', 'ബിസിനസിന്റെ സ്വഭാവത്തിനനുസരിച്ച് പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ എൽഎൽപി തിരഞ്ഞെടുക്കാം.'), ('V', 'wide', 'സർക്കാർ പോർട്ടലുകൾ വഴി എളുപ്പത്തിൽ രജിസ്റ്റർ ചെയ്യാം.')],
 'വനിതാ സംരംഭകർക്കായി\nപലവിധ സഹായങ്ങളുണ്ട്', topics.CTAS['sk'][0], theme='faq',
 cap_ml='വനിതാ സംരംഭകർക്കായി പുതിയ ബിസിനസ് രജിസ്ട്രേഷനെക്കുറിച്ചുള്ള പ്രധാന വിവരങ്ങൾ.',
 cap_en='Essential business registration details for women entrepreneurs starting out.',
 cap_mg='Vanitha samrambhakarukku vendi registration details.')

duo('md128', 'returnee', 'B', 'home', 'നാട്ടിൽ തിരിച്ചെത്തി\nബിസിനസ് തുടങ്ങുന്നവർക്ക്', [('A', 'wide', 'അരുണേ, നാട്ടിൽ പുതിയൊരു സംരംഭം തുടങ്ങാൻ ആലോചിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ആദ്യം എവിടെ നിന്നാണ് തുടക്കം കുറിക്കേണ്ടത്?'), ('A', 'A', 'ആവശ്യമായ ലൈസൻസുകളും രജിസ്ട്രേഷനുകളും മുൻകൂട്ടി ചെയ്യുക.'), ('V', 'wide', 'നിയമപരമായ എല്ലാ രേഖകളും കൃത്യമായി സൂക്ഷിക്കുക.')],
 'സുഹൃത്തുക്കൾക്ക് അയച്ചു\nനൽകൂ ഈ വിവരം', topics.CTAS['sk'][0], theme='new',
 cap_ml='നാട്ടിൽ പുതിയ ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു നൽകൂ.',
 cap_en='Send this reel to your friend who is planning to start a business back home.',
 cap_mg='Nattil business thudanguna koottukarkku ee reel ayachu kodukkuka.')

