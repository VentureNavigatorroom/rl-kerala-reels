# roc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd124', 'new_company_roc', 'A', 'office', 'കമ്പനിയുടെ ആദ്യ ഓഡിറ്ററെ\nമാസത്തിനുള്ളിൽ വെച്ചില്ലെങ്കിൽ?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ ആദ്യ ഓഡിറ്ററെ നിയമിക്കാൻ വൈകിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'നേഹ, ഇത്ര പെട്ടെന്ന് ഓഡിറ്ററെ വെക്കണമെന്നുണ്ടോ?'), ('A', 'A', 'കമ്പനി തുടങ്ങി മുപ്പത് ദിവസത്തിനകം ആദ്യ ഓഡിറ്ററെ നിയമിക്കണം.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ഇത് ചെയ്തില്ലെങ്കിൽ പിന്നീട് വലിയ പിഴ വരും.')],
 'കമ്പനി തുടങ്ങുമ്പോൾ\nനിയമങ്ങൾ കൃത്യമാക്കൂ', topics.CTAS['roc'][0], theme='faq',
 cap_ml='പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്താൽ 30 ദിവസത്തിനകം ആദ്യ ഓഡിറ്ററെ നിയമിക്കണം. ഇത് വൈകിയാൽ ഭാവിയിൽ വലിയ പിഴ വരാൻ സാധ്യതയുണ്ട്. നിങ്ങളുടെ ബിസിനസ് കൃത്യമായി നടക്കാൻ നിയമപരമായ കാര്യങ്ങൾ സമയബന്ധിതമായി ചെയ്യുക. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്കും ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Appointing the first auditor within 30 days of incorporating a private limited company is mandatory under MCA rules. Delaying this can lead to penalties and compliance issues later. Share this with new founders.',
 cap_mg='Puthiyah company thudangiyal 30 divasathinakam aadhya auditor-e niyamikkanam. Ithu vaikiyal pinne valiya piza varum. Ningalude business friends-nu ithu share cheyyu.')

duo('rcd125', 'late_filer', 'B', 'gym', 'കമ്പനിയുടെ ROC ഫയലിംഗ്\nവൈകിയാൽ വലിയ പിഴ!', [('A', 'wide', 'ജസ്റ്റിനേ, കമ്പനിയുടെ ROC ഫയലിംഗ് രണ്ട് മാസം വൈകിപ്പോയി.'), ('V', 'V', 'റിയാ, അതിന് വലിയ തുക പിഴ അടക്കേണ്ടി വരുമോ?'), ('A', 'A', 'ഓരോ ദിവസത്തിനും കൃത്യം നൂറ് രൂപ വെച്ച് പിഴ കൂടും.'), ('V', 'wide', 'പരിധിയില്ലാതെ പിഴ കൂടുന്നത് ഒഴിവാക്കാൻ ഉടൻ ഫയൽ ചെയ്യുക.')],
 'ഫയലിംഗ് വൈകിയാൽ\nപിഴ ദിവസം എണ്ണും', topics.CTAS['roc'][1], theme='crm',
 cap_ml='കമ്പനിയുടെ ROC ഫയലിംഗ് വൈകുന്ന ഓരോ ദിവസത്തിനും നൂറ് രൂപ വീതം പിഴ ഈടാക്കും. ഇതിന് പരിധി ഒന്നുമില്ല. സമയം കഴിയുന്നതിന് മുൻപ് തന്നെ ഫയലിംഗ് പൂർത്തിയാക്കുക. വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Late filing of ROC forms incurs a late fee of Rs 100 per day with no upper limit. Complete your company annual filings on time to avoid heavy penalties. Comment for details.',
 cap_mg='Company-yuda ROC filing vaikkunnara oro divasathinum nuro roopa vechu piza varum. Samayam kazhiyunna munpu thanne filing poorthiyaakku. Vivarangalkkayi comment cheyyu.')

