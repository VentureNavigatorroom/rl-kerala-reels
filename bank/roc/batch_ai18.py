# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd120', 'late_filer', 'B', 'metro', 'വൈകിയാൽ പിഴ ദിവസം തോറും കൂടാം', [('A', 'wide', 'കിരണേ, രേഖകൾ സമർപ്പിക്കാൻ കുറച്ചു കൂടി സമയം കിട്ടി.'), ('V', 'V', 'അഞ്ജലീ, പിഴ ഒഴിവാക്കാൻ തീയതികൾ ശ്രദ്ധിക്കാമോ?'), ('A', 'A', 'ഓരോ ഫോമിനും ദിവസേന പിഴ വരാം.'), ('V', 'wide', 'കൃത്യസമയത്ത് നൽകിയാൽ അനാവശ്യ ചെലവ് ഒഴിവാക്കാം.')],
 'കൃത്യസമയത്ത് നൽകിയാൽ\nപിഴ ഒഴിവാക്കാം', topics.CTAS['roc'][0], theme='crm',
 cap_ml='ഫോമുകൾ വൈകി സമർപ്പിച്ചാൽ ഓരോ ദിവസത്തിനും പിഴ വരാം. ഇത് കമ്പനിക്ക് വലിയ ബാധ്യതയാകും. അവസാന തീയതിക്ക് മുൻപ് ഫയൽ ചെയ്യൂ.',
 cap_en='Delaying form submissions can attract daily late fees. File before deadlines to avoid extra costs.',
 cap_mg='Forms vayki submit cheythal daily late fee varum. Deadline-ku munp file cheyyoo.')

duo('rcd121', 'llp_owner', 'A', 'rooftop', 'എൽഎൽപിക്കും ആനുവൽ ഫയലിംഗ് ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, നമ്മുടേത് എൽഎൽപി അല്ലേ, പിന്നെന്തിനാ റിട്ടേൺ?'), ('V', 'V', 'ആര്യേ, കമ്പനിയല്ലെങ്കിലും രണ്ട് ഫോമുകൾ നൽകണം.'), ('A', 'A', 'മെയ് മുപ്പതിനും ഒക്ടോബർ മുപ്പതിനും ഡ്യൂ ഡേറ്റ്.'), ('V', 'wide', 'കൃത്യമായി റിട്ടേൺ നൽകാൻ മറക്കരുത്.')],
 'എൽഎൽപിക്കും വേണം\nകൃത്യമായ റിട്ടേൺ', topics.CTAS['roc'][1], theme='faq',
 cap_ml='എൽഎൽപി സ്ഥാപനങ്ങളും എല്ലാ വർഷവും നിശ്ചിത സമയത്ത് റിട്ടേൺ സമർപ്പിക്കണം. നിങ്ങളുടെ എൽഎൽപിയുടെ ഫയലിംഗ് സ്റ്റെപ്പുകൾ അറിയാമോ?',
 cap_en='LLP entities also need to file returns every year on time. Do you know the filing dates for your LLP?',
 cap_mg='LLP sthapanangalum annual returns time-ku kodukkanam. Ningalude LLP-ude filing dates ariyamo?')

duo('rcd122', 'nri_director', 'A', 'home', 'ഗൾഫിലിരുന്നും ഡയറക്ടർ കെവൈസി വേണം', [('A', 'wide', 'അരുണേ, നാട്ടിലെ കമ്പനിയിൽ ഡയറക്ടറല്ലേ.'), ('V', 'V', 'സ്നേഹേ, പ്രവാസികൾക്ക് കെവൈസി ഒഴിവാണോ?'), ('A', 'A', 'എല്ലാ ഡയറക്ടർമാരും കെവൈസി ചെയ്യണം.'), ('V', 'wide', 'സെപ്റ്റംബർ മുപ്പതാണ് അവസാന തീയതി.')],
 'പ്രവാസിയായാലും\nകെവൈസി നിർബന്ധം', topics.CTAS['roc'][0], theme='crm',
 cap_ml='വിദേശത്തിരിക്കുന്ന ഡയറക്ടർമാരും ആനുവൽ കെവൈസി പൂർത്തിയാക്കണം. ഈ നിയമം എല്ലാ ഡയറക്ടർമാർക്കും ബാധകമാണ്.',
 cap_en='Directors living abroad must also complete annual KYC. This applies to every director without exception.',
 cap_mg='Videshathirikkunna directors-um annual KYC complete cheyyanam. Indhu ella directors-um badhakam anu.')

duo('rct123', 'dormant_company', 'A', 'classroom', '3 കാര്യം: ആനുവൽ കംപ്ലയൻസ്', [('A', 'wide', 'ആദർശേ, കമ്പനി രജിസ്റ്റർ ചെയ്താൽ ജോലി തീർന്നോ?'), ('V', 'V', 'നിമ്മീ, ഓഡിറ്റും ഫയലിംഗും കൃത്യമായി നടക്കുമോ?'), ('A', 'A', 'എജിഎമ്മും റിട്ടേണും കൃത്യസമയത്ത് വേണം.'), ('V', 'wide', 'നിയമങ്ങൾ അറിഞ്ഞ് പ്രവർത്തിക്കുക.')],
 'കൃത്യമായ ഫയലിംഗ്\nകമ്പനിയുടെ സുരക്ഷ', topics.CTAS['roc'][1], theme='tip',
 cap_ml='കമ്പനി നടത്തിക്കൊണ്ടുപോകാൻ ആനുവൽ കംപ്ലയൻസുകൾ വളരെ പ്രധാനമാണ്. ഈ വിവരങ്ങൾ കൂടുതൽ സംരംഭകരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Annual compliances are crucial for running a company smoothly. Share this with fellow founders.',
 cap_mg='Company nadathikkondu pokan annual compliances romba mukhyamanu. Indhu mattullavarkku share cheyyoo.')

