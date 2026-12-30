# idea: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd289', 'marketplace_idea', 'B', 'office', 'ബിസിനസ് ആശയം ടെസ്റ്റ് ചെയ്യാൻ\nസോഷ്യൽ മീഡിയ ഉപയോഗിക്കാമോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് ആശയം ഉള്ളവർ ആദ്യം വെബ്സൈറ്റ് ഉണ്ടാക്കരുത്.'), ('V', 'V', 'നേഹ, പിന്നെ എങ്ങനെ കസ്റ്റമർ ആവശ്യപ്പെടുന്നത് അറിയും?'), ('A', 'A', 'ഇൻസ്റ്റാഗ്രാമിൽ പേജ് തുടങ്ങി നേരിട്ട് ഓർഡർ എടുക്കാം.'), ('V', 'wide', 'ആദ്യ ഓർഡറുകൾ സ്വയം കണക്റ്റ് ചെയ്ത് നോക്കൂ.')],
 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nഡിമാൻഡ് ടെസ്റ്റ് ചെയ്യൂ.', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ബിസിനസ് ആശയം മനസ്സിൽ വരുമ്പോൾ തന്നെ വലിയ ആപ്പോ വെബ്സൈറ്റോ നിർമ്മിക്കാൻ പണം ചെലവാക്കേണ്ടതില്ല. സോഷ്യൽ മീഡിയ വഴി നേരിട്ട് കസ്റ്റമേഴ്സിലേക്ക് എത്തി ആദ്യത്തെ കുറച്ച് ഓർഡറുകൾ കൈകൊണ്ട് ചെയ്തു നോക്കുക. യഥാർത്ഥ ആവശ്യക്കാർ ഉണ്ടോ എന്ന് ഉറപ്പുവരുത്താൻ ഈ വഴി സഹായിക്കുമോ?',
 cap_en='You do not need an app or website to validate your business idea. Test real demand on social media first by manually handling initial orders. Want to check your market demand?',
 cap_mg='Business aashayam ullavar aadhyam app undakkenda. Social media vazhi direct order eduthu test cheyyu. Ningalkku idhil enthengilum samshayam undo?')

duo('ivd290', 'career_switch', 'B', 'library', 'ജോലി രാജി വെക്കും മുൻപ്\nബിസിനസ് ടെസ്റ്റ് ചെയ്യണോ?', [('A', 'wide', 'അനൂപേ, ജോലി രാജി വെച്ച് ബിസിനസ് തുടങ്ങാൻ തിടുക്കം കൂട്ടരുത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, സൈഡ് പ്രൊജക്റ്റ് ആയി ആദ്യം ചെയ്തു നോക്കണോ?'), ('A', 'A', 'അതെ, ഒഴിവുസമയത്ത് ആദ്യം യഥാർത്ഥ ഓർഡറുകൾ എടുക്കൂ.'), ('V', 'wide', 'ലാഭവും ആവശ്യക്കാരും ഉറപ്പായ ശേഷം തീരുമാനിക്കാം.')],
 'ജോലി വിടും മുൻപ്\nഓർഡറുകൾ വന്നു തുടങ്ങട്ടെ.', topics.CTAS['idea'][0], theme='faq',
 cap_ml='സ്ഥിരവരുമാനമുള്ള ജോലി പെട്ടെന്ന് ഉപേക്ഷിച്ച് ബിസിനസിലേക്ക് ഇറങ്ങുന്നത് അപകടമാണ്. ഒഴിവുസമയങ്ങളിൽ ഒരു സൈഡ് പ്രൊജക്റ്റ് ആയി തുടങ്ങി യഥാർത്ഥ ഓർഡറുകൾ കിട്ടുന്നുണ്ടോ എന്ന് ഉറപ്പുവരുത്തുക. നിങ്ങളും ജോലി മാറി ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നുണ്ടോ?',
 cap_en='Do not quit your job in a hurry to start a business. Test your product as a side project and see if real orders come in. Are you planning to switch to business?',
 cap_mg='Joli raaji vechu business thudangan thidukkam vendam. Side project aayi test cheythu order urappakkoo. Ningalude aashayam enthanu?')