duo('rcd126', 'dormant_company', 'A', 'home', 'കച്ചവടം ഇല്ലാത്ത കമ്പനിക്ക്\nROC ഫയലിംഗ് വേണമെന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, കമ്പനിയിൽ കച്ചവടം ഒന്നുമില്ല, എന്തിനാണ് ROC ഫയലിംഗ്?'), ('V', 'V', 'സ്നേഹേ, വരുമാനം ഇല്ലെങ്കിലും ഫയൽ ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'ബിസിനസ് നടന്നില്ലെങ്കിലും എല്ലാ വർഷവും ഫോമുകൾ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ഡയറക്ടർ സ്ഥാനത്തിന് വരും വർഷങ്ങളിൽ വിലക്ക് വരാം.')],
 'വരുമാനം ഇല്ലെങ്കിലും\nഫയലിംഗ് നിർബന്ധമാണ്', topics.CTAS['roc'][0], theme='faq',
 cap_ml='കമ്പനിയിൽ വരുമാനം ഒന്നും ഉണ്ടായില്ലെങ്കിലും എല്ലാ വർഷവും കൃത്യമായി ROC ഫയലിംഗ് നടത്തണം. മൂന്ന് വർഷം തുടർച്ചയായി ഫയൽ ചെയ്തില്ലെങ്കിൽ ഡയറക്ടർമാർക്ക് അഞ്ച് വർഷത്തേക്ക് വിലക്ക് വരാം. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യുക.',
 cap_en='Even with zero business or revenue, a Private Limited company must complete its annual ROC filing. Non-filing for 3 years can disqualify directors for 5 years. Comment to learn more.',
 cap_mg='Company-yil business onnum illengilum ella varshavum ROC filing cheyyanam. 3 varsham cheythillengil directors-ne 5 varshathekku disqualify cheyyam. Doubt-ukalkku comment cheyyu.')

duo('rcd127', 'llp_owner', 'B', 'rooftop', 'LLP ഫയലിംഗ് തീയതികൾ\nഓർമ്മയിലുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, LLP ഫയലിംഗ് തീയതികൾ മറന്നുപോയാൽ പ്രശ്നമാകുമോ?'), ('V', 'V', 'ആര്യേ, എപ്പോഴൊക്കെയാണ് പ്രധാന ഫോമുകൾ അയക്കേണ്ടത്?'), ('A', 'A', 'മേയ് മുപ്പതിന് മുൻപ് ഫോം 11-ഉം ഒക്ടോബർ മുപ്പതിന് ഫോം 8-ഉം നൽകണം.'), ('V', 'wide', 'വ്യവസ്ഥകൾ പാലിച്ചില്ലെങ്കിൽ ദിവസേന വലിയ പിഴ വരും.')],
 'LLP ഫയലിംഗ്\nകൃത്യസമയത്ത് പൂർത്തിയാക്കൂ', topics.CTAS['roc'][1], theme='new',
 cap_ml='LLP ഉടമകൾ ഫോം 11 മേയ് 30-നകവും ഫോം 8 ഒക്ടോബർ 30-നകവും സമർപ്പിക്കണം. കച്ചവടം നടന്നിട്ടില്ലെങ്കിലും ഈ ഫയലിംഗ് നിർബന്ധമാണ്. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='LLP annual compliance requires Form 11 by 30 May and Form 8 by 30 October every year. These apply even if there is zero turnover. Comment below for filing help.',
 cap_mg='LLP thudangiyavar Form 11 May 30-num Form 8 October 30-num munpu file cheyyanam. Business illengilum ithu nirbandham aanu. Kooduthal ariyan comment cheyyu.')

