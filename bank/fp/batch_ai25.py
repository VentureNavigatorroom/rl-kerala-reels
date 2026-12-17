# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd115', 'investor_pitch', 'B', 'office', 'നമ്പറുകൾ കണ്ട് ഇൻവെസ്റ്റർ ചോദിച്ചു,\nഇത് എങ്ങനെയുണ്ടായി?', [('A', 'wide', 'രാഹുലേ, ആദ്യ വർഷം എല്ലാ മാസത്തെയും കണക്ക് എഴുതി.'), ('V', 'V', 'നേഹ, പ്രൊജക്ഷൻ മൂന്ന് വർഷത്തേക്ക് വേണമല്ലോ.'), ('A', 'A', 'വരുമാന ഡ്രൈവറുകളും ചെലവുകളും കൃത്യമായി വെച്ചു.'), ('V', 'wide', 'റിയൽ ആയ കണക്കുകൾ മാത്രം ഇൻവെസ്റ്റർക്ക് നൽകുക.')],
 'വരുമാന കണക്കുകൾ വ്യക്തമാക്കുക,\nവിശ്വാസ്യത നിലനിർത്തുക.', topics.CTAS['fp'][0], theme='faq',
 cap_ml='ബിസിനസ് പ്രൊജക്ഷൻ തയാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഇൻവെസ്റ്റേഴ്സിന് മുന്നിൽ കണക്കുകൾ അവതരിപ്പിക്കുമ്പോൾ എന്തൊക്കെ വേണം? നിങ്ങളുടെ അഭിപ്രായമെന്താണ്?',
 cap_en='How to prepare financial projections for investors and banks. What are your thoughts on this approach?',
 cap_mg='Financial projections thiyarakkumbol sradhikkenda karyangal. Investerssinu munnil kanakukal avatharippikkumbol enthokke venam?')

duo('fpd116', 'early_revenue', 'B', 'home', 'വരുമാനമില്ലാത്ത സ്റ്റാർട്ടപ്പിന്,\nപ്രൊജക്ഷൻ എന്തിന്?', [('A', 'wide', 'അരുണേ, വരുമാനം വരാൻ തുടങ്ങിയിട്ടില്ലല്ലോ.'), ('V', 'V', 'സ്നേഹേ, എന്നാലും പ്രൊജക്ഷൻ ചോദിക്കുന്നുണ്ട്.'), ('A', 'A', 'ഉപഭോക്താക്കളുടെ വളർച്ച വെച്ച് കണക്കാക്കാം.'), ('V', 'wide', 'ഭാവിയിലെ ചെലവുകളും വളർച്ചയും കാണിക്കണം.')],
 'വരുമാനം ഇല്ലെങ്കിലും,\nപ്രൊജക്ഷൻ അത്യാവശ്യമാണ്.', topics.CTAS['fp'][1], theme='faq',
 cap_ml='വരുമാനം ഇല്ലാത്ത ആദ്യ ഘട്ടത്തിലും പ്രൊജക്ഷൻ ആവശ്യമായി വരാറുണ്ട്. ഭാവിയിലെ പ്ലാനുകൾ വ്യക്തമാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം ആർക്കാണ് അയച്ചുകൊടുക്കേണ്ടത്?',
 cap_en='Projections are needed even in the pre-revenue stage. Send this to a founder building their plan.',
 cap_mg='Varumanam illatha aadhya ghattathilum projection aavasyamayi vararundu. Ithu aarkku anukoolam?')

duo('fpd118', 'bank_loan', 'B', 'metro', 'ബാങ്ക് ലോൺ കിട്ടാൻ,\nപ്രൊജക്റ്റ് റിപ്പോർട്ട് ചോദിച്ചു.', [('A', 'wide', 'കിരണേ, ലോൺ അപേക്ഷയോടൊപ്പം ഇത് വേണോ?'), ('V', 'V', 'അഞ്ജലീ, അതെ, പ്രൊജക്റ്റ് റിപ്പോർട്ട് നിർബന്ധമാണ്.'), ('A', 'A', 'കണക്കുകളും ബിസിനസ് പ്ലാനും അതിലുണ്ട്.'), ('V', 'wide', 'ബാങ്കുകൾക്ക് പരിശോധിക്കാൻ ഇതാണ് വഴി.')],
 'ബാങ്ക് ലോണുകൾക്ക്,\nപ്രൊജക്റ്റ് റിപ്പോർട്ട് വേണം.', topics.CTAS['fp'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണുകൾക്കായി സമീപിക്കുമ്പോൾ പ്രൊജക്റ്റ് റിപ്പോർട്ടും ഫിനാൻഷ്യൽ പ്രൊജക്ഷനും ആവശ്യമായി വരാറുണ്ട്. ഈ ബിസിനസ് സംരംഭം തുടങ്ങുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Project reports are often required for bank loans. Send this to a friend starting a business.',
 cap_mg='Bank loanukalkayi samippikkumbol project reportum aavasyamundu. Idhu business thudangunna suhruthinu ayachu kodukku.')

duo('fpd119', 'investor_pitch', 'A', 'office', 'നമ്പറുകൾ കൂട്ടിപ്പറഞ്ഞു,\nഇൻവെസ്റ്റർ തള്ളിക്കളഞ്ഞു.', [('A', 'wide', 'രാഹുലേ, വളരെ വലിയ കണക്കുകൾ കൊടുത്തു.'), ('V', 'V', 'നേഹ, യഥാർത്ഥ ട്രാക്ഷനുമായി ബന്ധമില്ലായിരുന്നു.'), ('A', 'A', 'അമിതമായ കണക്കുകൾ വിശ്വാസം കളയും.'), ('V', 'wide', 'കണക്കുകൾ റിയലിസ്റ്റിക് ആയിരിക്കണം.')],
 'യാഥാർത്ഥ്യബോധമുള്ള കണക്കുകൾ,\nവിശ്വാസ്യത നൽകുന്നു.', topics.CTAS['fp'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ മുന്നിൽ അമിതമായ കണക്കുകൾ അവതരിപ്പിച്ചാൽ വിശ്വാസ്യത കുറയും. ബിസിനസ് ട്രാക്ഷന് അനുസരിച്ചുള്ള കണക്കുകൾ നൽകുക. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Inflated numbers lose trust with investors. Always keep your projections realistic and tied to traction.',
 cap_mg='Investerst पेनलin munnil amithaya kanakukal avatharppichal viswasasya kurayum. Ithu shradhikkuka.')

