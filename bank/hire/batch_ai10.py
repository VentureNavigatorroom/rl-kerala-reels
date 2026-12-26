# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hxd078', 'first_employee', 'B', 'office', 'ആദ്യത്തെ ജീവനക്കാരന് നിയമന ഉത്തരവ്\nനൽകിയോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ ആളെ ജോടിക്കു എടുത്തു.'), ('V', 'V', 'നേഹ, പേപ്പർ വർക്ക് ഒന്നും ചെയ്തില്ല.'), ('A', 'A', 'നിയമപ്രകാരം നിയമന ഉത്തരവ് നിർബന്ധമാണ്.'), ('V', 'wide', 'രേഖകൾ കൃത്യമാക്കുക.')],
 'നിയമനങ്ങൾ\nവ്യക്തമാകട്ടെ', topics.CTAS['hire'][0], theme='faq',
 cap_ml='പുതിയ ജീവനക്കാരനെ എടുക്കുമ്പോൾ നിയമന ഉത്തരവ് നൽകേണ്ടത് അത്യാവശ്യമാണ്. തൊഴിൽ നിയമങ്ങൾ അനുസരിച്ച് ഇത് നിർബന്ധമാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് പാലിക്കുന്നുണ്ടോ?',
 cap_en='Hiring your first employee? An appointment letter is mandatory under labor codes for every staff member.',
 cap_mg='ആദ്യത്തെ ജീവനക്കാരനെ എടുക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുന്നത് നിർബന്ധമാണ്.')

duo('hxd079', 'shop_staff', 'B', 'metro', 'കടയിൽ ജോലി സമയം കൃത്യമാണോ?', [('A', 'wide', 'കിരണേ, കടയിലെ സ്റ്റാഫ് സമയം തെറ്റി വരുന്നു.'), ('V', 'V', 'അഞ്ജലീ, എങ്ങനെ ഇത് ശരിയാക്കും?'), ('A', 'A', 'ജോലി സമയവും ഉത്തരവാദിത്തങ്ങളും എഴുതി നൽകുക.'), ('V', 'wide', 'കൃത്യത പാലിക്കാൻ നിയമങ്ങൾ സഹായിക്കും.')],
 'കൃത്യത\nഉണ്ടാകട്ടെ', topics.CTAS['hire'][1], theme='crm',
 cap_ml='കടയിലെ സ്റ്റാഫിന്റെ ജോലി സമയവും ഉത്തരവാദിത്തങ്ങളും കൃത്യമായി വ്യവസ്ഥ ചെയ്യണം. ഇത് സംബന്ധിച്ച് നിങ്ങളുടെ സംശയങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Set clear work hours and duties for your shop staff to avoid daily operational confusion.',
 cap_mg='കടയിലെ സ്റ്റാഫിന്റെ ജോലി സമയവും ഉത്തരവാദിത്തങ്ങളും കൃത്യമായി വ്യവസ്ഥ ചെയ്യണം.')

duo('hxd080', 'tech_hire', 'B', 'rooftop', 'ടെക് ജീവനക്കാരെ എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ശ്യാമേ, നല്ലൊരു ഡെവലപ്പറെ ആവശ്യമുണ്ട്.'), ('V', 'V', 'ആര്യേ, ഇന്റർവ്യൂവിൽ എന്ത് ചോദിക്കണം?'), ('A', 'A', 'അവർ ചെയ്ത കാര്യങ്ങളെക്കുറിച്ച് ചോദിക്കുക.'), ('V', 'wide', 'ഒരു ചെറിയ പ്രാക്ടിക്കൽ ടാസ്ക് നൽകാം.')],
 'കഴിവ്\nതിരിച്ചറിയുക', topics.CTAS['hire'][0], theme='new',
 cap_ml='ടെക് ജീവനക്കാരെ തിരഞ്ഞെടുക്കുമ്പോൾ മുൻപ് ചെയ്ത പ്രോജക്റ്റുകളെക്കുറിച്ചും ചെറിയ പ്രാക്ടിക്കൽ ടാസ്കുകളെക്കുറിച്ചും ചോദിക്കുക.',
 cap_en='Hiring tech talent? Ask about what they actually built and test their skills with a short task.',
 cap_mg='ടെക് ജീവനക്കാരെ തിരഞ്ഞെടുക്കുമ്പോൾ മുൻപ് ചെയ്ത പ്രോജക്റ്റുകളെക്കുറിച്ച് ചോദിക്കുക.')

