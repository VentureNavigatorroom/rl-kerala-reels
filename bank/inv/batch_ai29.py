# inv: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd163', 'family_money', 'A', 'home', 'അമ്മാവൻ തന്ന പണം. പേപ്പറൊക്കെ വേണോ?', [('A', 'wide', 'അരുണേ, അമ്മാവൻ തന്ന പണം എടുത്തു. പേപ്പർ ഒന്നും ഏർപ്പെടുത്തിയില്ല.'), ('V', 'V', 'സ്നേഹേ, ഇത് വീണ്ടെടുത്താൽ എന്ത് ചെയ്യണം? ഷെയർ എടുക്കേണ്ടേ?'), ('A', 'A', 'അതെ. സുഹൃത്തുക്കളുടെ, കുടുംബം തന്ന പണവും ഇൻവെസ്റ്റാണെന്ന് മാത്രം.'), ('V', 'wide', 'പേപ്പർ ഇല്ലാതെ എടുത്താൽ വിവാദം ഉറപ്പ്. ഷെയർ നൽകണം.')],
 'വീട്ടമ്മ മാത്രമല്ല,\nഇത് അറിഞ്ഞിരിക്കണം.', topics.CTAS['inv'][0], theme='crm',
 cap_ml='വീട്ടിൽ നിന്ന് വരുന്ന പണം കമ്പനിക്ക് ഇൻവെസ്റ്റാണെന്ന് മാത്രം. അതുകൊണ്ട് ഷെയർ നൽകി, ഫയൽ ചെയ്ത് എടുക്കണം. അമ്മാവൻറെയോ മാമൻറെയോ പണം എടുത്തുവോ? അയാൾക്ക് ഇത് അയയ്ക്കൂ.',
 cap_en='Money from family counts as investment to your company. You must issue shares and file the documents properly. Has your uncle or father-in-law invested without paper work? Send this reel to them.',
 cap_mg='Veetil irundhu varunna panam company-ku investment-ane maaram. Athukond share nalukki, file cheythu edukkanam. Ammavalennayo mamannayo panam eduthuvaho? Ayalku idh ayaykkoo.')

duo('vd164', 'founder_raising', 'A', 'metro', 'പണം അക്കൗണ്ടിൽ വന്നു. ചെലവാക്കാമോ?', [('A', 'wide', 'കിരണേ, ഇൻവെസ്റ്റർ പണം അക്കൗണ്ടിൽ വന്നു. ഇന്ന് തന്നെ ആഡ് വെക്കാം.'), ('V', 'V', 'അഞ്ജലീ, തെറ്റ്! PAS-3 ഫയൽ ചെയ്തില്ലെങ്കിൽ പണം ഉപയോഗിക്കരുത്.'), ('A', 'A', 'അതെ. 60 ദിവസം കൊണ്ട് അലട്ട്, 15 ദിവസം കൊണ്ട് PAS-3.'), ('V', 'wide', 'പണം ഉപയോഗിച്ചാൽ 12% ഇൻട്രസ്റ്റ്. ശ്രദ്ധിക്കൂ.')],
 'PAS-3 ഇല്ലാതെ,\nപണം തൊടരുത്.', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർ പണം ലഭിച്ചാൽ തൽക്ഷണം ചെലവാക്കരുത്. PAS-3 ഫോം ഫയൽ ചെയ്തില്ലെങ്കിൽ പണം ഉപയോഗിക്കാൻ പാടില്ല. വിധേയത തെറ്റിയാൽ 12% ഇൻട്രസ്റ്റ്. നിങ്ങളുടെ ഫൈനാൻസ് ടീമിന് ഇത് അയയ്ക്കൂ.',
 cap_en='Do not spend investor funds immediately. You cannot use the money until PAS-3 is filed. Violation attracts 12% interest. Send this to your finance team.',
 cap_mg='Investor panam labhichathal thalkshanam chelavaakkuru. PAS-3 form file cheythillaenkil panam upayogikkana paadilla. Violation 12% interest. Nirangude finance team-ku idh ayaykkoo.')

duo('vd165', 'family_money', 'A', 'rooftop', 'LLP-യിലേക്ക് ഇൻവെസ്റ്റമെന്റ്? പൂട്ടും.', [('A', 'wide', 'ശ്യാമേ, എന്റെ ബിസിനസ്സ് LLP ആണ്. ഇൻവെസ്റ്റർ ഓഹരി ചോദിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, LLP-യിൽ ഓഹരി ഇഷ്യൂ ചെയ്യാൻ പാടില്ല. ടെക്നിക്കാലി സാധ്യമല്ല.'), ('A', 'A', 'അതെ. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി മാത്രം ഇക്വിറ്റി എടുക്കാം.'), ('V', 'wide', 'LLP-യിൽ നിക്ഷേപം വീണ്ടെടുത്താൽ വിവാദം. ചിന്തിക്കൂ.')],
 'LLP-യിൽ ഓഹരി,\nസാധ്യമല്ല.', topics.CTAS['inv'][0], theme='new',
 cap_ml='LLP-യിൽ ഇക്വിറ്റി ഇൻവെസ്റ്റമെന്റ് എടുക്കാൻ സാധ്യമല്ല. ഓഹരി ഇഷ്യൂ ചെയ്യാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി മാത്രം യോഗ്യമാണ്. നിങ്ങളുടെ ബിസിനസ്സ് LLP ആണെങ്കിൽ ഇത് അറിയാം. നിങ്ങളുടെ ബിസിനസ്സ് പാർണറിലേക്ക് ഇത് അയയ്ക്കൂ.',
 cap_en='You cannot take equity investment in an LLP. Only a Private Limited company can issue shares. If your business is an LLP, know this fact. Send this to your business partner.',
 cap_mg='LLP-il equity investment edukaana sadyamaalla. Share issue cheyyana Private Limited company maaaram yogyamaano. Nirangude business LLP aaneenkil idh ariyaam. Nirangude business partner-ilay idh ayaykkoo.')