duo('ivd291', 'side_project', 'B', 'metro', 'ഒരു നിഷ് മാത്രം കൊണ്ട്\nതുടങ്ങേണ്ടത് എന്തുകൊണ്ട്?', [('A', 'wide', 'കിരണേ, ബിസിനസ് തുടങ്ങുമ്പോൾ ഒരേസമയം പല മേഖലകൾ നോക്കരുത്.'), ('V', 'V', 'അഞ്ജലീ, ആദ്യം ഒരു ചെറിയ വിഭാഗം മാത്രം ചെയ്യണോ?'), ('A', 'A', 'അതെ, ഒരു നിഷ് തിരഞ്ഞെടുത്ത് കസ്റ്റമർ ആവശ്യങ്ങൾ പഠിക്കണം.'), ('V', 'wide', 'ഫോക്കസ് ഉള്ളവർക്ക് കസ്റ്റമറെ കിട്ടാൻ എളുപ്പമാണ്.')],
 'പല കാര്യങ്ങൾ വേണ്ട\nഒരു നിഷ് മാത്രം.', topics.CTAS['idea'][1], theme='new',
 cap_ml='തുടക്കത്തിൽ തന്നെ ഒരുപാട് പ്രൊഡക്റ്റുകളോ സർവീസുകളോ നൽകാൻ ശ്രമിക്കുന്നത് പരാജയത്തിന് കാരണമാകാം. ഒരു പ്രത്യേക നിഷ് മാത്രം തിരഞ്ഞെടുത്ത് അതിലെ ആവശ്യക്കാരെ കണ്ടെത്തുകയാണ് സുരക്ഷിതമായ വഴി. നിങ്ങളുടെ ബിസിനസിന് അനുയോജ്യമായ നിഷ് ഏതാണ്?',
 cap_en='Focusing on one specific niche is safer than targeting multiple markets at once when starting a business. Have you identified your core target audience?',
 cap_mg='Business thudangumbol ore samayam pala kaaryangal cheyyathirikkoo. Oru niche mathram thiranjetukkoo. Ningalkku enthaanu samshayam?')

duo('ivd292', 'build_first', 'B', 'rooftop', 'സപ്ലയറാണോ കസ്റ്റമറാണോ\nകണ്ടെത്താൻ കൂടുതൽ പ്രയാസം?', [('A', 'wide', 'ശ്യാമേ, മാർക്കറ്റ്പ്ലേസ് ഐഡിയയിൽ ഏറ്റവും വലിയ പ്രയാസം എന്താണ്?'), ('V', 'V', 'ആര്യേ, സാധനം തരുന്ന സപ്ലയറെ കണ്ടെത്തലാണോ പ്രശ്നം?'), ('A', 'A', 'അല്ല, സ്ഥിരമായി വാങ്ങുന്ന കസ്റ്റമറെ കിട്ടാനാണ് പ്രയാസം.'), ('V', 'wide', 'ആദ്യം ആരാണ് പ്രയാസമെന്ന് സ്വയം ബോധ്യപ്പെടണം.')],
 'ഏതു വശമാണ് പ്രയാസം\nആദ്യം തിരിച്ചറിയൂ.', topics.CTAS['idea'][0], theme='crm',
 cap_ml='ഒരു മാർക്കറ്റ്പ്ലേസ് മോഡൽ തുടങ്ങുമ്പോൾ സപ്ലയർമാരെ കണ്ടെത്താനാണോ അതോ വാങ്ങാൻ കസ്റ്റമേഴ്സിനെ കിട്ടാനാണോ കൂടുതൽ ബുദ്ധിമുട്ട് എന്ന് ആദ്യമേ വ്യക്തമാകണം. യഥാർത്ഥ ഓർഡറുകൾ വഴി ഇത് സ്വയം ടെസ്റ്റ് ചെയ്യാം. നിങ്ങളുടെ ഐഡിയയിൽ ഏതാണ് വലിയ വെല്ലുവിളി?',
 cap_en='In a marketplace business model, check early whether finding reliable suppliers or getting buying customers is harder. Which side is more challenging for your venture?',
 cap_mg='Marketplace thudangumbol customer aano supplier aano prayaasam ennariyoo. Ningalude samshayangal comment cheyyoo.')