duo('rcd128', 'nri_director', 'A', 'metro', 'ഡയറക്ടർമാരുടെ DIR-3 KYC\nസെപ്റ്റംബർ 30-ന് മുൻപ് ചെയ്യണം!', [('A', 'wide', 'കിരണേ, ഗൾഫിലുള്ള ഡയറക്ടർമാരുടെ DIR-3 KYC ചെയ്യാൻ മറന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് നാട്ടിൽ വന്ന് തന്നെ ചെയ്യണമെന്നുണ്ടോ?'), ('A', 'A', 'ഓൺലൈനായി സെപ്റ്റംബർ മുപ്പതിന് മുൻപ് ചെയ്യാം.'), ('V', 'wide', 'സമയത്ത് ചെയ്തില്ലെങ്കിൽ ഡയറക്ടർ ഐഡി ബ്ലോക്ക് ആകും.')],
 'DIR-3 KYC\nസമയബന്ധിതമായി തീർക്കൂ', topics.CTAS['roc'][0], theme='crm',
 cap_ml='എല്ലാ കമ്പനി ഡയറക്ടർമാരും സെപ്റ്റംബർ 30-ന് മുൻപായി DIR-3 KYC പൂർത്തിയാക്കണം. ഗൾഫിലുള്ള ഡയറക്ടർമാർക്കും ഓൺലൈനായി ഇത് ചെയ്യാം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Every company director must complete their DIR-3 KYC before 30 September annually. Non-compliance leads to DIN deactivation. Comment for compliance assistance.',
 cap_mg='Ella company director-marum September 30-nu munpu DIR-3 KYC cheyyanam. Gulf-il ulla directors-num online aayi cheyyam. Kooduthal ariyan comment cheyyu.')

duo('rcd129', 'late_filer', 'B', 'library', 'കമ്പനി ഡയറക്ടർമാർ അറിയാൻ\nവർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ!', [('A', 'wide', 'അനൂപേ, തുടർച്ചയായി മൂന്ന് വർഷം കമ്പനി ഫയലിംഗ് നടത്തിയില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി കമ്പനി മാത്രം അടച്ചുപൂട്ടിയാൽ പോരെ?'), ('A', 'A', 'ഡയറക്ടർമാർക്ക് അഞ്ച് വർഷത്തേക്ക് പുതിയ കമ്പനിയിൽ വിലക്ക് വരും.'), ('V', 'wide', 'കൂടാതെ പഴയ കമ്പനി രജിസ്ട്രേഷൻ റദ്ദാക്കുകയും ചെയ്യാം.')],
 'നാട്ടിൽ ബിസിനസ് ചെയ്യുന്ന\nസുഹൃത്തിന് അയച്ചു നൽകൂ', topics.CTAS['roc'][1], theme='new',
 cap_ml='മൂന്ന് വർഷം തുടർച്ചയായി കമ്പനി ഫയലിംഗ് നടത്തിയില്ലെങ്കിൽ ഡയറക്ടർമാരെ അഞ്ച് വർഷത്തേക്ക് അയോഗ്യരാക്കും. കൂടാതെ കമ്പനി റദ്ദാക്കപ്പെടാം. ഈ വിവരം നാട്ടിൽ ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു നൽകൂ.',
 cap_en='Failing to file company returns for 3 consecutive years can disqualify directors for 5 years and strike off the company. Share this video with a friend running a business in Kerala.',
 cap_mg='Thudarchayayi 3 varsham filing cheythillengil directors-ne 5 varshathekku disqualify cheyyam. Ithu naattil business cheyyaan agrahikkunna ningalude suhruthinu ayachu nalku.')

