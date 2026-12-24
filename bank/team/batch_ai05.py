# team: written by a free AI (openrouter / google/gemma-4-26b-a4b-it:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd045', 'hr_policy', 'A', 'office', 'ആപ്പിൻ്റേ വർക്കിംഗ് അവർസും\nലീവ് നിയമങ്ങളും എഴുതിയില്ലേ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫിന് ലീവ് എപ്പോൾ വേണമെന്ന് ചോദിക്കുമ്പോൾ എനിക്ക് അറിയില്ല.'), ('V', 'V', 'നേഹ, അതിന് ഒരു എച്ച്ആർ പോളിസി ഉണ്ടാക്കിയാൽ പോരെ?'), ('A', 'A', 'അവർക്കിംഗ് അവർസ്, ലീവ്, അറ്റൻഡൻസ് ഒക്കെ എഴുതി വെക്കണം.'), ('V', 'wide', 'എഴുതി വെച്ചാൽ മാത്രം മതി നിയമപ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')],
 'നിയമങ്ങൾ എഴുതി വെക്കുക\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['team'][0], theme='new',
 cap_ml='സ്റ്റാഫിന് ലീവ് കൊടുക്കുമ്പോൾ പ്രശ്നങ്ങൾ ഉണ്ടാകുന്നുണ്ടോ? കൃത്യമായ എച്ച്ആർ പോളിസി ബിസിനസ്സിൽ അത്യാവശ്യമാണ്. നിങ്ങളുടെ ബിസിനസ്സിൽ പോളിസി ഉണ്ടോ?',
 cap_en='Having unclear leave and working hour rules can cause issues. Always have written HR policies for your staff. Do you have a written policy?',
 cap_mg='Staffinu leave kodukkumpol prashnangal undakunnundo? Krithyamaya HR policy businessil athyavashyam aanu. Ningalude businessil policy undo?')

duo('wxd046', 'posh_ten', 'A', 'classroom', 'പത്ത് ജീവനക്കാരുണ്ടോ?\nപോഷ് നിയമം അറിയാമോ?', [('A', 'wide', 'ആദർശേ, പത്ത് പേർ ജോലി ചെയ്യുന്നുണ്ട്, പോഷ് നിയമം ബാധകമാണോ?'), ('V', 'V', 'നിമ്മീ, അതെ, പത്ത് പേർ ഉണ്ടെങ്കിൽ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധമാണ്.'), ('A', 'A', 'ഒരു സീനിയർ വുമനും പുറത്തുനിന്നൊരു മെമ്പറും വേണം.'), ('V', 'wide', 'ഇത് ചെയ്തില്ലെങ്കിൽ വലിയ പിഴ അടയ്ക്കേണ്ടി വരും.')],
 'കമ്മിറ്റി നിർബന്ധമാണ്\nപിഴ ഒഴിവാക്കാം', topics.CTAS['team'][0], theme='faq',
 cap_ml='പത്ത് അല്ലെങ്കിൽ അതിലധികം ജീവനക്കാരുള്ള സ്ഥാപനങ്ങളിൽ പോഷ് കമ്മിറ്റി നിർബന്ധമാണ്. ഇത് പാലിച്ചില്ലെങ്കിൽ വലിയ പിഴ ലഭിക്കാം. നിങ്ങളുടെ സ്ഥാപനത്തിൽ കമ്മിറ്റി ഉണ്ടോ?',
 cap_en='POSH committee is mandatory for workplaces with 10 or more employees. Failing to form it can lead to heavy fines. Is your committee ready?',
 cap_mg='10 athil adhikam employees ullathil POSH committee nirbandham aanu. Ithu cheythillengil valiya fine kittam. Ningalude sthapanathil committee undo?')

duo('wxd047', 'final_settlement', 'A', 'metro', 'സ്റ്റാഫ് ജോലി വിടുമ്പോൾ\nശമ്പളം എപ്പോൾ നൽകണം?', [('A', 'wide', 'കിരണേ, സ്റ്റാഫ് രാജി വെച്ചു, ഫൈനൽ സെറ്റിൽമെൻ്റ് എപ്പോൾ നൽകണം?'), ('V', 'V', 'അഞ്ജലീ, രണ്ട് വർക്കിംഗ് ഡേയ്\u200cസിനുള്ളിൽ നൽകണം.'), ('A', 'A', 'കോഡ് ഓൺ വേജസ് പ്രകാരം ഇത് നിർബന്ധമാണ്.'), ('V', 'wide', 'കൃത്യസമയത്ത് നൽകുന്നത് ബിസിനസ് വിശ്വാസ്യത കൂട്ടും.')],
 'രണ്ട് ദിവസത്തിനുള്ളിൽ നൽകൂ\nനിയമം പാലിക്കൂ', topics.CTAS['team'][1], theme='faq',
 cap_ml='ജീവനക്കാർ ജോലി വിടുമ്പോൾ ശമ്പളം നൽകാൻ രണ്ട് പ്രവൃത്തി ദിവസങ്ങൾ മതിയാകും. നിയമപരമായ സമയപരിധി പാലിക്കുക. ഇത് അറിയാത്ത സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Wages due on resignation must be paid within two working days. Stay compliant with the law. Send this to a friend starting a shop.',
 cap_mg='Staff joli vidumpol salary nalkaan randu working days mathiyakum. Law palikkanam. Ithu ariyamatha friendinu ayachu kodukkoo.')

