# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd078', 'new_company_roc', 'A', 'office', 'കമ്പനി തുടങ്ങി, ആദ്യ ഓഡിറ്റർ ആര്?', [('A', 'wide', 'രാഹുലേ, ആദ്യ ഓഡിറെ നിയമിക്കാൻ സമയം എത്രയാ?'), ('V', 'V', 'നേഹ, മുപ്പത് ദിവസത്തിനകം വേണം എന്ന് കേട്ടു.'), ('A', 'A', 'അതെ, കമ്പനി രജിസ്റ്റർ ചെയ്ത് മുപ്പത് ദിവസത്തിനകം.'), ('V', 'wide', 'ആദ്യം തന്നെ ഓഡിറ്ററെ വെക്കുന്നത് മറക്കരുത്.')],
 'ആദ്യ ഓഡിറ്റർ നിയമനം\nകൃത്യസമയത്ത് ചെയ്യുക', topics.CTAS['roc'][0], theme='faq',
 cap_ml='കമ്പനി തുടങ്ങി മുപ്പത് ദിവസത്തിനകം ആദ്യ ഓഡിറ്ററെ നിയമിക്കണം. ഇത് മറന്നുപോകാൻ സാധ്യതയുള്ള ഒരു കാര്യമാണ്. നിങ്ങളുടെ ബിസിനസ് സംബന്ധമായ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='The first auditor must be appointed within thirty days of company incorporation. Do not miss this timeline. Ask your business doubts.',
 cap_mg='Company thudangi thirty daysinakam first auditore niyamikkanam. Idhu marannu pokan sadhyathayulla karyamanu. Ningalude doubts chodikkoo.')

duo('rcd081', 'llp_owner', 'B', 'library', 'എൽഎൽപി ഫയലിങ് തീയതികൾ മറക്കരുത്', [('A', 'wide', 'അനൂപേ, എൽഎൽപിയുടെ വാർഷിക റിട്ടേണുകൾ എപ്പോഴാ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഫോം പതിനൊന്ന് മെയ് മുപ്പതിനകം നൽകണം.'), ('A', 'A', 'പിന്നെ അക്കൗണ്ട്സ് ഫോം എപ്പോഴാ?'), ('V', 'wide', 'ഫോം എട്ട് ഒക്ടോബർ മുപ്പതിനകം നൽകണം.')],
 'ഫോം പതിനൊന്നും എട്ടും\nസമയത്ത് നൽകുക', topics.CTAS['roc'][1], theme='new',
 cap_ml='ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ് അഥവാ എൽഎൽപിയുടെ ഫോം പതിനൊന്ന് മെയ് മുപ്പതിനകവും ഫോം എട്ട് ഒക്ടോബർ മുപ്പതിനകവും നൽകണം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='LLP Form 11 is due by 30 May and Form 8 by 30 October. Comment for more details.',
 cap_mg='LLP Form 11 30 Maykkagum Form 8 30 Octoberkkagum nalkanam. Kooduthal vivarangalkku comment cheyyoo.')

duo('rcd082', 'nri_director', 'A', 'metro', 'എൻആർഐ ഡയറക്ടർമാരുടെ കെവൈസി നിർബന്ധം', [('A', 'wide', 'കിരണേ, ദുബായിൽ ഉള്ള ഡയറക്ടർ കെവൈസി ചെയ്യേണ്ടേ?'), ('V', 'V', 'അഞ്ജലീ, തീർച്ചയായും, എല്ലാ ഡയറക്ടർമാരും ചെയ്യണം.'), ('A', 'A', 'എപ്പോഴാണ് ഇതിന്റെ അവസാന തീയതി?'), ('V', 'wide', 'ഓരോ വർഷവും സെപ്റ്റംബർ മുപ്പതിനകം ചെയ്യണം.')],
 'എല്ലാ ഡയറക്ടർമാരും\nകെവൈസി പൂർത്തിയാക്കുക', topics.CTAS['roc'][0], theme='faq',
 cap_ml='കമ്പനിയിലെ എല്ലാ ഡയറക്ടർമാരും ഡിഐആർ മൂന്ന് കെവൈസി ഓരോ വർഷവും സെപ്റ്റംബർ മുപ്പതിനകം പൂർത്തിയാക്കണം. ഇത് പ്രവാസികൾക്കും ബാധകമാണ്. സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Every director must complete DIR-3 KYC by 30 September every year. This applies to NRI directors too. Ask your doubts.',
 cap_mg='Ella directorsum DIR-3 KYC every year 30 Septembernu munpu complete cheyyanam. Idhu NRI directorskum badhakamu.')

duo('rct084', 'new_company_roc', 'B', 'classroom', '3 കാര്യം: കമ്പനി വാർഷിക ഫയലിങ്', [('A', 'wide', 'ആദർശേ, വാർഷിക ഫയലിംഗിന് പ്രധാനമായി മൂന്ന് കാര്യങ്ങൾ.'), ('V', 'V', 'നിമ്മീ, ആദ്യം എജിഎം നടത്തുക, പിന്നെ എഒസി ഫോം.'), ('A', 'A', 'അതിനുശേഷം എംജിടി ഫോം കൂടി സമർപ്പിക്കണം.'), ('V', 'wide', 'തീയതികൾ തെറ്റിക്കാതെ കൃത്യമായി ചെയ്യുക.')],
 'എജിഎമും ഫോമുകളും\nകൃത്യസമയത്ത് നൽകുക', topics.CTAS['roc'][0], theme='tip',
 cap_ml='കമ്പനിയുടെ വാർഷിക ഫയലിംഗിനായി എജിഎം, എഒസി നാല്, എംജിടി ഏഴ് എന്നീ പ്രധാന കാര്യങ്ങൾ സമയത്ത് ചെയ്യണം. ഈ ടിപ്പ് കൂട്ടുകാരിൽ എത്തിക്കൂ.',
 cap_en='Annual compliance involves holding AGM and filing AOC-4 and MGT-7 on time. Send this reel to a friend starting a business.',
 cap_mg='Annual complianceinu AGM, AOC-4, MGT-7 samayathu cheyyanam. Send this reel to your friend starting a business.')

