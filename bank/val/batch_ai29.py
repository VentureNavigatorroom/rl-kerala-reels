# val: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd148', 'nri_share_issue', 'B', 'metro', 'NRI ഷെയർ വാങ്ങാൻ മൂല്യനിർണ്ണയം?', [('A', 'wide', 'കിരണേ, NRI ആയി ഷെയർ വാങ്ങാൻ മൂല്യനിർണ്ണയം വേണോ?'), ('V', 'V', 'അഞ്ജലീ, വിദേശത്ത് നിന്ന് വാങ്ങാൻ എന്ത് രേഖ?'), ('A', 'A', 'NRI ഷെയർ വാങ്ങാൻ ഫെയർ വാല്യൂവേഷൻ രജിസ്റ്റർഡ് വാല്യുവർ നൽകണം.'), ('V', 'wide', 'റിപ്പോർട്ട് ഇല്ലാതെ വാങ്ങൽ തടസ്സം.')],
 'NRI ഷെയർ = മൂല്യനിർണ്ണയം\nനിർബന്ധം ശരിയായ റിപ്പോർട്ട്\nഉറപ്പാക്കൂ', topics.CTAS['val'][1], theme='faq',
 cap_ml='NRI ആയി ഷെയർ വാങ്ങാൻ മൂല്യനിർണ്ണയം ആവശ്യമുണ്ട്. രജിസ്റ്റർഡ് വാല്യുവർ റിപ്പോർട്ട് ലഭിക്കുക. ഇതിനെക്കുറിച്ച് എന്താണ് ചോദിക്കാൻ?',
 cap_en='NRI share purchase requires a valuation. Obtain a report from a registered valuer. What would you like to ask?',
 cap_mg='NRI share purchaseinu valuation vendi. Registered valuer ninn report kittuka. Ente question enth?')

duo('qvd149', 'share_transfer', 'A', 'home', 'ഷെയർ ട്രാൻസ്ഫർ മുൻപ് മൂല്യനിർണ്ണയം?', [('A', 'wide', 'അരുണേ, ഷെയർ മാറ്റുന്നതിന് മുൻപ് മൂല്യനിർണ്ണയം ആവശ്യമാണോ?'), ('V', 'V', 'സ്നേഹേ, മൂല്യം നിശ്ചയിക്കാൻ എന്ത് മാർഗം?'), ('A', 'A', 'ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ അല്ലെങ്കിൽ കമ്പനി താരതമ്യം ഉപയോഗിക്കുക.'), ('V', 'wide', 'പദ്ധതിക്ക് അനുയോജ്യമായ മാർഗം തിരഞ്ഞെടുക്കൂ.')],
 'ഷെയർ ട്രാൻസ്ഫർ = മൂല്യനിർണ്ണയം\nഅടിസ്ഥാനമാക്കി ശരിയായി ചെയ്യൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='ഷെയർ മാറ്റുന്നതിന് മുമ്പ് മൂല്യനിർണ്ണയം നിർബന്ധം. ഡിസ്\u200cക്കൗണ്ട് ക്യാഷ് ഫ്ലോ അല്ലെങ്കിൽ താരതമ്യം ഉപയോഗിക്കുക. നിങ്ങളുടെ ചോദ്യമെന്ത്?',
 cap_en='Before transferring shares, a valuation is essential. Use DCF or comparables. What is your question?',
 cap_mg='Share transferinu munpu valuation essential. DCF allenkil comparables use cheyyuka. Ningalude question enth?')

