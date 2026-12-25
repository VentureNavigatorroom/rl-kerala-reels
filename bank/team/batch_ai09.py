# team: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd062', 'warning_process', 'A', 'library', 'സ്റ്റാഫിന് വീഴ്ച. നേരിട്ട്\nപിരിച്ചുവിട്ടാലോ?', [('A', 'wide', 'അനൂപേ, സ്റ്റാഫിന്റെ ഭാഗത്തുനിന്ന് തെറ്റ് പറ്റി. പെട്ടെന്ന് പിരിച്ചുവിടാമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, രണ്ട് തവണ പറഞ്ഞു കേട്ടില്ലെങ്കിൽ പിന്നെ എന്ത് ചെയ്യണം?'), ('A', 'A', 'കാരണം കാണിച്ച് നോട്ടീസ് നൽകി വിശദീകരണം ചോദിച്ചശേഷമേ നടപടി എടുക്കാവൂ.'), ('V', 'wide', 'ലിഖിതമായി രേഖകൾ സൂക്ഷിച്ചാൽ ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'കാരണം കാണിച്ച് നോട്ടീസ്\nനൽകി മാത്രം നടപടി', topics.CTAS['team'][1], theme='new',
 cap_ml='സ്റ്റാഫിനെതിരെ നടപടി എടുക്കും മുൻപ് ന്യായമായ അവസരം നൽകണം.',
 cap_en='Follow a fair process before taking action against an employee.',
 cap_mg='Staff-inethire nadapadi edukum munp fair process palikkanam.')

duo('wxt063', 'hr_policy', 'A', 'classroom', '3 കാര്യം: എച്ച്ആർ പോളിസി എഴുതി\nവെക്കണം', [('A', 'wide', 'ആദർശേ, ജോലി സമയവും ലീവ് വിവരങ്ങളും പലപ്പോഴും വായ്മൊഴിയായിട്ടാണ് പറയാറുള്ളത്.'), ('V', 'V', 'നിമ്മീ, ഇത് പിന്നീട് വലിയ പ്രശ്നങ്ങൾക്ക് കാരണമാകാറില്ലേ?'), ('A', 'A', 'ജോലി സമയം, ലീവ്, ഹാജർ എന്നിവയെല്ലാം എഴുതി തയ്യാറാക്കിയ പോളിസി വേണം.'), ('V', 'wide', 'എല്ലാ സ്റ്റാഫുകൾക്കും ഈ നിയമങ്ങൾ കൃത്യമായി നൽകേണ്ടതാണ്.')],
 'എച്ച്ആർ പോളിസി\nഎഴുതി തയ്യാറാക്കുക', topics.CTAS['team'][0], theme='tip',
 cap_ml='എല്ലാ സ്ഥാപനത്തിനും സ്വന്തമായി എഴുതിയ എച്ച്ആർ പോളിസി ഉണ്ടായിരിക്കണം.',
 cap_en='Every workplace should have written HR policies.',
 cap_mg='Ella stapanathinum written HR policy venam.')

duo('wxd064', 'final_settlement', 'B', 'metro', 'സ്റ്റാഫ് പോയി. ലാപ്ടോപ്പും\nഅക്കൗണ്ടും തിരിച്ചെടുക്കണേ', [('A', 'wide', 'കിരണേ, ഓഫീസ് വിട്ടുപോകുന്ന സ്റ്റാഫിന്റെ കൈയിൽ നിന്ന് എന്തൊക്കെ തിരികെ വാങ്ങണം?'), ('V', 'V', 'അഞ്ജലീ, ശമ്പളം കൊടുത്താൽ പിന്നെ ഇതൊക്കെ പിന്നീട് നോക്കാമെന്ന് വെച്ചാലോ?'), ('A', 'A', 'അവസാന ദിവസം തന്നെ ലാപ്ടോപ്പും ഡാറ്റയും അക്കൗണ്ട് ആക്സസും തിരികെ വാങ്ങണം.'), ('V', 'wide', 'കമ്പനിയുടെ സുരക്ഷയ്ക്ക് ഇത് വളരെ പ്രധാനപ്പെട്ട കാര്യമാണ്.')],
 'അവസാന ദിവസം തന്നെ\nലാപ്\u200cടോപ്പ് തിരികെ വാങ്ങുക', topics.CTAS['team'][1], theme='crm',
 cap_ml='സ്റ്റാഫ് ജോലി വിടുന്ന ദിവസം തന്നെ കമ്പനി ഉപകരണങ്ങൾ തിരികെ വാങ്ങണം.',
 cap_en='Recover company devices and data on the last working day.',
 cap_mg='Staff exit day-il thanne company devices tirike vangnam.')

