# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd173', 'employee_nda', 'A', 'office', 'ജീവനക്കാരന്റെ NDAയിൽ സ്റ്റാമ്പ്\nഇല്ലെങ്കിൽ കോടതിയിൽ നിൽക്കുമോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാമ്പ് പേപ്പറിൽ ഒപ്പിടാത്ത എൻഡിഎ.'), ('V', 'V', 'നേഹ, ഇത് കോടതിയിൽ അംഗീകരിക്കുമോ?'), ('A', 'A', 'സംസ്ഥാനത്തിന്റെ സ്റ്റാമ്പ് നിയമപ്രകാരം ഒപ്പിടണം.'), ('V', 'wide', 'ശരിയായ സ്റ്റാമ്പ് ഇല്ലെങ്കിൽ നിയമനടപടി ബുദ്ധിമുട്ടാകും.')],
 'ശരിയായ സ്റ്റാമ്പ് വേണം\nനിയമപരമായ സുരക്ഷിതത്വത്തിന്', topics.CTAS['nda'][0], theme='faq',
 cap_ml='ജീവനക്കാരുമായി ഒപ്പിടുന്ന എൻഡിഎയിൽ സ്റ്റാമ്പ് നിയമങ്ങൾ പാലിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Learn about the stamp paper rules for employment NDAs in India. Comment your doubts below and we will cover them in our next reels.',
 cap_mg='Employee NDAyil stamp illenkil ulla niyamangal enthanu? Ningalude samshayangal comment cheyyoo.')

duo('ndd175', 'employee_nda', 'A', 'office', 'കമ്പനി വിട്ടുപോകുന്ന ജീവനക്കാരൻ\nരഹസ്യങ്ങൾ പുറത്തുവിട്ടാൽ?', [('A', 'wide', 'രാഹുലേ, പ്രധാനപ്പെട്ട വിവരങ്ങൾ കൈവശമുള്ള ജീവനക്കാരൻ പിരിയുന്നു.'), ('V', 'V', 'നേഹ, ഈ ഡാറ്റ ചോരാതിരിക്കാൻ എന്ത് ചെയ്യണം?'), ('A', 'A', 'കരാറിൽ ഇൻജങ്ഷൻ പോലുള്ള നിയമപരമായ പരിഹാരങ്ങൾ പറയണം.'), ('V', 'wide', 'കാലാവധിയും ലംഘനത്തിനുള്ള നടപടികളും മുൻകൂട്ടി എഴുതണം.')],
 'നിയമപരമായ പരിഹാരങ്ങൾ\nകരാറിൽ വേണം', topics.CTAS['nda'][1], theme='crm',
 cap_ml='ജീവനക്കാർ സ്ഥാപനം വിട്ടുപോകുമ്പോൾ ഡാറ്റ സുരക്ഷിതമായി സൂക്ഷിക്കാൻ എൻഡിഎ എങ്ങനെ സഹായിക്കും? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='How NDAs protect company secrets when employees leave the organization. Ask your doubts in the comments.',
 cap_mg='Company vittu pokunna jeevakkaran rahasyangal purathuvittal enthu cheyyam? Comment cheyyoo.')

