# team: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd055', 'warning_process', 'A', 'library', 'മൂന്ന് മുന്നറിയിപ്പ് നൽകി\nപിരിച്ചുവിട്ടു', [('A', 'wide', 'അനൂപേ, തെറ്റ് ചെയ്ത ജീവനക്കാരന് കാരണം കാണിക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് രേഖകളാക്കി സൂക്ഷിക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'ന്യായമായ നടപടിക്രമങ്ങൾ പാലിക്കണം.'), ('V', 'wide', 'എഴുതി തയ്യാറാക്കിയ തെളിവുകൾ വേണം.')],
 'രേഖകൾ സൂക്ഷിക്കുക\nന്യായമായ വഴി തേടുക', topics.CTAS['team'][0], theme='crm',
 cap_ml='ജീവനക്കാരെ പിരിച്ചുവിടും മുൻപ് കാരണം കാണിച്ച് നോട്ടീസ് നൽകി ന്യായമായ നടപടിക്രമങ്ങൾ പാലിക്കണം.',
 cap_en='Always maintain written warnings and follow a fair process before termination.',
 cap_mg='Staffine pirichuvidum munp fair process palikkuka. Warnings written aayirikkanam.')

duo('wxd056', 'final_settlement', 'B', 'rooftop', 'രാജി വെച്ചു രണ്ടു ദിവസത്തിൽ ശമ്പളം', [('A', 'wide', 'ശ്യാമേ, രാജി വെച്ച സ്റ്റാഫിന്റെ ശമ്പളം എപ്പോൾ നൽകണം?'), ('V', 'V', 'ആര്യേ, രണ്ട് ദിവസത്തിനകം നൽകണം എന്ന് പറയുന്നുണ്ടല്ലോ.'), ('A', 'A', 'ചട്ടപ്രകാരം രണ്ടു പ്രവൃത്തി ദിവസത്തിനകം നൽകണം.'), ('V', 'wide', 'ഗ്രാറ്റുവിറ്റി കണക്കുകൾ വേറെയാണ്.')],
 'രണ്ട് ദിവസത്തിനകം\nശമ്പളം നൽകുക', topics.CTAS['team'][1], theme='new',
 cap_ml='രാജി വെച്ചാലോ പിരിച്ചുവിട്ടാലോ ഉള്ള ശമ്പളം നിശ്ചിത ദിവസത്തിനകം നൽകണം.',
 cap_en='Wages due on resignation or removal must be paid within two working days.',
 cap_mg='Resignation aayal 2 working days akam salary nalkanam.')

duo('wxd058', 'hr_policy', 'B', 'metro', 'എഴുതി തയ്യാറാക്കിയ എച്ച്ആർ പോളിസി', [('A', 'wide', 'കിരണേ, ജോലി സമയവും അവധിയും ആർക്കും അറിയാം.'), ('V', 'V', 'അഞ്ജലീ, ഇതെല്ലാം എവിടെയാണ് എഴുതി വെക്കേണ്ടത്?'), ('A', 'A', 'എച്ച്ആർ പോളിസിയിൽ കൃത്യമായി പറയണം.'), ('V', 'wide', 'ഹാജറും പെരുമാറ്റച്ചട്ടവും വ്യക്തമാകണം.')],
 'എച്ച്ആർ പോളിസി\nഎഴുതി തയ്യാറാക്കുക', topics.CTAS['team'][0], theme='crm',
 cap_ml='സ്ഥാപനത്തിലെ അവധി, ജോലി സമയം എന്നിവയെക്കുറിച്ച് എഴുതിയ പോളിസി ഉണ്ടായിരിക്കണം.',
 cap_en='Keep written HR policies for working hours, leave, and attendance.',
 cap_mg='HR policy written aayirikkanam ellarkum clear aayi.')

duo('wxt059', 'resignation', 'A', 'office', 'സ്റ്റാഫ് ജോലി വിടുമ്പോൾ ലാപ്ടോപ്പ്\nവേണം', [('A', 'wide', 'രാഹുലേ, അവസാന ദിവസം എന്തൊക്കെയാണ് വാങ്ങേണ്ടത്?'), ('V', 'V', 'നേഹ, ലാപ്ടോപ്പും അക്കൗണ്ട് ആക്സസും തിരികെ നൽകണം.'), ('A', 'A', 'കമ്പനിയുടെ ഡാറ്റയും സുരക്ഷിതമായി തിരികെ വാങ്ങുക.'), ('V', 'wide', 'റിലീവിംഗ് ലെറ്ററും ഒപ്പം നൽകാം.')],
 'കമ്പനി ഡാറ്റ\nസുരക്ഷിതമായി സൂക്ഷിക്കുക', topics.CTAS['team'][1], theme='tip',
 cap_ml='സ്റ്റാഫ് ജോലി വിടുമ്പോൾ ലാപ്ടോപ്പും ഡാറ്റയും അക്കൗണ്ട് ആക്സസും തിരികെ വാങ്ങണം.',
 cap_en='Recover laptop, data, and account access on the last working day.',
 cap_mg='Last day laptop, data, account access thirike vanguka.')

