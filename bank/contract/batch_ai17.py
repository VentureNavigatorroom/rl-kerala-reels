# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd108', 'staff_contract', 'B', 'library', 'ജീവനക്കാരുടെ നിയമനത്തിൽ\nകരാർ നിർബന്ധമോ?', [('A', 'wide', 'അനൂപേ, സ്റ്റാഫ് പെട്ടെന്ന് ജോലി വിട്ടുപോയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഗ്രീഷ്മേ, നിയമന ഉത്തരവും തൊഴിൽ കരാറും നൽകേണ്ടത് ആവശ്യമാണ്.'), ('A', 'A', 'ശമ്പളം, ജോലി സമയം, രഹസ്യസ്വഭാവം എന്നിവ കരാറിൽ ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'കൃത്യമായ കൺസൾട്ടന്റ് കരാർ നിയമപരമായ പ്രശ്നങ്ങൾ കുറയ്ക്കും.')],
 'തൊഴിൽ കരാർ\nഇരുവർക്കും ആവശ്യം', topics.CTAS['contract'][0], theme='new',
 cap_ml='ജീവനക്കാരുമായി നിയമപരമായി ഉറപ്പുള്ള കരാർ ഉണ്ടാക്കുക.',
 cap_en='Ensure proper employment contracts are signed with every staff member.',
 cap_mg='Staffumayi proper employment contract undakkuka.')

duo('kcd110', 'freelance_service', 'B', 'metro', 'ഫ്രീലാൻസ് വർക്ക് ചെയ്യുമ്പോൾ\nകരാർ വേണോ?', [('A', 'wide', 'കിരണേ, സുഹൃത്തുക്കൾക്ക് ചെയ്യുമ്പോൾ കരാർ ചോദിക്കാൻ മടിയാണ്.'), ('V', 'V', 'അഞ്ജലീ, ജോലിയുടെ പരിധിയും പണവും മുൻകൂട്ടി എഴുതി വെക്കണം.'), ('A', 'A', 'ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി ആരുടെ കൈവശം എന്ന് വ്യക്തമാക്കണം.'), ('V', 'wide', 'വ്യക്തമായ ഡീൽ ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കും.')],
 'സ്കോപ്പ് വ്യക്തമാക്കുക\nസമാധാനം നേടുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ഫ്രീലാൻസ് വർക്കുകൾക്ക് കൃത്യമായ സർവീസ് കരാർ ഉപയോഗിക്കുക.',
 cap_en='Always use a service agreement for freelance works.',
 cap_mg='Freelance workinum service agreement vekkuka.')

duo('kcd112', 'vendor_deal', 'B', 'office', 'പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ\nകരാറുകൾ സൂക്ഷിക്കേണ്ടത് ആർക്ക്?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ വരുമ്പോൾ പഴയ കരാറുകൾ ചോദിക്കും.'), ('V', 'V', 'നേഹ, എല്ലാ പ്രധാന കസ്റ്റമർ വെണ്ടർ കരാറുകളും ഒരുമിച്ച് സൂക്ഷിക്കണം.'), ('A', 'A', 'ഡ്യൂ ഡിജിലിൻസ് സമയത്ത് കരാറുകൾ പരിശോധിക്കും.'), ('V', 'wide', 'കരാറുകളുടെ രജിസ്റ്റർ സൂക്ഷിക്കുന്നത് വലിയ ഗുണം ചെയ്യും.')],
 'കരാർ രജിസ്റ്റർ\nവളരെ അത്യാവശ്യം', topics.CTAS['contract'][1], theme='crm',
 cap_ml='ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to a friend who is starting a new business.',
 cap_mg='Puthiya business thudangunna friendinu ee reel ayachu kodukku.')

toon('kcx16', 'client_deal', 'B', {'A': 'ഡെയ്സി', 'B': 'അപ്പൂപ്പൻ', 'C': 'ടോമി'}, 'പേയ്മെന്റ് വൈകിയാൽ\nകരാർ സഹായിക്കുമോ?', [('A', 'ടോമി, വർക്ക് തീർന്നിട്ടും ക്ലയന്റ് പണം തരാൻ വൈകിയാൽ എന്ത് ചെയ്യും?'), ('C', 'അതിന് നമ്മൾ കരാറിൽ പേയ്മെന്റ് ടേംസ് വ്യക്തമായി എഴുതിയിരിക്കണം ഡെയ്സി.'), ('A', 'അപ്പൂപ്പേ, ഇതിൽ എന്തൊക്കെയാണ് പ്രധാനമായും ചേർക്കേണ്ടത്?'), ('B', 'പണം നൽകേണ്ട തീയതിയും രീതിയും കരാറിൽ വ്യക്തമായി ഉണ്ടായിരിക്കണം മോളേ.')],
 {'title': 'പേയ്മെന്റ് വ്യവസ്ഥകൾ', 'rows': [('തുക', 'വ്യക്തമായ കണക്ക്'), ('സമയം', 'കൃത്യമായ തീയതി'), ('രീതി', 'പേയ്മെന്റ് രീതി')], 'total': ('സുരക്ഷ', 'കൃത്യമായ കരാർ')},
 ['കരാറിൽ പേയ്മെന്റ് ടേംസ് കൃത്യമായി എഴുതുക.', 'പണം നൽകേണ്ട തീയതിയും രീതിയും മുൻകൂട്ടി നിശ്ചയിക്കുക.'],
 'പേയ്മെന്റ് വ്യവസ്ഥകൾ കരാറിൽ\nഉൾപ്പെടുത്തുക. വ്യാപാരികൾ ഇത്\nശ്രദ്ധിക്കുക.', topics.CTAS['contract'][0], mentor='B', series='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ', ep=16, next='അടുത്ത അപ്ഡേറ്റുകൾക്കായി ഫോളോ ചെയ്യുക', scene='shop', theme='faq',
 cap_ml='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ, എപ്പിസോഡ് 16: ക്ലയന്റുമായുള്ള കരാറിൽ പേയ്മെന്റ് ടേംസ് എങ്ങനെ എഴുതണം എന്ന് നോക്കാം. കൃത്യമായ തീയതിയും രീതിയും ചേர்ப்பത് എങ്ങനെയെന്ന് അറിയൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. ഫോളോ ചെയ്യൂ.',
 cap_en="Daisy's Studio Contract, episode 16: Learn how to include proper payment terms in your client contracts. Comment your questions below! Follow for more updates.",
 cap_mg='Daisy-ude studio karar, episode 16: Client-umayulla kararil payment terms engane ezhuthanam enn nokkam. Comment cheyyu, nalla chodyangalkku njangal reel cheyyum. Follow cheyyu.')

