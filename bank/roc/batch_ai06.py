# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd052', 'dormant_company', 'A', 'office', 'കമ്പനിയിൽ പൂജ്യമാണ് ബിസിനസ്', [('A', 'wide', 'രാഹുലേ, ഈ വർഷം ഒരു ഇടപാടും നടന്നിട്ടില്ല.'), ('V', 'V', 'നേഹ, അപ്പോൾ പിന്നെ ആനുവൽ ഫയലിംഗ് വേണോ?'), ('A', 'A', 'ബിസിനസ് ഇല്ലെങ്കിലും ROC ഫയലിംഗ് നിർബന്ധമാണ്.'), ('V', 'wide', 'റിട്ടേൺ നൽകിയില്ലെങ്കിൽ കമ്പനി പൂട്ടും.')],
 'ഇടപാടുകൾ ഇല്ലെങ്കിലും\nഫയലിംഗ് മുടക്കരുത്', topics.CTAS['roc'][0], theme='faq',
 cap_ml='ബിസിനസ് നടന്നിട്ടില്ലെങ്കിലും കമ്പനിയുടെ വാർഷിക ഫയലിംഗ് മുടക്കരുത്. ഇല്ലെങ്കിൽ വലിയ പ്രത്യാഘാതം ഉണ്ടാകും. നിങ്ങളുടെ കമ്പനിയുടെ ആനുവൽ ഫയലിംഗ് നില അറിയാൻ ROC എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Even if your company has zero business activity, annual filing is mandatory. Skipping it can lead to severe penalties. Comment ROC to check your status.',
 cap_mg='ബിസിനസ് ഒന്നും ഇല്ലെങ്കിലും കമ്പനിയുടെ വാർഷിക ഫയലിംഗ് മസ്റ്റ് ആണ്. ഇത് മിസ്സ് ചെയ്താൽ പണി കിട്ടും. ഡീറ്റെയ്ൽസിന് ROC എന്ന് കമന്റ് ചെയ്യൂ.')

