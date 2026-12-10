# nda: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd094', 'freelancer_nda', 'A', 'library', 'രണ്ട് പേർക്കും\nസുരക്ഷ വേണ്ടേ?', [('A', 'wide', 'അനൂപേ, ക്ലയന്റ് തരുന്ന NDA-യിൽ എനിക്ക് മാത്രം ഉത്തരവാദിത്തം ഉള്ളതുപോലെ.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് വൺ വേ കരാർ ആയിരിക്കും. മ്യൂച്വൽ NDA ചോദിക്കണം.'), ('A', 'A', 'അതായത് അവർ തരുന്ന വിവരങ്ങളും ഞാൻ നൽകുന്നതും സുരക്ഷിതമാകുമോ?'), ('V', 'wide', 'അതെ, രണ്ട് വശവും സംരക്ഷിക്കുന്ന കരാറാണ് നല്ലത്.')],
 'മ്യൂച്വൽ NDA\nരണ്ടുപേർക്കും സുരക്ഷ', topics.CTAS['nda'][1], theme='new',
 cap_ml='NDA കരാറുകൾ ഒരു വശത്തേക്ക് മാത്രമാണോ? മ്യൂച്വൽ NDA വഴി രണ്ട് കൂട്ടർക്കും വിവരങ്ങൾ സുരക്ഷിതമാക്കാം. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Are NDAs only one-way? Mutual NDAs protect information shared by both parties. Comment to learn more.',
 cap_mg='NDA kararakal oru vasathekku mathramano? Mutual NDA vazhi rendu koottarkkum vivarangal surakshithamakkam. Kooduthal ariyan comment cheyyoo.')