duo('rct130', 'new_company_roc', 'B', 'beach', '3 കാര്യങ്ങൾ:\nപുതിയ കമ്പനിയുടെ ROC ഫയലിംഗ്!', [('A', 'wide', 'നിഖിലേ, പുതിയ കമ്പനി തുടങ്ങുമ്പോൾ ഓർക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ദിവ്യേ, ആദ്യത്തെ കുറച്ചു മാസങ്ങളിൽ ചെയ്യേണ്ട ചില നിയമവശങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'മുപ്പത് ദിവസത്തിനകം ഓഡിറ്റർ, നൂറ്റി എൺപത് ദിവസത്തിനകം INC-20A ചെയ്യണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് ചെയ്താൽ വലിയ പിഴകൾ പൂർണ്ണമായും ഒഴിവാക്കാം.')],
 'നിയമങ്ങൾ പാലിക്കൂ\nബിസിനസ് വളർത്തൂ', topics.CTAS['roc'][0], theme='tip',
 cap_ml='പുതിയ കമ്പനി ആരംഭിച്ചാൽ 30 ദിവസത്തിനകം ആദ്യ ഓഡിറ്ററെ വെക്കുക, 180 ദിവസത്തിനകം INC-20A ഫയൽ ചെയ്യുക, സെപ്റ്റംബർ 30-ന് മുൻപ് ആദ്യ AGM പൂർത്തിയാക്കുക. ഇവ കൃത്യമായി പാലിക്കുക. വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential ROC steps for new companies: Appoint 1st auditor in 30 days, file INC-20A in 180 days, and hold AGM by 30 September. Comment below to stay compliant.',
 cap_mg='Puthiya company thudangiyal 30 divasathinakam auditor, 180 divasathinakam INC-20A, September 30-nu munpu AGM cheyyanam. Kooduthal ariyan comment cheyyu.')

desk('rck002', 'llp_owner', 'A', 'LLP ഫയലിംഗ് വൈകിയാൽ\nഅപകടമാണോ?', [('W', 'wide', 'LLP-യുടെ ROC ഫയലിംഗ് വൈകിയാൽ കമ്പനി പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പൂജ്യം വരുമാനമുള്ള LLP ആണെങ്കിലും നീ കുടുങ്ങും.'), ('W', 'close', 'ഒരു കച്ചവടവും നടന്നില്ലെങ്കിൽ പിന്നെ എന്താണ് സമർപ്പിക്കേണ്ടത്?'), ('K', 'panel:shop', 'ടീന ഇതുപോലെ ബിസിനസ്സ് ഇല്ലാത്ത LLP ഫയൽ ചെയ്യാതെ വച്ചിരുന്നു.'), ('K', 'panel:notice', 'എട്ട് മാസം കഴിഞ്ഞപ്പോൾ അവൾക്ക് വലിയ നോട്ടീസ് വന്നു.'), ('W', 'think:calendar', 'ബിസിനസ്സ് തുടങ്ങുമ്പോൾ മാത്രം ഫയൽ ചെയ്താൽ പോരേ?'), ('K', 'panel:docs', 'മേയ് 30-ന് മുമ്പ് ഫോം 11-ഉം ഒക്ടോബർ 30-ന് മുമ്പ് ഫോം 8-ഉം നൽകണം.'), ('K', 'panel:tick', 'പ്രവർത്തനം ഇല്ലെങ്കിലും ഈ രണ്ട് ഫോമുകളും നിർബന്ധമായി നൽകണം.'), ('W', 'gag:shake', 'എന്റെ ദൈവമേ, തീയതികൾ എല്ലാം കലണ്ടറിൽ കുറിച്ചു വെക്കട്ടെ!'), ('K', 'react:smile', 'സമയത്ത് കാര്യങ്ങൾ ചെയ്താൽ നിന്റെ ബിസിനസ്സ് സുരക്ഷിതമായിരിക്കും.')],
 'LLP വരുമാനം പൂജ്യമായാലും\nഫയലിംഗ് മുടക്കരുത്', topics.CTAS['roc'][1], example='ടീന', theme='crm', opener='calendar',
 cap_ml='LLP ആണെങ്കിൽ ബിസിനസ്സ് ഒന്നും നടന്നിട്ടില്ലെങ്കിലും ആനുവൽ ഫയലിംഗ് നിർബന്ധമാണ്. ഫോം 11 മേയ് 30-നും ഫോം 8 ഒക്ടോബർ 30-നും മുമ്പ് നൽകണം. നിങ്ങളുടെ LLP ഫയലിംഗ് കൃത്യമാണോ?',
 cap_en='For an LLP, annual filing is mandatory even with zero turnover. Form 11 is due by 30 May and Form 8 by 30 October. Have you submitted your LLP forms on time?',
 cap_mg='LLP ആണെങ്കിൽ ബിസിനസ്സ് ഒന്നും നടന്നിട്ടില്ലെങ്കിലും ആനുവൽ ഫയലിംഗ് നിർബന്ധമാണ്. ഫോം 11 മേയ് 30-നും ഫോം 8 ഒക്ടോബർ 30-നും മുമ്പ് നൽകണം. നിങ്ങളുടെ LLP ഫയലിംഗ് കൃത്യമാണോ?')

