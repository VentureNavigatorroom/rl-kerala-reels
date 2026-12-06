# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd038', 'dormant_company', 'A', 'home', 'ബിസിനസ് പൂജ്യം\nഎങ്കിലും ഫയലിംഗ്\nവേണം കൂട്ടുകാരേ', [('A', 'wide', 'അരുണേ, ഈ വർഷം കമ്പനിയിൽ യാതൊരു ബിസിനസും നടന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്തിനാണ് ഫയലിംഗ് ഒക്കെ നടത്തുന്നത്?'), ('A', 'A', 'ബിസിനസ് ഇല്ലെങ്കിലും ROC റിട്ടേണുകൾ നൽകേണ്ടതുണ്ട്.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കമ്പനിയുടെ രജിസ്ട്രേഷൻ റദ്ദാക്കപ്പെടും.')],
 'പ്രവർത്തനം ഇല്ലെങ്കിലും\nറിട്ടേൺ വേണം', topics.CTAS['roc'][1], theme='crm',
 cap_ml='ബിസിനസ് ഇല്ലെങ്കിലും കമ്പനിയുടെ റിട്ടേണുകൾ കൃത്യമായി ഫയൽ ചെയ്യണം. അല്ലാത്തപക്ഷം കമ്പനി പൂട്ടാൻ ഇടയാകും.',
 cap_en='Even if your company had zero business this year, annual returns must still be filed with the MCA to keep it active.',
 cap_mg='Business illenkilum company returns file cheyyuka. Allengil company strike off cheyyum.')

duo('rcd040', 'llp_owner', 'B', 'rooftop', 'എൽഎൽപി ആണോ\nരണ്ട് തീയതി\nമറക്കല്ലേ', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ സ്ഥാപനം ഒരു എൽഎൽപി ആണ്.'), ('V', 'V', 'ആര്യേ, അതിന് കമ്പനിയുടെ അതേ നിയമങ്ങൾ ആണോ?'), ('A', 'A', 'ഫോം പതിനൊന്നും ഫോം എട്ടും കൃത്യസമയത്ത് നൽകണം.'), ('V', 'wide', 'മേയ് മുപ്പതും ഒക്ടോബർ മുപ്പതുമാണ് അവസാന തീയതി.')],
 'എൽഎൽപി ഫയലിംഗ്\nസമയബന്ധിതം', topics.CTAS['roc'][1], theme='faq',
 cap_ml='എൽഎൽപി സ്ഥാപനങ്ങൾ നിർബന്ധമായും അറിഞ്ഞിരിക്കേണ്ട ചില പ്രധാന തീയതികളുണ്ട്. ഇത് ഓർത്തു വെക്കുക.',
 cap_en='LLP owners must remember the specific due dates for filing annual forms to avoid penalties.',
 cap_mg='LLP nadathunnavar orikkalum marakkakkatha mukhyamaya theethikal ithan. Sradhikkuka.')

duo('rcd041', 'nri_director', 'B', 'library', 'നാട്ടിൽ ഇല്ലെങ്കിലും\nകെവൈസി നിർബന്ധം\nഓർക്കുക ഡയറക്ടർ', [('A', 'wide', 'അനൂപേ, ഞാൻ വിദേശത്താണ്, നാട്ടിലെ കമ്പനിയുടെ ഡയറക്ടറാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, എനിക്കും വാർഷിക കെവൈസി ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഓരോ ഡയറക്ടറും സെപ്റ്റംബർ മുപ്പതിന് മുൻപ് കെവൈസി ചെയ്യണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ഡയറക്ടറുടെ ഐഡി പ്രവർത്തനരഹിതമാകും.')],
 'വിദേശത്താണെങ്കിലും\nകെവൈസി വേണം', topics.CTAS['roc'][0], theme='crm',
 cap_ml='വിദേശത്ത് താമസിക്കുന്ന ഡയറക്ടർമാരും കൃത്യമായി കെവൈസി നടപടികൾ പൂർത്തിയാക്കണം. വിവരങ്ങൾ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Directors living abroad must also complete their annual KYC formalities within the deadline.',
 cap_mg='NRI directorsum annual KYC cheythee theeranam. Details ariyubavan comment cheyyuka.')

duo('rcd042', 'dormant_company', 'B', 'classroom', 'മൂന്ന് വർഷം\nമറന്നാൽ കമ്പനി\nപൂട്ടും കൂട്ടുകാരേ', [('A', 'wide', 'ആദർശേ, കുറെക്കാലമായി കമ്പനിയുടെ കാര്യങ്ങൾ നോക്കിയിട്ടില്ല.'), ('V', 'V', 'നിമ്മീ, തുടർച്ചയായി ഫയൽ ചെയ്തില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'തുടർച്ചയായി മൂന്ന് വർഷം ഫയൽ ചെയ്യാതിരുന്നാൽ പണി കിട്ടും.'), ('V', 'wide', 'ഡയറക്ടർമാരെ അഞ്ച് വർഷത്തേക്ക് അയോഗ്യരാക്കുകയും ചെയ്യും.')],
 'തുടർച്ചയായ വീഴ്ച\nവലിയ പ്രശ്നം', topics.CTAS['roc'][1], theme='faq',
 cap_ml='തുടർച്ചയായി റിട്ടേണുകൾ ഫയൽ ചെയ്യാതിരുന്നാൽ കമ്പനിയുടെ രജിസ്ട്രേഷൻ റദ്ദാക്കപ്പെടുകയും ഡയറക്ടർമാർ അയോഗ്യരാകുകയും ചെയ്യും.',
 cap_en='Failing to file returns for three consecutive years can lead to company strike-off and director disqualification.',
 cap_mg='Thudarchayayi 3 years file cheyyathirunnal company strike off aakum. Sradhikkuka.')