duo('rct053', 'new_company_roc', 'B', 'library', '3 കാര്യം: പുതിയ കമ്പനി ഉടമകൾ', [('A', 'wide', 'അനൂപേ, കമ്പനി രജിസ്റ്റർ ചെയ്തു, ഇനി സമാധാനമായിരിക്കാം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യ വർഷം ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'ആദ്യ ഓഡിറ്ററെ നിയമിക്കണം, പിന്നെ INC-20A കൊടുക്കണം.'), ('V', 'wide', 'തുടക്കത്തിലെ ഈ നിയമങ്ങൾ തെറ്റിക്കരുത്.')],
 'പുതിയ കമ്പനിയാണെങ്കിൽ\nതുടക്കത്തിൽ തന്നെ ശ്രദ്ധിക്കുക', topics.CTAS['roc'][1], theme='tip',
 cap_ml='പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തുടങ്ങിയവർ ആദ്യ മാസങ്ങളിൽ തന്നെ ഓഡിറ്റർ നിയമനവും മറ്റു പ്രാരംഭ നടപടികളും പൂർത്തിയാക്കണം. കൂടുതൽ അറിയാൻ FILING എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='New private limited company owners must complete initial compliances like auditor appointment and INC-20A filing on time. Comment FILING to know more.',
 cap_mg='പുതിയ കമ്പനി തുടങ്ങിയ ഉടനെ ചെയ്യേണ്ട ചില പ്രധാന കാര്യങ്ങൾ ഉണ്ട്. ഇത് മറക്കരുത്. കൂടുതൽ അറിയാൻ FILING എന്ന് കമന്റ് ചെയ്യൂ.')

duo('rcd055', 'llp_owner', 'B', 'home', 'എൽഎൽപിക്ക് ഓഡിറ്റ് ഇല്ലല്ലോ പിന്നെ', [('A', 'wide', 'അരുണേ, ഞങ്ങളുടെ സ്ഥാപനം എൽഎൽപി ആണ്.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്തിനാണ് ഈ റിട്ടേണുകൾ?'), ('A', 'A', 'ഫോം പതിനൊന്നും എട്ടും കൃത്യമായി നൽകണം.'), ('V', 'wide', 'ബിസിനസ് ഇല്ലെങ്കിലും ഈ ഫയലിംഗ് വേണം.')],
 'എൽഎൽപി ആയാലും\nറിട്ടേണുകൾ നിർബന്ധമാണ്', topics.CTAS['roc'][0], theme='faq',
 cap_ml='കമ്പനി അല്ല എൽഎൽപി ആണെങ്കിലും വാർഷിക റിട്ടേണുകളും ഫോം പതിനൊന്നും എട്ടും കൃത്യസമയത്ത് നൽകിയിരിക്കണം. സംശയങ്ങൾക്ക് ROC എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Even if it is an LLP and not a company, annual filings like Form 11 and Form 8 are mandatory. Comment ROC for your queries.',
 cap_mg='എൽഎൽപി ആയാലും റിട്ടേണുകൾ ഫയൽ ചെയ്യാതിരിക്കാൻ പറ്റില്ല. ഫോം പതിനൊന്നും എട്ടും മസ്റ്റ് ആണ്. കൂടുതൽ അറിയാൻ ROC എന്ന് കമന്റ് ചെയ്യൂ.')

duo('rcd057', 'late_filer', 'A', 'hospital', 'തുടർച്ചയായി മൂന്നു വർഷം മുടങ്ങിയാൽ', [('A', 'wide', 'ജോസഫേ, ഫയലിംഗ് മുടങ്ങി മൂന്ന് വർഷമായി.'), ('V', 'V', 'ലക്ഷ്മീ, ഇനി ചെറിയൊരു പിഴ അടച്ചാൽ മതിയോ?'), ('A', 'A', 'ഡയറക്ടർമാർ അഞ്ചു വർഷത്തേക്ക് അയോഗ്യരാകും.'), ('V', 'wide', 'കമ്പനിയുടെ രജിസ്ട്രേഷനും റദ്ദാക്കപ്പെടും.')],
 'തുടർച്ചയായ വീഴ്ചകൾ\nകമ്പനിയെ ഇല്ലാതാക്കും', topics.CTAS['roc'][0], theme='crm',
 cap_ml='തുടർച്ചയായി മൂന്നു വർഷം റിട്ടേൺ ഫയൽ ചെയ്യാതിരുന്നാൽ ഡയറക്ടർമാർ അയോഗ്യരാകുകയും കമ്പനി സ്ട്രൈക്ക് ഓഫ് ചെയ്യപ്പെടുകയും ചെയ്യും. അറിയാൻ ROC എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Failing to file returns for three consecutive years can disqualify directors and strike off the company. Comment ROC to know more.',
 cap_mg='തുടർച്ചയായി മൂന്ന് വർഷം ഫയലിംഗ് മുടങ്ങിയാൽ ഡയറക്ടർമാർക്ക് വിലക്ക് വരും, കമ്പനിയും പോകും. ഡീറ്റെയ്ൽസിന് ROC എന്ന് കമന്റ് ചെയ്യൂ.')

duo('rct058', 'new_company_roc', 'B', 'office', 'കൂട്ടുകാരന് ഈ വിവരം അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, അടുത്ത മാസം പുതിയ ഷോപ്പ് തുടങ്ങുകയല്ലേ?'), ('V', 'V', 'നേഹ, കമ്പനി രജിസ്ട്രേഷൻ മാത്രം മതിയോ?'), ('A', 'A', 'ആദ്യ വർഷത്തെ ഫയലിംഗ് കാര്യങ്ങളും അറിഞ്ഞിരിക്കണം.'), ('V', 'wide', 'വൈകിയാൽ വലിയ പിഴ വരുമെന്ന് ഓർക്കുക.')],
 'പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന\nചങ്ങാതിക്ക് അയച്ചു കൊടുക്കൂ', topics.CTAS['roc'][1], theme='tip',
 cap_ml='പുതിയതായി ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഈ വിവരം ഷെയർ ചെയ്യുക. വാർഷിക ഫയലിംഗുകളെ കുറിച്ച് അറിഞ്ഞിരിക്കാൻ ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this important annual compliance update with your friend who is starting a new business venture. Send this reel to them now.',
 cap_mg='പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഈ റീൽ അയച്ചു കൊടുക്കൂ. വാർഷിക ഫയലിംഗുകളെ കുറിച്ച് അവർ അറിഞ്ഞിരിക്കട്ടെ.')