duo('hxd082', 'hiring_mistake', 'A', 'home', 'പശ്ചാത്തല പരിശോധനയ്ക്ക് അനുവാദം\nവേണോ?', [('A', 'wide', 'അരുണേ, പുതിയ ആളിന്റെ വിവരങ്ങൾ അന്വേഷിക്കണം.'), ('V', 'V', 'സ്നേഹേ, നേരെ വിളിച്ചു ചോദിക്കാമോ?'), ('A', 'A', 'എഴുതി തയ്യാറാക്കിയ സമ്മതം വാങ്ങണം.'), ('V', 'wide', 'നിയമപ്രകാരം മാത്രമേ പരിശോധന പാടുള്ളൂ.')],
 'നിയമങ്ങൾ\nപാലിക്കുക', topics.CTAS['hire'][0], theme='crm',
 cap_ml='ഉദ്യോഗാർത്ഥിയുടെ പശ്ചാത്തലം പരിശോധിക്കുമ്പോൾ അവരുടെ എഴുതിയുള്ള സമ്മതം വാങ്ങിയിരിക്കണം.',
 cap_en='Always get written consent from candidates before running background checks.',
 cap_mg='ഉദ്യോഗാർത്ഥിയുടെ പശ്ചാത്തലം പരിശോധിക്കുമ്പോൾ അവരുടെ എഴുതിയുള്ള സമ്മതം വാങ്ങിയിരിക്കണം.')

