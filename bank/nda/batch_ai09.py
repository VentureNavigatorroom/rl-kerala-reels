# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ndd083', 'freelancer_nda', 'A', 'rooftop', 'പൊതുസ്ഥലത്ത് ലഭ്യമായ വിവരങ്ങൾ\nNDA വെച്ച് സംരക്ഷിക്കാൻ\nപറ്റുമോ?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങൾ ഉണ്ടാക്കിയ രഹസ്യ വിവരങ്ങൾ ഇതിനകം പുറത്തു വന്നതാണ്.'), ('V', 'V', 'ആര്യേ, എന്നിട്ടും ക്ലയന്റ് NDA ലംഘിച്ചുവെന്ന് പറയുന്നു.'), ('A', 'A', 'ഇതുവരെ പരസ്യമായ കാര്യങ്ങൾ NDA വഴി സംരക്ഷിക്കാൻ നിയമപരമായി കഴിയില്ല.'), ('V', 'wide', 'രഹസ്യ സ്വഭാവമുള്ള പുതിയ വിവരങ്ങൾ മാത്രമേ അതിൽ വരുള്ളൂ.')],
 'പരസ്യമായ വിവരങ്ങൾക്ക്\nNDA ബാധകമല്ല', topics.CTAS['nda'][0], theme='new',
 cap_ml='എല്ലാവർക്കും അറിയാവുന്ന വിവരങ്ങൾ വെച്ച് NDA ഉണ്ടാക്കിയാൽ കാര്യമില്ല. രഹസ്യമായി സൂക്ഷിക്കേണ്ട വിവരങ്ങൾ മാത്രമാണ് ഇതിൽ ഉൾപ്പെടുത്തേണ്ടത്. ഈ വിഷയം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Information that is already public cannot be protected through an NDA. Only truly confidential data is covered under such contracts. Send this to someone who works with freelance contracts.',
 cap_mg='Public-aaya karyangalkku NDA vachu protection kittilla. Confidential aaya matter mathrame ithil varu.')

duo('ndd084', 'vendor_supplier', 'A', 'beach', 'പരസ്പരമില്ലാത്ത NDA\nസപ്ലയർക്ക് നൽകി.\nഒടുവിൽ നഷ്ടം ഞങ്ങൾക്ക്', [('A', 'wide', 'നിഖിലേ, ഞങ്ങൾ മാത്രം വിവരങ്ങൾ നൽകിയാൽ മതിയോ?'), ('V', 'V', 'ദിവ്യേ, സപ്ലയർ തിരിച്ചു വിവരങ്ങൾ തരുമ്പോൾ എന്ത് ചെയ്യും?'), ('A', 'A', 'രണ്ടുപേർക്കും ബാധകമായ മ്യൂച്വൽ NDA ആണ് ഇത്തരം സന്ദർഭങ്ങളിൽ ഉണ്ടാക്കേണ്ടത്.'), ('V', 'wide', 'ഒരു വശത്തേക്ക് മാത്രമുള്ള കരാർ ബിസിനസ്സിന് ഗുണം ചെയ്യില്ല.')],
 'രണ്ടുവശമുള്ള കരാർ\nഇരുവർക്കും സുരക്ഷിതം', topics.CTAS['nda'][1], theme='crm',
 cap_ml='സപ്ലയറുമായി സംസാരിക്കുമ്പോൾ ഒരു വശത്തേക്ക് മാത്രമുള്ള കരാർ ഒപ്പിടരുത്. മ്യൂച്വൽ ആയ NDA ഉപയോഗിക്കുന്നത് വഴി രണ്ടുപേരുടെയും വിവരങ്ങൾ സുരക്ഷിതമായിരിക്കും. ബിസിനസ്സ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='One-way NDAs do not protect both parties equally in business deals. Mutual NDAs are safer when sharing data back and forth. Share this with a friend who deals with vendors.',
 cap_mg='Oru vashathukku mathramulla NDA-kku pakaram mutual aaya contract edukkuka. Ithu sethiyulla oru reel aanu.')

duo('ndd085', 'employee_nda', 'B', 'home', 'ജീവനക്കാരൻ ജോലി വിട്ടുപോയി.\nപഴയ രഹസ്യങ്ങൾ പുറത്തുപോയാൽ\nഎന്ത് ചെയ്യാം?', [('A', 'wide', 'അരുണേ, കമ്പനിയിലെ പ്രധാന വിവരങ്ങൾ അവൻ കൊണ്ടുപോയി.'), ('V', 'V', 'സ്നേഹേ, NDA ഒപ്പിട്ടിരുന്നു എങ്കിലും ഇനി എന്ത് ചെയ്യാൻ പറ്റും?'), ('A', 'A', 'കോടതിയിൽ നിന്ന് ഇൻജങ്ഷൻ പോലുള്ള നിയമപരമായ പരിഹാരങ്ങൾ തേടാം.'), ('V', 'wide', 'കരാറിൽ ലംഘനം ഉണ്ടായാൽ കൃത്യമായ നടപടികൾ എടുക്കാൻ വ്യവസ്ഥയുണ്ട്.')],
 'കോടതി ഉത്തരവിലൂടെ\nരഹസ്യങ്ങൾ സംരക്ഷിക്കാം', topics.CTAS['nda'][0], theme='faq',
 cap_ml='ജീവനക്കാർ സ്ഥാപനം വിട്ടുപോകുമ്പോൾ ഡാറ്റ ചോരാതിരിക്കാൻ കൃത്യമായ കരാറുകൾ വേണം. നിയമപരമായ പരിഹാരങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിഞ്ഞിരിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Legal remedies like injunctions can help if an employee breaches an NDA. Proper drafting ensures business data protection. Do you have employment agreements ready?',
 cap_mg='Employee poyal pinne data sreekshikkan injunction poleyulla remedies use cheyyam. Ithu ella founder-marum arinjirikkuka.')

duo('ndt086', 'founder_pitching', 'A', 'office', '3 കാര്യം:\nNDA ഉണ്ടാക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട പ്രധാന നിയമങ്ങൾ', [('A', 'wide', 'രാഹുലേ, എല്ലാ വിവരങ്ങളും ഇതിൽ ഉൾപ്പെടുത്താൻ നോക്കരുത്.'), ('V', 'V', 'നേഹ, രഹസ്യ വിവരങ്ങളുടെ കൃത്യമായ നിർവചനം ഇതിൽ വേണം.'), ('A', 'A', 'ഏതൊക്കെ വിവരങ്ങൾ ഒഴിവാക്കണമെന്ന് വ്യക്തമായി എഴുതണം.'), ('V', 'wide', 'കരാർ അവസാനിക്കുന്ന കാലയളവും ഇതിൽ കൃത്യമായി പറയണം.')],
 'കൃത്യമായ വിവരങ്ങൾ\nകരാറിൽ വേണം', topics.CTAS['nda'][1], theme='tip',
 cap_ml='ഒരു NDA ഉണ്ടാക്കുമ്പോൾ നിർബന്ധമായും ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ ഇതാണ്. കൃത്യമായ നിർവചനങ്ങളും കാലാവധിയും അതിൽ ഉണ്ടായിരിക്കണം. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Three key things to keep in mind while drafting an NDA include clear definitions and specific duration clauses. Share this tip with fellow founders.',
 cap_mg='Oru NDA thaysarakkumbol 3 karyangal sradhikkuka. Definition, exclusions, pinne duration.')