toon('rcx13', 'dormant_company', 'B', {'A': 'മനോജ്', 'B': 'അപ്പൂപ്പൻ'}, 'ബിസിനസ് പൂട്ടി.\nപിന്നെയും എന്തിനാണ്\nറിട്ടേൺ ഫയലിംഗ്?', [('A', 'അപ്പൂപ്പേ, ബിസിനസ് പൂട്ടി കിടക്കുകയല്ലേ, പിന്നെന്തിനാ റിട്ടേൺ?'), ('B', 'മനോജെ, ബിസിനസ് നടന്നില്ലെങ്കിലും ROC-യിൽ കൃത്യമായി ഫയൽ ചെയ്യണം.'), ('A', 'സാമ്പത്തിക ഇടപാടുകൾ ഒന്നും ഇല്ലെങ്കിലും ഫയൽ ചെയ്യണമോ?'), ('B', 'തീർച്ചയായും! ഔദ്യോഗികമായി കമ്പനി നിലവിലുണ്ടെങ്കിൽ റിട്ടേൺസ് വേണം.')],
 {'title': 'നിഷ്ക്രിയ കമ്പനി', 'rows': [('സ്ഥിതി', 'ഇടപാടുകൾ ഇല്ല'), ('ഫയലിംഗ്', 'നിർബന്ധം'), ('കാരണം', 'കമ്പനി നിലവിലുണ്ട്')], 'total': ('നിയമം', 'പാലിക്കുക')},
 ['ഇടപാടുകൾ ഇല്ലെങ്കിലും കമ്പനിയുടെ റിട്ടേൺസ് കൃത്യമായി ഫയൽ ചെയ്യുക.', 'ഔദ്യോഗികമായി കമ്പനി നിലവിലുള്ളിടത്തോളം കാലം കോംപ്ലയൻസുകൾ ബാധകമാണ്.'],
 'ബിസിനസ് പൂട്ടി കിടന്നാലും\nനിയമങ്ങൾ മാറില്ല.', topics.CTAS['roc'][0], mentor='B', series='മനോജിന്റെ ഉറങ്ങുന്ന കമ്പനി', ep=13, next='LLP കമ്പനിയുടെ ഫയലിംഗ് തീയതികൾ അറിയാം', scene='office', theme='faq',
 cap_ml='മനോജിന്റെ ഉറങ്ങുന്ന കമ്പനി, എപ്പിസോഡ് 13: ബിസിനസ് പൂട്ടി കിടന്നാലും റിട്ടേൺസ് ഫയൽ ചെയ്യേണ്ടതിന്റെ ആവശ്യകതയെക്കുറിച്ച് അപ്പൂപ്പൻ മനോജിന് പറഞ്ഞുകൊടുക്കുന്നു. നിഷ്ക്രിയ കമ്പനികൾക്കും നിയമങ്ങൾ ബാധകമാണോ? തുടർന്ന് അറിയാൻ ഒപ്പം ചേരൂ.\n\nROC എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Manojinte Urangunna Company, episode 13: Appuppan explains why dormant companies still need to file returns. Stay tuned to know more about compliance rules.\n\nComment ROC',
 cap_mg='Manojinte Urangunna Company, episode 13: Bisines poottikidananalum returns file cheyyande aavasyakatha appuppan manojin paranju kodukkunnu. Comment ROC')

toon('rcx14', 'llp_owner', 'B', {'A': 'മനോജ്', 'B': 'അപ്പൂപ്പൻ'}, 'എൽ.എൽ.പി. ആണ്.\nഫോം 11 ഫയലിംഗ്\nമറക്കരുത്!', [('A', 'അപ്പൂപ്പേ, LLP-ക്ക് ഏത് ഫോം ആണ് ആദ്യം ഫയൽ ചെയ്യേണ്ടത്?'), ('B', 'മനോജെ, LLP-യുടെ ഫോം 11 മെയ് 30-നകം നൽകണം.'), ('A', 'പിന്നെ അടുത്ത ഫോം എപ്പോഴാണ് നൽകേണ്ടത്?'), ('B', 'ഫോം 8 ഒക്ടോബർ 30-നകം ഫയൽ ചെയ്യണം. അതും മറക്കരുത്.')],
 {'title': 'LLP ഫയലിംഗ്', 'rows': [('ഫോം 11', 'മെയ് 30'), ('ഫോം 8', 'ഒക്ടോബർ 30'), ('ആവർത്തി', 'ഓരോ വർഷവും')], 'total': ('കൃത്യത', 'പാലിക്കുക')},
 ['LLP-യുടെ ഫോം 11 എല്ലാ വർഷവും മെയ് 30-നകം ഫയൽ ചെയ്യുക.', 'ഫോം 8 എല്ലാ വർഷവും ഒക്ടോബർ 30-നകം സമർപ്പിക്കുക.'],
 'LLP ഫയലിംഗ് തീയതികൾ\nഎപ്പോഴും ഓർക്കുക.', topics.CTAS['roc'][1], mentor='B', series='മനോജിന്റെ ഉറങ്ങുന്ന കമ്പനി', ep=14, next='അടുത്ത സീസൺ ഉടൻ', scene='office', theme='faq',
 cap_ml='മനോജിന്റെ ഉറങ്ങുന്ന കമ്പനി, എപ്പിസോഡ് 14: LLP-കളുടെ പ്രധാന ഫയലിംഗ് തീയതികളായ ഫോം 11, ഫോം 8 എന്നിവയെക്കുറിച്ച് അപ്പൂപ്പൻ വിശദീകരിക്കുന്നു. കൃത്യസമയത്ത് ഫയൽ ചെയ്യേണ്ടത് എങ്ങനെയെന്ന് അറിയാം.\n\nFILING എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Manojinte Urangunna Company, episode 14: Appuppan explains the important filing dates for LLPs, Form 11 and Form 8. Learn how to stay compliant.\n\nComment FILING',
 cap_mg='Manojinte Urangunna Company, episode 14: LLP-kalude filing theeyathikal appuppan visadeekarikunnu. Comment FILING')