duo('ndt095', 'vendor_supplier', 'A', 'classroom', '3 കാര്യം:\nNDA ഒപ്പിടുമ്പോൾ', [('A', 'wide', 'ആദർശേ, NDA എഴുതുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? വെറുതെ ഒപ്പിട്ടാൽ മതിയോ?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ഏതാണ് രഹസ്യ വിവരം എന്ന് കൃത്യമായി എഴുതി വെക്കണം.'), ('A', 'A', 'കാലാവധിയും അത് ലംഘിച്ചാൽ ഉള്ള പരിഹാരങ്ങളും ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'സംസ്ഥാനത്തെ സ്റ്റാമ്പ് നിയമം അനുസരിച്ച് സ്റ്റാമ്പ് ചെയ്തിരിക്കണം.')],
 'ശരിയായ NDA\nബിസിനസ് സുരക്ഷയാണ്', topics.CTAS['nda'][0], theme='tip',
 cap_ml='NDA തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ബിസിനസ് വിവരങ്ങൾ സുരക്ഷിതമാക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='3 key things to check when drafting an NDA. This helps keep your business data safe. Comment for more information.',
 cap_mg='NDA tayyarakkumbol shraddhikenda 3 pradhana karyangal. Business vivarangal surakshithamakkan ithu sahayikkum. Kooduthal vivarangalkku comment cheyyoo.')

desk('ndk001', 'founder_pitching', 'A', 'ഇൻവെസ്റ്റർ NDA ഒപ്പിടില്ല.\nഎന്റെ ഐഡിയ സേഫ് ആണോ?', [('W', 'wide', 'സത്യം പറ, ഇൻവെസ്റ്റർ NDA ഒപ്പിടില്ല. ഞാൻ എന്റെ ഐഡിയ പറയേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നീ കോൺഫിഡൻഷ്യൽ ആയ വിവരങ്ങൾ മാത്രം തരംതിരിക്കണം.'), ('W', 'close', 'എല്ലാം രഹസ്യമാണല്ലോ. പിന്നെങ്ങനെ ബിസിനസ് പറയും?'), ('K', 'panel:idea', 'നിസാർ പബ്ലിക് ആയ കാര്യങ്ങൾ മാത്രം ആദ്യം ഇൻവെസ്റ്റർക്ക് നൽകി.'), ('K', 'panel:search', 'പൊതുവായി ലഭ്യമായ വിവരങ്ങൾക്ക് NDA ബാധകമല്ലെന്ന് അവൻ അറിഞ്ഞു.'), ('W', 'think:gulf', 'അപ്പോൾ പബ്ലിക് ആയ വിവരങ്ങൾ എല്ലാവർക്കും അറിയാമല്ലോ?'), ('K', 'panel:scale', 'ഇൻഡിപെൻഡന്റ് ആയി ഡെവലപ്പ് ചെയ്ത കാര്യങ്ങളും ഇതിൽ വരുമെന്ന് ഓർക്കുക.'), ('K', 'panel:warning', 'ഇൻവെസ്റ്റർ പലരും പിച്ച് സ്റ്റേജിൽ NDA ഒപ്പിടില്ലെന്നത് ഓർക്കുക.'), ('W', 'gag:papers', 'അപ്പോൾ ഞാൻ എന്റെ സീക്രട്ട് ഫോർമുല ഇപ്പോൾ നൽകേണ്ടതില്ലേ?'), ('K', 'react:laugh', 'ആദ്യം പബ്ലിക് ഡാറ്റ മാത്രം നൽകൂ. ബാക്കി പിന്നീട് സംസാരിക്കാം.')],
 'സീക്രട്ടുകൾ സൂക്ഷിക്കുക\nവിശ്വാസം വളർത്തുക', topics.CTAS['nda'][0], example='നിസാർ', theme='faq', opener='rejected',
 cap_ml='ഇൻവെസ്റ്റർ NDA ഒപ്പിടാത്തപ്പോൾ എന്ത് ചെയ്യണം? പബ്ലിക് ഡാറ്റ മാത്രം പങ്കിടുക. രഹസ്യങ്ങൾ സൂക്ഷിക്കുക. നിന്റെ ഐഡിയ സേഫ് ആണോ?',
 cap_en='Investor refuses NDA? Share only public data. Keep secrets safe. Is your idea protected?',
 cap_mg='Investor wont sign NDA. Share public facts only. Keep secrets safe. Is your idea ready?')

desk('ndk002', 'employee_nda', 'A', 'ക്ലയന്റ് ലിസ്റ്റുമായി\nജീവനക്കാരൻ മാറിയാൽ?', [('W', 'wide', 'സത്യം പറ, ക്ലയന്റ് ലിസ്റ്റുമായി ജീവനക്കാരൻ പോയാൽ ഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ NDA ശക്തമായി തയ്യാറാക്കിയോ?'), ('W', 'close', 'ഞാൻ ഒരു കരാർ ഒപ്പിടുവിച്ചിരുന്നു.'), ('K', 'panel:docs', 'ഇർഫാൻ NDA-യിൽ രഹസ്യ വിവരങ്ങൾ കൃത്യമായി നിർവചിച്ചു.'), ('K', 'panel:signature', 'സ്റ്റാമ്പ് നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്തു.'), ('W', 'think:phone', 'എന്റെ കരാറിൽ ഇത് ഉണ്ടായിരുന്നില്ല.'), ('K', 'panel:shield', 'NDA ഇന്ത്യയിൽ നടപ്പിലാക്കാവുന്ന കരാറാണ്.'), ('K', 'panel:warning', 'പബ്ലിക് ആയ കാര്യങ്ങൾ ഇതിൽ വരാൻ പറ്റില്ല.'), ('W', 'gag:shake', 'ഇഞ്ചങ്ഷൻ പോലുള്ള പരിഹാരങ്ങൾ കിട്ടുമോ?'), ('K', 'react:smile', 'തീർച്ചയായും കിട്ടും. കൃത്യമായി എഴുതുക മാത്രം വേണം.')],
 'കൃത്യമായ NDA\nസേഫ് ബിസിനസ്', topics.CTAS['nda'][1], example='ഇർഫാൻ', theme='new', opener='docs',
 cap_ml='ജീവനക്കാരൻ പോയപ്പോൾ ഡാറ്റ സേഫ് ആകാൻ NDA സഹായിക്കും. രഹസ്യ വിവരങ്ങൾ വ്യക്തമായി എഴുതുക. സ്റ്റാമ്പ് പേപ്പർ നിർബന്ധമാണ്. നിന്റെ NDA കൃത്യമാണോ?',
 cap_en='Employee left with data? Your NDA must define confidential info clearly. Stamping is key. Is your NDA valid?',
 cap_mg='Employee left with data. NDA must define info clearly. Stamping is key. Is your NDA valid?')

