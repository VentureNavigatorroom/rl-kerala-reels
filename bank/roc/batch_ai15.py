# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd101', 'new_company_roc', 'B', 'office', 'കമ്പനി തുടങ്ങി\n180 ദിവസത്തിനകം\nചെയ്യാത്ത കാര്യം', [('A', 'wide', 'രാഹുലേ, പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്തു.'), ('V', 'V', 'നേഹ, തുടങ്ങിയിട്ട് അഞ്ച് മാസമായി.'), ('A', 'A', 'ഇൻകോർപ്പറേഷൻ കഴിഞ്ഞ് 180 ദിവസത്തിനകം ഫോം ഐ.എൻ.സി ഇരുപത് എ സമർപ്പിക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ പ്രശ്നം വരുമല്ലേ.')],
 'സമയപരിധി പാലിക്കുക\nനടപടി ഒഴിവാക്കാം', topics.CTAS['roc'][1], theme='faq',
 cap_ml='പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തുടങ്ങിയ ഉടനെ ശ്രദ്ധിക്കേണ്ട പ്രധാന നിയമം. 180 ദിവസത്തിനകം ഐ.എൻ.സി ഇരുപത് എ നൽകാൻ മറക്കരുത്. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important compliance rule for new companies regarding form INC-20A within 180 days. Share this with your business partners.',
 cap_mg='Puthiya company thudangiyodukam sradhikkenda niyamam. 180 divasathinakam INC-20A nalkuka. Share this with your business partners.')

duo('rct102', 'new_company_roc', 'A', 'library', '3 കാര്യം:\nആദ്യ വർഷം\nഓർക്കേണ്ട തീയതികൾ', [('A', 'wide', 'അനൂപേ, ആദ്യ ഓഡിറ്ററെ നിയമിക്കേണ്ടത് എപ്പോഴാണ്?'), ('V', 'V', 'ഗ്രീഷ്മേ, മുപ്പത് ദിവസത്തിനകം നിയമിക്കണം.'), ('A', 'A', 'പിന്നെ എജിഎം നടത്തേണ്ടത് സെപ്റ്റംബർ മുപ്പതിനകം.'), ('V', 'wide', 'കൃത്യമായി ഫയൽ ചെയ്യുക.')],
 'ആദ്യ വർഷം തൊട്ട്\nകൃത്യത പാലിക്കുക', topics.CTAS['roc'][0], theme='tip',
 cap_ml='കമ്പനിയുടെ ആദ്യ വർഷം ഓർക്കേണ്ട പ്രധാന തീയതികൾ എന്തൊക്കെയാണ്? ഓഡിറ്റർ നിയമനവും എജിഎമ്മും സമയത്ത് ചെയ്യുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="Important dates to remember for your company's first year. Share this with your business partners.",
 cap_mg='Companyude aadhya varsham orkenda thieyathikal. Auditor niyamanavum AGM-um samayathu cheyyuka. Share this with your business partners.')

duo('rcd104', 'late_filer', 'B', 'metro', 'ഒരു ഫോം വൈകിയാൽ\nഅടുത്തത് വരുന്നത്\nഎങ്ങനെയാണ്?', [('A', 'wide', 'കിരണേ, ഓഡിറ്റ് റിപ്പോർട്ടും വാർഷിക റിട്ടേണും നൽകാൻ വൈകി.'), ('V', 'V', 'അഞ്ജലീ, ഓരോ ഫോമിനും എത്രയാണ് പിഴ?'), ('A', 'A', 'ഒരു ദിവസത്തിന് ഒരു ഫോമിന് നൂറ് രൂപ വെച്ച് ലേറ്റ് ഫീ വരും.'), ('V', 'wide', 'വൈകിയാൽ തുക കൂടിക്കൊണ്ടിരിക്കും.')],
 'വൈകുംതോറും പിഴ\nകൂടിക്കൊണ്ടിരിക്കും', topics.CTAS['roc'][0], theme='faq',
 cap_ml='ആർഒസി ഫയലിംഗ് വൈകിയാൽ വരുന്ന ലേറ്റ് ഫീ എങ്ങനെ കണക്കാക്കുന്നു? കൃത്യസമയത്ത് രേഖകൾ സമർപ്പിക്കാൻ ശ്രദ്ധിക്കുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How late fees accumulate for delayed ROC filings. Share this with your business partners.',
 cap_mg='ROC filing vaikiyal varunna late fee engane kanakkunnu. Kruthyasamayathu rekhakal samarpikkuka. Share this with your business partners.')

duo('rcd105', 'llp_owner', 'A', 'home', 'എൽഎൽപി ഉടമകൾ\nമറക്കരുതാത്ത\nരണ്ട് തീയതികൾ', [('A', 'wide', 'അരുണേ, എൽഎൽപിക്ക് കമ്പനിയെക്കാൾ ഫയലിംഗ് കുറവല്ലേ.'), ('V', 'V', 'സ്നേഹേ, രണ്ട് പ്രധാന ഫോമുകൾ ഉണ്ടല്ലോ.'), ('A', 'A', 'ഫോം പതിനൊന്നും ഫോം എട്ടും കൃത്യം സമയത്ത് നൽകണം.'), ('V', 'wide', 'അത് മറന്നു പോകാൻ സാധ്യതയുണ്ട്.')],
 'ഫോം പതിനൊന്നും എട്ടും\nസമയത്ത് നൽകുക', topics.CTAS['roc'][1], theme='new',
 cap_ml='ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ് സ്ഥാപനങ്ങളുടെ പ്രധാന വാർഷിക ഫയലിംഗ് തീയതികൾ. കൃത്യസമയത്ത് ഫോം പതിനൊന്നും ഫോം എട്ടും നൽകുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important annual filing dates for Limited Liability Partnerships. Share this with your business partners.',
 cap_mg='LLP sthapanangalude pradhana varshika filing thieyathikal. Kruthyasamayathu Form 11-um Form 8-um nalkuka. Share this with your business partners.')

duo('rcd106', 'late_filer', 'A', 'classroom', 'മൂന്ന് വർഷം\nഫയലിംഗ് മുടങ്ങിയാൽ\nസംഭവിക്കുന്നത്', [('A', 'wide', 'ആദർശേ, തുടർച്ചയായി മൂന്ന് വർഷം റിട്ടേൺ കൊടുത്തില്ല.'), ('V', 'V', 'നിമ്മീ, ഇനി എന്താണ് കുഴപ്പം?'), ('A', 'A', 'ഡയറക്ടർമാരെ അഞ്ച് വർഷത്തേക്ക് അയോഗ്യരാക്കാം.'), ('V', 'wide', 'കമ്പനിയുടെ രജിസ്ട്രേഷനും റദ്ദാക്കാം.')],
 'തുടർച്ചയായ വീഴ്ച\nവലിയ തിരിച്ചടിയാകും', topics.CTAS['roc'][1], theme='faq',
 cap_ml='തുടർച്ചയായി മൂന്ന് വർഷം ഫയലിംഗ് മുടങ്ങിയാൽ ഡയറക്ടർമാർക്ക് അയോഗ്യതയും കമ്പനിക്ക് സ്ട്രൈക്ക് ഓഫ് നടപടിയും വരാം. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Consequences of missing company filings for three consecutive years. Share this with your business partners.',
 cap_mg='Thudarchയായി moonu varsham filing mudanniyal directorsukku ayogyathayum companykku strike-off nadapadiyum varam. Share this with your business partners.')

