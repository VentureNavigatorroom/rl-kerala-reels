# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd032', 'vendor_deal', 'B', 'beach', 'സാധനം വൈകിയപ്പോൾ സപ്ലയർ കൈമലർത്തി', [('A', 'wide', 'നിഖിലേ, ഡെലിവറി വൈകിയതോടെ കട പൂട്ടിയിരിക്കുകയാണ്'), ('V', 'V', 'ദിവ്യേ, അതിന് കരാറിൽ എന്തെങ്കിലും എഴുതിയിട്ടുണ്ടോ?'), ('A', 'A', 'സമയം പാലിച്ചില്ലെങ്കിൽ ഉള്ള നഷ്ടപരിഹാരം വേണം'), ('V', 'wide', 'വ്യക്തമായ നിബന്ധനകൾ വെക്കുക')],
 'സമയം വൈകിയാൽ\nനഷ്ടം ആര് തരും?', topics.CTAS['contract'][1], theme='faq',
 cap_ml='സപ്ലയറുമായി ഡീൽ ചെയ്യുമ്പോൾ ടൈംലൈൻ കരാറിൽ എഴുതണം. ഇത് നിങ്ങളുടെ ബിസിനസ് സുരക്ഷിതമാക്കും.',
 cap_en='Always include delivery timelines and delay penalties in your vendor agreements.',
 cap_mg='Vendor deal cheyyumbol timelinesum penaltiesum contractil ezhuthanam.')

duo('kcd033', 'freelance_service', 'A', 'rooftop', 'ലോഗോ ഡിസൈൻ ചെയ്തത് ക്ലയന്റ് എടുത്തു', [('A', 'wide', 'ശ്യാമേ, പണം തരാതെ എന്റെ ഡിസൈൻ വേറൊരാൾക്ക് കൊടുത്തു'), ('V', 'V', 'ആര്യേ, നിങ്ങൾ കോപ്പിറൈറ്റ് കൈമാറിയിരുന്നോ?'), ('A', 'A', 'പണം പൂർണ്ണമായി കിട്ടിയാലേ അവകാശം മാറാവൂ'), ('V', 'wide', 'അത് കരാറിൽ വ്യക്തമായി പറയണം')],
 'പണം തരും മുമ്പ്\nഅവകാശം കൈമാറരുത്', topics.CTAS['contract'][0], theme='new',
 cap_ml='നിങ്ങൾ ചെയ്യുന്ന വർക്കിന്റെ ഐപി അവകാശം ആർക്കെന്ന് കരാറിൽ എഴുതണം.',
 cap_en='Define who owns the intellectual property in your service agreements clearly.',
 cap_mg='Work cheyyunna IP rights arudethenn contractil ezhuthanam.')

duo('kct034', 'vendor_deal', 'B', 'office', '3 കാര്യം: വെൻഡർ കരാറിൽ ഒപ്പിടും മുൻപ്', [('A', 'wide', 'രാഹുലേ, വെൻഡർ ഡീലുകളിൽ പ്രധാനമായി നോക്കേണ്ടത് എന്താണ്?'), ('V', 'V', 'നേഹ, സാധനത്തിന്റെ ഗുണനിലവാരവും ഡെലിവറി സമയവും'), ('A', 'A', 'ഒപ്പം തർക്കം വന്നാൽ പരിഹരിക്കേണ്ട വഴികളും'), ('V', 'wide', 'ഈ മൂന്നും എഴുതിവെക്കാത്ത ഡീൽ ഒപ്പിടരുത്')],
 'ഈ മൂന്ന് കാര്യങ്ങൾ\nബിസിനസ് കാക്കും', topics.CTAS['contract'][1], theme='tip',
 cap_ml='ബിസിനസ് കരാറുകൾ ഒപ്പിടും മുൻപ് ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഒരു സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check these three things before signing any vendor contract. Send this to a friend starting a business.',
 cap_mg='Vendor contract sign cheyyum munp ee moovn karyangal sradhikkuka. Oru friendinu send cheyyu.')

toon('kcx08', 'client_deal', 'B', {'A': 'ഡെയ്സി', 'B': 'അപ്പൂപ്പൻ', 'C': 'ടോമി'}, 'ജോലി തീർത്തു.\nപണം കിട്ടാൻ വൈകുന്നു.', [('A', 'അപ്പൂപ്പേ, ജോലി പൂർത്തിയായിട്ടും ക്ലയന്റ് പണം തരാൻ വൈകുന്നു.'), ('B', 'ഡെയ്സേ, പേയ്മെന്റ് ടേംസ് കരാറിൽ കൃത്യമായി എഴുതിയിട്ടുണ്ടോ എന്ന് നോക്കൂ.'), ('A', 'അത് പെട്ടെന്ന് പണം കിട്ടാൻ സഹായിക്കുമോ?'), ('B', 'അതെ, പണം നൽകേണ്ട തീയതിയും രീതിയും കരാറിൽ വ്യക്തമായിരിക്കണം.')],
 {'title': 'പേയ്മെന്റ് നിയമങ്ങൾ', 'rows': [('തീയതി', 'വ്യക്തമായി എഴുതുക'), ('രീതി', 'മുൻകൂട്ടി പറയുക'), ('ടേംസ്', 'ഒപ്പിടുക')], 'total': ('പ്രധാന ലക്ഷ്യം', 'കൃത്യമായ പണം')},
 ['ക്ലയന്റ് കരാറിൽ പേയ്മെന്റ് ടേംസ് കൃത്യമായി എഴുതുക.', 'ഇത് പൊതുവായ വിവരം; സ്വന്തം കേസിന് വക്കീലിനെ കാണുക.'],
 'പേയ്മെന്റ് ടേംസ് കരാറിൽ വേണം,\nകുരുക്കുകൾ ഒഴിവാക്കാം.', topics.CTAS['contract'][0], mentor='B', series='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ', ep=8, next='കരാർ അവസാനിച്ച ശേഷവും ജോലി ചെയ്യുമ്പോൾ?', scene='shop', theme='faq',
 cap_ml='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ, എപ്പിസോഡ് 8:\nജോലി തീർന്നിട്ടും പണം കിട്ടാൻ വൈകുന്നുണ്ടോ? പേയ്മെന്റ് ടേംസ് കരാറിൽ കൃത്യമായി എഴുതണം.\nനിങ്ങൾ കരാറുകൾ ഒപ്പിടാറുണ്ടോ?\nഇതുപോലുള്ള വിവരങ്ങൾക്ക് CONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Daisy's Studio Agreement, episode 8:\nIs payment delayed after completing the work? Payment terms must be clearly written in the agreement.\nDo you sign contracts?\nComment CONTRACT for more tips.",
 cap_mg="Daisy's Studio Agreement, episode 8: Panam kittan vaigunno? Payment terms agreementil ezhuthanam. CONTRACT ennu comment cheyyoo.")