duo('wxd065', 'posh_ten', 'A', 'home', 'പോഷ് കമ്മിറ്റിയിൽ ആരെല്ലാം വേണം?', [('A', 'wide', 'അരുണേ, പോഷ് നിയമപ്രകാരം കമ്മിറ്റി ഉണ്ടാക്കുമ്പോൾ ആരെയൊക്കെ ഉൾപ്പെടുത്തണം?'), ('V', 'V', 'സ്നേഹേ, ഉടമയും കുടുംബക്കാരും മാത്രം മതിയോ?'), ('A', 'A', 'ഒരു മുതിർന്ന വനിതയുടെ നേതൃത്വത്തിൽ സ്ഥാപനത്തിന് പുറത്തുനിന്നുള്ള ഒരാളും വേണം.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള അംഗങ്ങൾ ഇല്ലെങ്കിൽ അത് വലിയ വീഴ്ചയാണ്.')],
 'പുറത്തുനിന്നുള്ള അംഗവും\nകമ്മിറ്റിയിൽ വേണം', topics.CTAS['team'][0], theme='faq',
 cap_ml='പോഷ് കമ്മിറ്റിയിൽ ഒരു ബാഹ്യ അംഗം ഉണ്ടായിരിക്കണം.',
 cap_en='POSH committee must include an external member.',
 cap_mg='POSH committee-yil external member undayirikkanam.')

toon('wxx17', 'hr_policy', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'പുതിയ മാനേജർ\nഎച്ച്ആർ പോളിസി പാലിക്കുന്നുണ്ടോ?', [('A', 'സാറ, നമ്മുടെ പുതിയ മാനേജർ എച്ച്ആർ പോളിസി കൃത്യമായി പാലിക്കുന്നുണ്ടോ?'), ('C', 'ഉവ്വ് മുനീർ, അദ്ദേഹം കമ്പനിയുടെ എച്ച്ആർ പോളിസി അനുസരിച്ചാണ് പ്രവർത്തിക്കുന്നത്.'), ('A', 'അത് വലിയ ആശ്വാസമാണ് സാറ.'), ('B', 'മുനീരേ, പുതിയ മാനേജരും എഴുതി തയ്യാറാക്കിയ എച്ച്ആർ പോളിസി കർശനമായി പാലിക്കണം.')],
 {'title': 'എച്ച്ആർ പോളിസി', 'rows': [('നിയമങ്ങൾ', 'എഴുതി തയ്യാറാക്കുക'), ('മാനേജർ', 'പോളിസി പാലിക്കുക'), ('പ്രവർത്തനം', 'കൃത്യത പാലിക്കുക')], 'total': ('പോളിസി', 'നിർബന്ധം')},
 ['എഴുതിയ എച്ച്ആർ പോളിസി പാലിക്കുക.', 'എല്ലാവരും നിയമങ്ങൾ അനുസരിക്കുക.'],
 'എച്ച്ആർ പോളിസി കൃത്യമായി\nപാലിച്ചാൽ സ്ഥാപനത്തിൽ സുതാര്യത\nഉണ്ടാകും.', topics.CTAS['team'][1], mentor='B', series='മുനീറിന്റെ ടീം', ep=17, next='സ്റ്റാഫ് ജോലി സമയം', scene='office', theme='faq',
 cap_ml='മുനീറിന്റെ ടീം, എപ്പിസോഡ് 17: പുതിയ മാനേജരും സ്ഥാപനത്തിന്റെ എഴുതി തയ്യാറാക്കിയ എച്ച്ആർ പോളിസി കർശനമായി പാലിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Muneer's Team, episode 17: Every manager must follow the written HR policy. Comment your doubts and follow for the next episode.",
 cap_mg='Muneerinte team, episode 17: Puthiya managerum HR policy palikkanam. Comment cheyyoo, follow cheyyoo.')