duo('wxt060', 'final_settlement', 'A', 'hospital', 'മൂന്ന് കാര്യം: ജീവനക്കാരുടെ നിയമങ്ങൾ', [('A', 'wide', 'ജോസഫേ, എച്ച്ആർ കാര്യങ്ങൾ കൃത്യമായി നടപ്പാക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് സ്ഥാപനത്തിന് എങ്ങനെ സഹായമാകും?'), ('A', 'A', 'നിയമപ്രകാരം ശമ്പളവും അവധിയും നൽകണം.'), ('V', 'wide', 'തർക്കങ്ങൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.')],
 'നിയമങ്ങൾ പാലിച്ച്\nബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകൂ', topics.CTAS['team'][1], theme='tip',
 cap_ml='സ്ഥാപനത്തിലെ നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക. ഇത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.',
 cap_en='Follow proper rules for team management to avoid future disputes.',
 cap_mg='Team management rules strict aayi palikkuka.')

toon('wxx15', 'warning_process', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'സ്റ്റാഫിനെ പിരിച്ചുവിടും മുൻപ്\nഈ നിയമം അറിയാമോ?', [('A', 'ഉമ്മൂമ്മേ, സ്റ്റാഫിന്റെ പ്രകടനത്തിൽ പ്രശ്നമുണ്ടെങ്കിൽ പെട്ടെന്ന് പിരിച്ചുവിടാമോ?'), ('B', 'പാടില്ല മുനീറെ. പിരിച്ചുവിടുന്നതിന് മുൻപ് കൃത്യമായ മുന്നറിയിപ്പുകൾ നൽകണം.'), ('A', 'മുന്നറിയിപ്പുകൾ എഴുതി സൂക്ഷിക്കണോ?'), ('B', 'തീർച്ചയായും. പ്രശ്നം എന്താണെന്ന് സ്റ്റാഫിനെ അറിയിക്കുകയും വിശദീകരിക്കാൻ അവസരം നൽകുകയും വേണം.')],
 {'title': 'പിരിച്ചുവിടൽ നടപടികൾ', 'rows': [('മുന്നറിയിപ്പ്', 'കൃത്യമായി രേഖപ്പെടുത്തുക'), ('ന്യായമായ നടപടി', 'പ്രശ്നം എന്തെന്ന് വ്യക്തമാക്കുക'), ('അവസരം', 'വിശദീകരണം നൽകാൻ സമയം നൽകുക')], 'total': ('പ്രക്രിയ', 'നിയമപ്രകാരമുള്ള വഴി')},
 ['സ്റ്റാഫിനെ പിരിച്ചുവിടും മുൻപ് മുന്നറിയിപ്പ് രേഖപ്പെടുത്തണം.', 'വിശദീകരിക്കാൻ ന്യായമായ അവസരം നൽകണം.'],
 'നിയമപരമായ വഴികൾ\nപാലിച്ചില്ലെങ്കിൽ പിന്നീട്\nവലിയ പ്രശ്നങ്ങൾ ഉണ്ടായേക്കാം.', topics.CTAS['team'][1], mentor='B', series='മുനീറിന്റെ ടീം', ep=15, next='ശമ്പള കുടിശ്ശിക നൽകേണ്ട സമയം', scene='office', theme='faq',
 cap_ml='മുനീറിന്റെ ടീം, എപ്പിസോഡ് 15: സ്റ്റാഫിനെ പിരിച്ചുവിടും മുൻപ് ഈ നിയമം അറിയാമോ? പിരിച്ചുവിടുന്നതിന് മുൻപ് മുന്നറിയിപ്പുകളും ന്യായമായ നടപടികളും പാലിക്കണം. EXIT എന്ന് കമന്റ് ചെയ്യൂ! നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Team, episode 15: Fair process and warnings before terminating staff. Comment EXIT! Comment your questions so we can make reels for good ones. Follow for the next episode.',
 cap_mg='Muneerinte Team, episode 15. Follow proper warning process before terminating staff. Comment EXIT! Follow for the next episode.')
