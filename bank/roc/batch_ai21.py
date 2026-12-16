# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd135', 'dormant_company', 'B', 'office', 'ഈ വർഷം ബിസിനസ് ഒന്നും ചെയ്തില്ല,\nപിന്നെ എന്തിനാണ് ROC ഫയലിംഗ്?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് ഇല്ലെങ്കിലും കമ്പനിയുടെ കണക്കുകൾ നൽകണം.'), ('V', 'V', 'നേഹ, രജിസ്ട്രേഷൻ എടുത്താൽ പിന്നെ ഫയലിംഗ് നിർബന്ധമാണ്.'), ('A', 'A', 'പ്രവർത്തിച്ചില്ലെങ്കിലും വാർഷിക വിവരങ്ങൾ നൽകണം.'), ('V', 'wide', 'മറന്നാൽ വലിയ പിഴ വരാൻ സാധ്യതയുണ്ട്.')],
 'ബിസിനസ് ഇല്ലാതിരുന്നാലും\nഫയലിംഗ് മുടക്കരുത്.', topics.CTAS['roc'][0], theme='faq',
 cap_ml='ബിസിനസ് നടന്നിട്ടില്ലെങ്കിലും കമ്പനിയുടെ വാർഷിക ഫയലിംഗ് ഒഴിവാക്കാൻ പറ്റില്ല. നിയമപ്രകാരം എല്ലാ കമ്പനികളും ഇത് ചെയ്യേണ്ടതുണ്ട്.',
 cap_en="Even if your company has no business activity, annual ROC filing is mandatory. Don't skip it.",
 cap_mg='Business illengilum company-ude annual filing mudakkaruthu. നിയമപ്രകാരം ഇത് വളരെ പ്രധാനമാണ്.')

duo('rcd136', 'new_company_roc', 'A', 'metro', 'കമ്പനി തുടങ്ങി 180 ദിവസത്തിനുള്ളിൽ\nഈ കാര്യം ചെയ്തില്ലെങ്കിൽ പണി കിട്ടും', [('A', 'wide', 'കിരണേ, പുതിയ കമ്പനികൾ തുടക്കത്തിൽ ചെയ്യുന്ന വലിയ തെറ്റാണിത്.'), ('V', 'V', 'അഞ്ജലീ, അത് എന്താണെന്ന് പലർക്കും കൃത്യമായി അറിയില്ല.'), ('A', 'A', 'കമ്പനി തുടങ്ങി ആദ്യ മാസങ്ങളിൽ തന്നെ INC-20A നൽകണം.'), ('V', 'wide', 'ഓഹരി തുക അടച്ചതിന്റെ രേഖകൾ കൃത്യമായി സമർപ്പിക്കണം.')],
 'തുടക്കത്തിലെ വീഴ്ചകൾ\nകമ്പനിയെ ബാധിക്കും.', topics.CTAS['roc'][1], theme='new',
 cap_ml='പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്തു കഴിഞ്ഞാൽ നിശ്ചിത ദിവസത്തിനുള്ളിൽ ചെയ്യേണ്ട ഒരു പ്രധാന കാര്യമാണിത്.',
 cap_en='New companies must complete specific compliance steps within the first few months of incorporation.',
 cap_mg='Puthiya company thudangiyal kooti cheyyenda oru mukhyamaya karyam ithaanu.')

duo('rcd138', 'llp_owner', 'B', 'library', 'LLP ആണ്, കമ്പനി അല്ല,\nപിന്നെ എന്തിനാണ് രണ്ട് ഫയലിംഗ്?', [('A', 'wide', 'അനൂപേ, എൽഎൽപി ഉടമകൾ പലപ്പോഴും തെറ്റിദ്ധരിക്കുന്ന കാര്യമാണിത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഫോം 11-ഉം ഫോം 8-ഉം കൃത്യമായി നൽകേണ്ടതുണ്ട്.'), ('A', 'A', 'ബിസിനസ് നടന്നില്ലെങ്കിലും ഈ റിട്ടേണുകൾ നൽകണം.'), ('V', 'wide', 'നിയമപ്രകാരം ഇത് രണ്ടും നിർബന്ധമാണ്.')],
 'എൽഎൽപികൾക്കും ഉണ്ട്\nവാർഷിക ഫയലിംഗുകൾ.', topics.CTAS['roc'][1], theme='faq',
 cap_ml='ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ബാധകമായ പ്രധാന വാർഷിക ഫയലിംഗുകൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en='Learn about the mandatory annual filings required for LLP businesses.',
 cap_mg='LLP business nadathunnavar ariyillaatha chila mukhyamaya filing விவரങ്ങൾ.')

duo('rcd139', 'late_filer', 'A', 'classroom', 'മൂന്ന് വർഷം ഫയലിംഗ് മുടങ്ങിയാൽ\nകമ്പനി പൂട്ടാൻ നോക്കിക്കോ', [('A', 'wide', 'ആദർശേ, തുടർച്ചയായി കണക്കുകൾ നൽകാത്ത കമ്പനികൾക്കെതിരെ കർശന നടപടിയുണ്ടാകും.'), ('V', 'V', 'നിമ്മീ, ഡയറക്ടർമാരെ അയോഗ്യരാക്കാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'കമ്പനിയുടെ പേര് രജിസ്ട്രിയിൽ നിന്ന് നീക്കം ചെയ്യാം.'), ('V', 'wide', 'ഇത്തരം സാഹചര്യം ഒഴിവാക്കാൻ വർഷം തോറും ഫയൽ ചെയ്യുക.')],
 'തുടർച്ചയായ വീഴ്ചകൾ\nകമ്പനിയെ ഇല്ലാതാക്കാം.', topics.CTAS['roc'][1], theme='new',
 cap_ml='കമ്പനിയുടെ വാർഷിക ഫയലിംഗ് വർഷങ്ങളോളം മുടങ്ങിയാൽ ഉണ്ടാകുന്ന ഗുരുതരമായ പ്രത്യാഘാതങ്ങൾ.',
 cap_en='Severe consequences of neglecting company compliance filings for three consecutive years.',
 cap_mg='Moonnu varsham filing mudakkiyaal varunna aabathukal.')