desk('qvk004', 'raising_round', 'A', 'ഇൻവെസ്റ്ററെ കാണും മുൻപ്\nവാല്യുവേഷൻ റിപ്പോർട്ട് വേണോ?', [('W', 'wide', 'കമ്പനിയുടെ വാല്യുവേഷൻ റിപ്പോർട്ട് ഇപ്പോൾ തന്നെ എടുക്കണോ?'), ('K', 'react:mouth', 'ഇല്ല. ഇൻവെസ്റ്ററുമായി സംസാരിക്കാൻ CA നൽകുന്ന കണക്കുകൾ മതിയാകും.'), ('W', 'close', 'സത്യത്തിൽ എന്താണ് അതിന് ചെയ്യേണ്ടത്?'), ('K', 'panel:docs', 'സുഹറ തുടക്കത്തിൽ തന്റെ ബിസിനസ് മോഡലും ഭാവി വരുമാന സാധ്യതയും വച്ചാണ് ഇൻവെസ്റ്ററെ കണ്ടത്.'), ('K', 'panel:idea', 'വരുമാനം ഇല്ലാത്ത സമയത്ത് ഭാവി പ്രൊജക്ഷനുകൾ ഉപയോഗിച്ച് മൂല്യം നിർണ്ണയിക്കാം.'), ('W', 'think:bank', 'എന്നാൽ പുതിയ ഷെയറുകൾ കൊടുക്കുമ്പോൾ നിയമപരമായ റിപ്പോർട്ട് വേണ്ടിവരില്ലേ?'), ('K', 'panel:approved', 'വേണം. പുതിയ ഷെയറുകൾ നൽകുമ്പോൾ രജിസ്റ്റേർഡ് വാല്യുവർ നൽകുന്ന റിപ്പോർട്ട് നിർബന്ധമാണ്.'), ('K', 'panel:certificate', 'മർച്ചന്റ് ബാങ്കർക്കോ CAക്കോ കൃത്യമായ രീതികൾ ഉപയോഗിച്ച് ഫെയർ വാല്യു നിശ്ചയിക്കാം.'), ('W', 'gag:papers', 'ഈ ഒരു പേപ്പറിന് ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കണമായിരുന്നോ!'), ('K', 'react:laugh', 'അതെ, ആവശ്യവും തീയതിയും അനുസരിച്ചാണ് വാല്യുവേഷൻ എടുക്കേണ്ടത്.')],
 'ഇൻവെസ്റ്റ്\u200cമെന്റിന് മുന്നേ\nമൂല്യം കൃത്യമായി പഠിക്കൂ', topics.CTAS['val'][0], example='സുഹറ', theme='faq', opener='docs',
 cap_ml='കമ്പനിയിലേക്ക് പുതിയ നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് എപ്പോൾ വേണം? തുടക്കത്തിൽ ചർച്ചകൾക്കായി CA നൽകുന്ന കണക്കുകൾ ഉപയോഗിക്കാം. എന്നാൽ ഷെയറുകൾ ഇഷ്യൂ ചെയ്യുമ്പോൾ രജിസ്റ്റേർഡ് വാല്യുവറുടെ റിപ്പോർട്ട് വേണം. വാല്യുവേഷൻ സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്ത് സംശയമുണ്ട്? കമന്റ് ചെയ്യൂ.',
 cap_en='Learn when a valuation report is needed for raising investment. Projections and business models help in early pitch talks, while formal share issues require registered valuer reports. Ask your questions in the comments.',
 cap_mg='Kampaniyeekk puthiya nikshepam sweekarikkumpol valuation report eppol venam? Thudakkathil charchakalkkayi CA nalkunna kanakukal upayogikkam. Ennal shares issue cheyyumpol registered valuer report venam. Valuation sambandichu nikhalkk enth samshayamund? Comment cheyyoo.')

desk('qvk005', 'partner_exit', 'A', 'പാർട്ണർ പോകുമ്പോൾ\nവാല്യുവേഷൻ വേണോ?', [('W', 'wide', 'കമ്പനി വാല്യുവേഷൻ എപ്പോഴൊക്കെയാണ് ആവശ്യമായി വരുന്നത്?'), ('K', 'react:shock', 'പാർട്ണർ പുറത്തുപോകുമ്പോൾ കൃത്യമായ മൂല്യം വേണം.'), ('W', 'close', 'അതിന് ഏതൊക്കെ രീതികളാണ് ഉപയോഗിക്കാറുള്ളത്?'), ('K', 'panel:office', 'ടോണി പാർട്ണർ പിരിഞ്ഞപ്പോൾ നെറ്റ് അസറ്റ് വാല്യു എടുത്തു.'), ('K', 'panel:scale', 'ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ രീതിയും ഉപയോഗിക്കാം.'), ('W', 'think:phone', 'ഈ റിപ്പോർട്ട് എത്ര കാലം വരെ ഉപയോഗിക്കാം?'), ('K', 'panel:calendar', 'ഒരു നിർദ്ദിഷ്ട തീയതിയിലേക്കാണ് വാല്യുവേഷൻ.'), ('K', 'panel:clock', 'റിപ്പോർട്ട് ഏതാനും മാസങ്ങൾ മാത്രമേ വാലിഡ് ആകൂ.'), ('W', 'gag:shake', 'പഴയ വാല്യുവേഷൻ എപ്പോഴും ഉപയോഗിക്കാം എന്നാണു കരുതിയത്.'), ('K', 'react:smile', 'ബിസിനസ് വളരുമ്പോൾ റിപ്പോർട്ട് പുതുക്കേണ്ടി വരും.'), ('W', 'close', 'നിങ്ങൾക്ക് ഇതിൽ സംശയമുണ്ടോ? കമന്റ് ചെയ്യൂ.')],
 'പാർട്ണർ പിരിയുമ്പോൾ\nവാല്യുവേഷൻ വേണം', topics.CTAS['val'][1], example='ടോണി', theme='new', opener='split',
 cap_ml='കമ്പനിയിൽ നിന്ന് പാർട്ണർ പുറത്തുപോകുമ്പോൾ ഷെയർ കൈമാറ്റത്തിന് വാല്യുവേഷൻ അത്യാവശ്യമാണ്. നെറ്റ് അസറ്റ് വാല്യു അല്ലെങ്കിൽ ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ രീതികൾ ഇതിനായി ഉപയോഗിക്കാം. റിപ്പോർട്ട് ഒരു നിശ്ചിത സമയത്തേക്ക് മാത്രമേ വാലിഡ് ആയിരിക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Valuation is needed when a founder exits and transfers shares. Methods like Net Asset Value or Discounted Cash Flow are used for a specific date and purpose. Comment your valuation doubts below.',
 cap_mg='Kampaniyil ninnu partner purathupokumpol share kaimattathinn valuation atyavashyamann. Net Asset Value allenkil Discounted Cash Flow reethikal ithinayi upayogikkam. Report oru nishchitha samayathekk mathrame valid ayirikkoo. Nikhalkk ithil enth samshayamann? Comment cheyyoo, nalla chodyangalkk nhangal reel cheyyum.')