duo('wxd048', 'resignation', 'B', 'rooftop', 'അപ്പോയിൻ്റ്മെൻ്റ് ലെറ്റർ ഇല്ലേ?\nഅതൊരു വലിയ റിസ്ക് ആണ്!', [('A', 'wide', 'ശ്യാമേ, എല്ലാ സ്റ്റാഫിനും അപ്പോയിൻ്റ്മെൻ്റ് ലെറ്റർ കൊടുക്കുന്നുണ്ടോ?'), ('V', 'V', 'ആര്യേ, ഇല്ല, വെറുതെ പറഞ്ഞിട്ട് ജോലിക്ക് വെക്കുകയാണ്.'), ('A', 'A', 'എഴുതപ്പെട്ട നിയമങ്ങൾ ഇല്ലെങ്കിൽ പിന്നീട് വലിയ പ്രശ്നമാകും.'), ('V', 'wide', 'എല്ലാ സ്റ്റാഫിനും കൃത്യമായ ലെറ്റർ നൽകുക.')],
 'എഴുതി എഴുതി നൽകുക\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['team'][1], theme='crm',
 cap_ml='അപ്പോയിൻ്റ്മെൻ്റ് ലെറ്റർ ഇല്ലാതെ ജീവനക്കാരെ നിയമിക്കുന്നത് അപകടമാണ്. എല്ലാ നിയമങ്ങളും എഴുതി വെക്കുക. ഇത് ഒരു ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Hiring staff without an appointment letter is risky. Always document terms in writing. Send this to a friend starting a shop.',
 cap_mg='Appointment letter illathe staffine niyogikkunnath risk aanu. Ellam ezhuthi vekkuka. Ithu oru shop thudangunna friendinu ayachu kodukkoo.')

duo('wxd049', 'warning_process', 'B', 'gym', 'സ്റ്റാഫിനെ പിരിച്ചുവിടാൻ\nപോകുന്നുണ്ടോ?', [('A', 'wide', 'ജസ്റ്റിനേ, തൊഴിലിൽ വീഴ്ച വരുത്തിയ സ്റ്റാഫിനെ എങ്ങനെ പിരിച്ചുവിടണം?'), ('V', 'V', 'റിയാ, ആദ്യം വാർണിംഗ് നൽകണം, അവരുടെ ഭാഗം കേൾക്കണം.'), ('A', 'A', 'എല്ലാം രേഖപ്പെടുത്തി വേണം നടപടിയെടുക്കാൻ.'), ('V', 'wide', 'നീതിപൂർവ്വമായ നടപടി ബിസിനസ് സുരക്ഷിതമാക്കും.')],
 'ഭാഗം കേൾക്കുക\nരേഖകൾ സൂക്ഷിക്കുക', topics.CTAS['team'][1], theme='faq',
 cap_ml='സ്റ്റാഫിനെ പിരിച്ചുവിടുന്നതിന് മുൻപ് അവർക്ക് വിശദീകരിക്കാൻ അവസരം നൽകണം. നടപടികൾ കൃത്യമായി രേഖപ്പെടുത്തുക. ഇത് ഒരു പുതിയ ബിസിനസ്സ് നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Give employees a chance to explain before termination. Document all warnings clearly. Send this to a friend starting a shop.',
 cap_mg='Staffine pirichuvidunnathinu munpu avarkku vilakkikkan avasaram nalkanam. Ithu oru new business nadathunna friendinu ayachu kodukkoo.')

