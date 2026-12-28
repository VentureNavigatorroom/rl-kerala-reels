# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd235', 'family_money', 'B', 'home', 'ബന്ധുക്കളിൽ നിന്ന് പൈസ\nവാങ്ങുമ്പോൾ ഇത് അറിയാമോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്ന് പണം തന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് നിക്ഷേപമായി മാറ്റാമോ?'), ('A', 'A', 'അതെ, സുഹൃത്തുക്കളിൽ നിന്നും കുടുംബത്തിൽ നിന്നുമുള്ള പണവും നിക്ഷേപമാണ്.'), ('V', 'wide', 'അതിനും ഷെയറും രേഖകളും വേണം.')],
 'കുടുംബ പണവും\nകണക്കിൽ വേണം', topics.CTAS['inv'][0], theme='crm',
 cap_ml='കുടുംബത്തിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ പണം വാങ്ങിയാലും അത് നിക്ഷേപമായി കണക്കാക്കി രേഖകൾ ഉണ്ടാക്കണം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Money from family and friends is also an investment that needs proper shares and documents.\nWhat are your doubts on this? Comment below and we will make a reel for good questions.',
 cap_mg='Kudumbathil nindo suhruthukkalil nindo panam vangiyalum athu nishedamayi kanakki rekhakal undakkanam.\nNingalkkal ithil enthu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('vd236', 'nri_investor', 'B', 'rooftop', 'എൻ.ആർ.ഐ നിക്ഷേപത്തിന്\nവിലമതിപ്പ് നിർബന്ധമാണ്', [('A', 'wide', 'ശ്യാമേ, ദുബായിൽ നിന്ന് ഫണ്ട് വന്നു.'), ('V', 'V', 'ആര്യേ, ഇത് എങ്ങനെ റിപ്പോർട്ട് ചെയ്യണം?'), ('A', 'A', 'വിലമതിപ്പ് റിപ്പോർട്ട് പ്രകാരം തുക വാങ്ങി എഫ്.സി-ജി.പി.ആർ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'മുപ്പത് ദിവസത്തിനകം ആർ.ബി.ഐയെ അറിയിക്കണം.')],
 'എൻ.ആർ.ഐ നിക്ഷേപത്തിന്\nകൃത്യമായ രേഖകൾ വേണം', topics.CTAS['inv'][1], theme='new',
 cap_ml='എൻ.ആർ.ഐ അല്ലെങ്കിൽ വിദേശ നിക്ഷേപങ്ങളിൽ ഫെയർ വാല്യൂ നോക്കി ആർ.ബി.ഐക്ക് റിപ്പോർട്ട് ചെയ്യണം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='For NRI or foreign investment, report to RBI based on fair value within thirty days.\nWhat are your doubts on this? Comment below and we will make a reel for good questions.',
 cap_mg='NRI allengil videsha nishedangalil fair value nokki RBIkku report cheyyanam.\nNingalkkal ithil enthu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('vd237', 'angel', 'B', 'library', 'ടേം ഷീറ്റ് ഒപ്പിട്ടാൽ\nഎന്തൊക്കെ ബാധകമാകും?', [('A', 'wide', 'അനൂപേ, ഞങ്ങൾ ടേം ഷീറ്റിൽ ഒപ്പിട്ടു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് പൂർണ്ണമായും നിയമപരമാണോ?'), ('A', 'A', 'ഇത് സാധാരണയായി നോൺ-ബൈൻഡിങ് ആണ്, എങ്കിലും ചില വ്യവസ്ഥകൾ ബാധകമാണ്.'), ('V', 'wide', 'രഹസ്യസ്വഭാവവും എക്സ്ക്ലൂസിവിറ്റിയും ഒപ്പിട്ട ഉടൻ ബാധകമാകും.')],
 'ടേം ഷീറ്റ് വ്യവസ്ഥകൾ\nശ്രദ്ധിച്ച് വായിക്കുക', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ടേം ഷീറ്റ് പൂർണ്ണമായി നിയമപരമല്ലെങ്കിലും രഹസ്യസ്വഭാവം പോലുള്ള കാര്യങ്ങൾ ഒപ്പിട്ട ഉടൻ ബാധകമാണ്.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='A term sheet is mostly non binding except for confidentiality and exclusivity clauses.\nWhat are your doubts on this? Comment below and we will make a reel for good questions.',
 cap_mg='Term sheet pooramayi niyamaparamallengilum rahasyaswabhavam polulla karyangal oppitta udan badhakamanu.\nNingalkkal ithil enthu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('vd238', 'cofounder_split', 'B', 'metro', 'ഷെയർഹോൾഡേഴ്സ് കരാർ\nഎപ്പോൾ കമ്പനിക്ക് ബാധകം?', [('A', 'wide', 'കിരണേ, ഞങ്ങൾ തമ്മിൽ കരാർ ഒപ്പിട്ടു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് കമ്പനിയെ ബാധിക്കുമോ?'), ('A', 'A', 'അത് ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ എഴുതിച്ചേർത്താൽ മാത്രമേ കമ്പനിക്ക് ബാധകമാകൂ.'), ('V', 'wide', 'അതിന് ചട്ടങ്ങളിൽ ഭേദഗതി വരുത്തണം.')],
 'കരാർ ചട്ടങ്ങളിൽ\nഉൾപ്പെടുത്തുക', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ഷെയർഹോൾഡേഴ്സ് കരാറിലെ അവകാശങ്ങൾ കമ്പനിയെ ബാധിക്കണമെങ്കിൽ അത് ആർട്ടിക്കിൾസിൽ മാറ്റണം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Shareholders agreement rights bind the company only if written into the Articles of Association.\nWhat are your doubts on this? Comment below and we will make a reel for good questions.',
 cap_mg='Shareholders agreementile avakasangal kompaniyeyu badhikkanamengil athu articlesil mattanam.\nNingalkkal ithil enthu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('vd239', 'founder_raising', 'B', 'office', 'പ്രൈവറ്റ് പ്ലേസ്മെന്റിൽ\nപണം എങ്ങനെ ഉപയോഗിക്കണം?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങൾക്ക് നിക്ഷേപ തുക കിട്ടി.'), ('V', 'V', 'നേഹ, ഇന്ന് തന്നെ അത് ചെലവാക്കാമോ?'), ('A', 'A', 'ഇല്ല, പി.എേസ്-3 ഫയൽ ചെയ്യുന്നത് വരെ ഈ പണം ഉപയോഗിക്കാൻ പാടില്ല.'), ('V', 'wide', 'അലോട്ട്മെന്റ് കഴിഞ്ഞ് കൃത്യമായി രേഖകൾ സമർപ്പിക്കണം.')],
 'രേഖകൾ സമർപ്പിച്ച ശേഷം\nമാത്രം പണം ഉപയോഗിക്കുക', topics.CTAS['inv'][1], theme='new',
 cap_ml='പ്രൈവറ്റ് പ്ലേസ്മെന്റ് വഴി കിട്ടിയ പണം പി.എേസ്-3 ഫയൽ ചെയ്യുന്നത് വരെ തൊടാൻ പാടില്ല.\nഈ റീൽ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do not use private placement money until PAS-3 is filed.\nSend this reel to your friend who is starting a business.',
 cap_mg='Private placement vazhi kittiya panam PAS-3 file cheyyunnathe vare thodan padilla.\nEe reel business thudangunna ningalude koottukaran ayachu kodukku.')