desk('hxk004', 'hiring_mistake', 'A', 'ജീവനക്കാരെ നിയമിക്കുമ്പോൾ\nഅബദ്ധം പറ്റുമോ?', [('W', 'wide', 'സത്യം പറ, പുതിയ ജീവനക്കാരെ നിയമിക്കുമ്പോൾ ഞാൻ വലിയ അബദ്ധം വരുത്തുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ തെറ്റായ രീതിയിൽ ആളെ തിരഞ്ഞെടുത്താൽ പണി കിട്ടും.'), ('W', 'close', 'പിന്നെ എന്താണ് ശരിയായ വഴി?'), ('K', 'panel:chat', 'രാഹുൽ എല്ലാവരോടും ഒരേ ചോദ്യങ്ങൾ ചോദിച്ചു നോക്കിക്കൊണ്ടിരുന്നു.'), ('K', 'panel:docs', 'അതിന് ഒപ്പം ജോലി സംബന്ധമായ ഒരു ചെറിയ ടാസ്കും ചെയ്തു നോക്കാൻ കൊടുത്തു.'), ('W', 'think:idea', 'ഭാവിയിൽ എന്ത് ചെയ്യുമെന്ന് ചോദിച്ചാൽ പോരെ?'), ('K', 'panel:tick', 'അല്ല, മുൻപ് അവർ എന്ത് ചെയ്തു എന്ന് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('K', 'panel:shield', 'ബാക്ക്ഗ്രൗണ്ട് ചെക്ക് നടത്തുമ്പോൾ ഉദ്യോഗാർത്ഥിയുടെ എഴുതിയ സമ്മതം വേണം.'), ('W', 'gag:papers', 'ഞാൻ ഇനി നിയമനത്തിൽ കൃത്യമായ രീതി പാലിക്കാം!'), ('K', 'wide', 'ശരിയായ ചോദ്യങ്ങളും പ്രാക്ടിക്കൽ ടാസ്കും നല്ല ആളെ കിട്ടാൻ സഹായിക്കും.')],
 'മുൻകാല ജോലി പരിചയം ചോദിക്കൂ.\nഎഴുതിയ സമ്മതം വാങ്ങൂ.', topics.CTAS['hire'][1], example='രാഹുൽ', theme='new', opener='office',
 cap_ml='ജീവനക്കാരെ നിയമിക്കുമ്പോൾ അഭിമുഖത്തിൽ മുൻകാല ജോലി പരിചയവും ടാസ്കും പരിശോധിക്കുക. ബാക്ക്ഗ്രൗണ്ട് പരിശോധനയ്ക്ക് ഉദ്യോഗാർത്ഥിയുടെ സമ്മതം വാങ്ങുക. നിയമനത്തിൽ നിങ്ങൾ എന്തൊക്കെ ശ്രദ്ധിക്കാറുണ്ട്?',
 cap_en='Ask candidate about past work and practical tasks during hiring. Ensure written consent for background checks. What is your candidate evaluation strategy?',
 cap_mg='Jeevanakkare niyamikkumbol interview-il munkala joli parichayam parishodikkuka. Written consent mandatory aanu.')

desk('hxk005', 'first_employee', 'A', 'ജീവനക്കാർക്ക് നിയമനക്കത്ത്\nനിർബന്ധമാണോ?', [('W', 'wide', 'സത്യം പറ, ജീവനക്കാർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണോ?'), ('K', 'react:mouth', 'അതെ. പുതിയ തൊഴിൽ നിയമപ്രകാരം എല്ലാ ജീവനക്കാർക്കും ഇത് നൽകണം.'), ('W', 'close', 'നിയമനക്കത്തിൽ എന്തൊക്കെ കാര്യങ്ങളാണ് വ്യക്തമാക്കേണ്ടത്?'), ('K', 'panel:docs', 'അഞ്ജന തന്റെ സ്ഥാപനത്തിൽ ജോലിയും സമയവും ലെറ്ററിൽ വ്യക്തമാക്കി.'), ('K', 'panel:office', 'ശമ്പള രീതിയും റിപ്പോർട്ടിംഗ് വിവരങ്ങളും അതിൽ രേഖപ്പെടുത്തി.'), ('W', 'think:home', 'വാക്കാലുള്ള വാഗ്ദാനം മാത്രം നൽകിയാൽ പോരാ അല്ലേ?'), ('K', 'panel:scale', 'പോരാ. അലവൻസ് അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ വേതനത്തിൽ കൂടും.'), ('K', 'panel:certificate', 'ഒരേ ജോലിക്ക് ലിംഗഭേദമില്ലാതെ തുല്യ ശമ്പളവും നൽകണം.'), ('W', 'gag:shake', 'ഞാൻ ഉടൻ എല്ലാവർക്കും നിയമന ഉത്തരവ് തയ്യാറാക്കാം!'), ('K', 'react:laugh', 'കൃത്യമായ നിയമനക്കത്ത് സ്ഥാപനത്തിന് സുരക്ഷിതത്വമാണ്.'), ('W', 'close', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ!')],
 'നിയമനക്കത്ത് നൽകൂ\nവ്യവസ്ഥ വ്യക്തമാക്കൂ', topics.CTAS['hire'][1], example='അഞ്ജന', theme='faq', opener='docs',
 cap_ml='തൊഴിൽ നിയമങ്ങൾ അനുസരിച്ച് എല്ലാ ജീവനക്കാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടതുണ്ട്. അലവൻസുകൾ 50 ശതമാനത്തിൽ കൂടിയാൽ അത് വേതനത്തിൽ ഉൾപ്പെടും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ!',
 cap_en='Appointment letters are mandatory for all employees under the Labour Codes. Ensure pay details and roles are properly listed. Ask your questions in the comments!',
 cap_mg='Ella jeevanakkarkkum appointment letter nalkal nirbandham aanu. Ningalkku ithil enthu samshayam aanu? Comment cheyyu!')