toon('wxx11', 'hr_policy', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'വർഷാവസാനം\nശമ്പളം വെട്ടിക്കുറച്ചു;\nപോളിസി എവിടെ?', [('A', 'എച്ച്ആർ പോളിസി എഴുതി വെച്ചില്ലെങ്കിൽ എന്താണ് കുഴപ്പം ഉമ്മൂമ്മേ?'), ('B', 'അനഘേ, ജോലി സമയം, അവധി, പെരുമാറ്റം എന്നിവ എഴുതി വെക്കണം.'), ('A', 'അത് നിർബന്ധമാണോ?'), ('B', 'തീർച്ചയായും, പുതിയ മാനേജർ പോലും ആ എഴുതിയ പോളിസി പാലിക്കണം.')],
 {'title': 'എച്ച്ആർ പോളിസി', 'rows': [('ജോലി സമയം', 'എഴുതി വെക്കണം'), ('അവധി നിയമങ്ങൾ', 'വ്യക്തമാക്കണം'), ('മാനേജർ', 'പോളിസി പാലിക്കണം')], 'total': ('നിയമം', 'പാലിക്കുക')},
 ['എച്ച്ആർ പോളിസി എഴുതി വെക്കണം.', 'പുതിയ മാനേജർ ഈ പോളിസി പാലിക്കണം.'],
 'എച്ച്ആർ പോളിസി എഴുതി വെക്കൂ,\nവഴക്കുകൾ ഒഴിവാക്കൂ.', topics.CTAS['team'][0], mentor='B', series='മുനീറിന്റെ ടീം', ep=11, next='തൊഴിൽ തർക്കങ്ങൾ ലേബർ ലോയറിലേക്ക്', scene='office', theme='faq',
 cap_ml='മുനീറിന്റെ ടീം, എപ്പിസോഡ് 11: എച്ച്ആർ പോളിസി എഴുതി വെക്കേണ്ടതിന്റെ ആവശ്യകത എന്താണെന്ന് നോക്കാം. ജോലി സമയം, അവധി എന്നിവ വ്യക്തമായിരിക്കണം. പുതിയ മാനേജർ പോലും ഇത് പാലിക്കണം. പോളിസി എഴുതി വെക്കാറുണ്ടോ? അടുത്ത എപ്പിസോഡ് മിസ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Muneer's Team, episode 11: Why written HR policies are important for small businesses. Hours and leave must be clear. Follow to not miss the next episode.",
 cap_mg='Muneerinte Team, episode 11: Written HR policy vekkande aavashyakatha nokkam. Hours and leave clear aayirikkanam. Follow cheyyoo.')

toon('wxx12', 'resignation', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'തർക്കങ്ങൾ ഉണ്ടായാൽ\nഎന്ത് ചെയ്യും?', [('A', 'തൊഴിൽ തർക്കങ്ങൾ ഉണ്ടായാൽ എവിടെയാണ് പോകേണ്ടത് ഉമ്മൂമ്മേ?'), ('B', 'അനഘേ, അത്തരം തർക്കങ്ങൾ ഒരു ലേബർ ലോയറുടെ അടുത്തേക്ക് കൊണ്ടുപോകണം.'), ('A', 'ഞങ്ങൾക്ക് നേരിട്ട് പരിഹരിക്കാമോ?'), ('B', 'നിയമപരമായ വഴിയിലൂടെ മുന്നോട്ട് പോകുന്നതാണ് സുരക്ഷിതം.')],
 {'title': 'തർക്ക പരിഹാരം', 'rows': [('പ്രശ്നങ്ങൾ', 'തടയുക'), ('തർക്കങ്ങൾ', 'നിയമപരമായി കാണുക'), ('സഹായം', 'ലേബർ ലോയർ')], 'total': ('വഴി', 'നിയമപ്രകാരം')},
 ['തർക്കങ്ങൾ ലേബർ ലോയറിലേക്ക് വിടുക.', 'നിയമപരമായ വഴികൾ മാത്രം തേടുക.'],
 'തർക്കങ്ങൾ നിയമപരമായി തീർക്കൂ,\nബിസിനസ് സുരക്ഷിതമാക്കൂ.', topics.CTAS['team'][1], mentor='B', series='മുനീറിന്റെ ടീം', ep=12, next='ഗ്രാറ്റുവിറ്റി കണക്കുകൾ', scene='office', theme='faq',
 cap_ml='മുനീറിന്റെ ടീം, എപ്പിസോഡ് 12: തൊഴിൽ തർക്കങ്ങൾ ഉണ്ടായാൽ ലേബർ ലോയറുടെ സഹായം തേടേണ്ടതിനെക്കുറിച്ച് അറിയൂ. നിയമപരമായ വഴികൾ തിരഞ്ഞെടുക്കുക. ഈ വിവരം útil ആണോ? EXIT എന്ന് കമന്റ് ചെയ്യൂ. അടുത്ത എപ്പിസോഡ് കാണാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Muneer's Team, episode 12: What to do when labor disputes arise and consulting a labour lawyer. Comment EXIT. Follow for next episode.",
 cap_mg='Muneerinte Team, episode 12: Thozhil tharkkangal undayal labor lawyer sahayam thedanam. Comment EXIT. Follow cheyyoo.')