duo('ivd294', 'side_project', 'A', 'beach', 'ഉദ്യം രജിസ്ട്രേഷൻ മാറ്റി\nകമ്പനിയാക്കേണ്ടത് എപ്പോൾ?', [('A', 'wide', 'നിഖിലേ, ബിസിനസ് ടെസ്റ്റ് ചെയ്യാൻ ഉദ്യം രജിസ്ട്രേഷൻ മതിയോ?'), ('V', 'V', 'ദിവ്യേ, അതെ, സൗജന്യ ഉദ്യം രജിസ്ട്രേഷൻ മാത്രം എടുത്തു തുടങ്ങാം.'), ('A', 'A', 'വ്യക്തിഗത ബാധ്യത ഒഴിവാക്കാനും നിക്ഷേപകർക്കും കമ്പനിയാക്കാം.'), ('V', 'wide', 'വളർച്ചക്ക് അനുസരിച്ച് ഘട്ടംഘട്ടമായി മാറിയാൽ മതി.')],
 'തുടക്കം ഉദ്യമിൽ\nവളർച്ച കമ്പനിയിലേക്ക്.', topics.CTAS['idea'][0], theme='new',
 cap_ml='ഐഡിയ ടെസ്റ്റ് ചെയ്യുന്ന ഘട്ടത്തിൽ ആധാർ, പാൻ എന്നിവ ഉപയോഗിച്ച് ഉദ്യം പോർട്ടലിൽ സൗജന്യമായി രജിസ്റ്റർ ചെയ്യാം. എന്നാൽ ലിമിറ്റഡ് ലയബിലിറ്റിയും ഇൻവെസ്റ്റർ ഫണ്ടും വേണമെന്നു വരുമ്പോൾ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയാക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='You can start testing with a sole proprietorship using free Udyam registration, then transition to a private limited company for limited liability and investment. What questions do you have about this?',
 cap_mg='Thudakkathil free Udyam tharu. Valarchaykkathanusarichu company aakkoo. Ningaalkku idhil enthu samshayam aanulllathu? Comment cheyyoo.')

toon('ivx10', 'marketplace_idea', 'B', {'A': 'വിഷ്ണു', 'B': 'അപ്പൂപ്പൻ', 'C': 'മീര'}, 'വരുമാനം ഇല്ലെങ്കിലും\nബിസിനസിന്\nമൂല്യം കൂടുമോ?', [('A', 'അപ്പൂപ്പൻ പറഞ്ഞ പോലെ രജിസ്ട്രേഷൻ റെഡിയായി, പക്ഷെ വരുമാനം ഇല്ലാതെ വാല്യുവേഷൻ കിട്ടുമോ?'), ('B', 'പ്രൊജക്ഷൻ, മാർക്കറ്റ്, ബിസിനസ് മോഡൽ എന്നിവ നോക്കി വാല്യുവേഷൻ കണക്കാക്കാം.'), ('A', 'ഇത് ആര് പറയും? ഒരു CA സർട്ടിഫിക്കറ്റ് മാത്രം മതിയോ?'), ('B', 'CA വാല്യുവേഷൻ സഹായിക്കും, ആവശ്യാനുസരണം രജിസ്റ്റേർഡ് വാല്യുവർമാരെ കാണേണ്ടി വരും.')],
 {'title': 'ഏർലി വാല്യുവേഷൻ', 'rows': [('ആധാരങ്ങൾ', 'പ്രൊജക്ഷൻ, മാർക്കറ്റ്'), ('ആര് നൽകുന്നു', 'CA അല്ലെങ്കിൽ വാല്യുവർ'), ('കാലാവധി', 'മാസങ്ങൾ മാത്രം')], 'total': ('ലക്ഷ്യം', 'ഇൻവെസ്റ്റർ മീറ്റിംഗ്')},
 ['വരുമാനം തുടങ്ങുന്നതിന് മുൻപ് ബിസിനസ് മോഡൽ നോക്കി വാല്യുവേഷൻ ചെയ്യാം.', 'ബിസിനസ് മാറുന്നതിന് അനുസരിച്ച് വാല്യുവേഷൻ പുതുക്കേണ്ടി വരും.'],
 'വാല്യുവേഷൻ ഒരു നിശ്ചിത\nതീയതിയിലേക്കാണ്. മാറ്റങ്ങൾ\nവരുമ്പോൾ അത് പുതുക്കണം.', topics.CTAS['idea'][1], mentor='B', series='വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്', ep=10, next='ജോലി വിട്ട് ബിസിനസ് തുടങ്ങാൻ തിടുക്കം കാണിക്കല്ലേ.', scene='shop', theme='new',
 cap_ml='വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്, എപ്പിസോഡ് 10: വരുമാനം ഇല്ലാത്ത സ്റ്റാർട്ടപ്പുകൾക്ക് എങ്ങനെയാണ് വാല്യുവേഷൻ നിശ്ചയിക്കുന്നത്? ബിസിനസ് മോഡലും മാർക്കറ്റും ഇതിൽ പ്രധാനമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് കാണാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Vishnu's Gift Box, episode 10: How is valuation determined for startups without revenue? Business model and market are key factors. What doubts do you have? Comment below, we will make reels for good questions. Follow to watch the next episode.",
 cap_mg='Vishnuvinte Gift Box, episode 10: Varumanam illatha startupukalkku enganeya valuation nishchayikkunnath? Business modelum marketum ithil pradhanam aanu. Ningalkku ithil enthu samshayam aanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum. Adutha episode kaanan follow cheyyu.')

