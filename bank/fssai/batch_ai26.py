# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd148', 'packaged_food', 'B', 'library', '1.5 കോടി ടേൺഓവർ.\nപുതിയ FSSAI നിയമം\nഎന്ത് പറയുന്നു?', [('A', 'wide', 'അനൂപേ, ടേൺഓവർ കൂടിയപ്പോൾ രജിസ്ട്രേഷൻ മാറി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി പുതിയ വിഭാഗത്തിലേക്ക് മാറേണ്ടി വരുമോ?'), ('A', 'A', 'ഫോസ്കോസിൽ സെൽഫ് ഡിക്ലറേഷൻ വഴി മാറാം.'), ('V', 'wide', 'നമ്പർ മാറില്ല, ഫീസും അഡ്ജസ്റ്റ് ചെയ്യാം.')],
 'FoSCoS പോർട്ടലിൽ\nസ്വയം മാറ്റങ്ങൾ ചെയ്യാം', topics.CTAS['fssai'][0], theme='new',
 cap_ml='FSSAI പുതിയ ഭേദഗതി അനുസരിച്ച് ടേൺഓവർ പരിധി മാറിയപ്പോൾ ലൈസൻസ് എങ്ങനെ മാറ്റാം?',
 cap_en='How to update your FSSAI category under the 2026 amendment rules.',
 cap_mg='FSSAI puthiya bhedagathi anusarichu turnover paridhi mariyal license engane matam?')

duo('fsd149', 'home_baker', 'A', 'home', 'കേക്ക് വിൽപ്പന 80 ലക്ഷം.\nFSSAI ലൈസൻസ്\nപുതുക്കണോ?', [('A', 'wide', 'അരുണേ, ഈ വർഷം ലൈസൻസ് പുതുക്കാൻ നോക്കിയതാ.'), ('V', 'V', 'സ്നേഹേ, ഏപ്രിൽ മുതൽ നിയമം മാറിയെന്ന് കേട്ടു.'), ('A', 'A', 'ഇനി ലൈസൻസ് പുതുക്കേണ്ട ആവശ്യം ഇല്ല.'), ('V', 'wide', 'പെർപെച്വൽ വാലിഡിറ്റിയാണ് പുതിയ ലൈസൻസിന്.')],
 'ഏപ്രിൽ മുതലുള്ളവയ്ക്ക്\nപുതുക്കൽ ആവശ്യമില്ല', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഏപ്രിൽ 2026-ന് ശേഷം എടുത്ത FSSAI ലൈസൻസുകൾക്ക് ഇനി പുതുക്കൽ ആവശ്യമുണ്ടോ?',
 cap_en='Do FSSAI licences issued after April 2026 need yearly renewal?',
 cap_mg='April 2026-nu sesham edutha FSSAI licensukalkku ini puthukkal avasyamundo?')

duo('fsd150', 'cafe_owner', 'B', 'rooftop', 'കഫേയിൽ പരിശോധന.\nറിസ്ക് ബേസ്ഡ്\nഎന്താണ്?', [('A', 'wide', 'ശ്യാമേ, എല്ലാ കഫേകളിലും ഒരേ പോലെയാണോ പരിശോധന?'), ('V', 'V', 'ആര്യേ, ചട്ടങ്ങൾ പാലിക്കുന്നവർക്ക് പരിശോധന കുറവാണ്.'), ('A', 'A', 'കംപ്ലയൻസ് ഹിസ്റ്ററി നോക്കിയാണ് ഇത്.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി പാലിച്ചാൽ ടെൻഷൻ വേണ്ട.')],
 'കൃത്യമായ കംപ്ലയൻസ്\nപരിശോധന കുറയ്ക്കും', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='FSSAI റിസ്ക് ബേസ്ഡ് ഇൻസ്പെക്ഷൻ എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത് എന്ന് അറിയാമോ?',
 cap_en="How does FSSAI's risk-based inspection system work for food businesses?",
 cap_mg='FSSAI risk based inspection engane aanu pravarthikkunnathu ennu ariyamo?')

duo('fst151', 'spice_exporter', 'B', 'office', '3 കാര്യം:\nFSSAI ഫോം D-1\nആരെല്ലാം നൽകണം?', [('A', 'wide', 'രാഹുലേ, എല്ലാ ഭക്ഷണ വ്യാപാരികളും റിട്ടേൺ കൊടുക്കണോ?'), ('V', 'V', 'നേഹ, ചില്ലറ വ്യാപാരികൾക്ക് ഇത് ബാധകമല്ല.'), ('A', 'A', 'നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരും മാത്രം നൽകണം.'), ('V', 'wide', 'മെയ് 31-നകം ഫോസ്കോസിൽ ഫയൽ ചെയ്യണം.')],
 'നിർമ്മാതാക്കൾ മാത്രം\nമെയ് 31-നകം നൽകുക', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='FSSAI വാർഷിക റിട്ടേൺ ഫോം D-1 ആരെല്ലാം നൽകണം? പ്രധാന വിവരങ്ങൾ.',
 cap_en='Who needs to file the FSSAI annual return Form D-1?',
 cap_mg='FSSAI varshika return Form D-1 arellam nalkanam? Pradhana vivarangal.')

duo('fsd152', 'cloud_kitchen', 'B', 'library', 'പുതിയ റെസിപ്പി.\nFSSAI ലൈസൻസിൽ\nചേർക്കണോ?', [('A', 'wide', 'അനൂപേ, മെനുവിലേക്ക് പുതിയ ഉൽപ്പന്നം കൂടി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് ലൈസൻസിൽ മാറ്റം വരുത്തേണ്ടതാണോ?'), ('A', 'A', 'മോഡിഫിക്കേഷൻ അപേക്ഷ നൽകി ചേർക്കണം.'), ('V', 'wide', 'ഉൽപ്പന്നം ഉണ്ടാക്കുന്നതിന് മുൻപ് ചേർക്കണം.')],
 'പുതിയ ഉൽപ്പന്നങ്ങൾ\nലൈസൻസിൽ ചേർക്കുക', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='പുതിയ ഭക്ഷണ സാധനങ്ങൾ മെനുവിൽ ചേർക്കുമ്പോൾ FSSAI ലൈസൻസിൽ മാറ്റം വരുത്തേണ്ടത് എപ്പോൾ?',
 cap_en='When do you need to modify your FSSAI licence for new products?',
 cap_mg='Puthiya bhakshana sadhanangal menuvil cherkumbol FSSAI licensil matam varuthendathu eppol?')

duo('fsd153', 'home_baker', 'A', 'home', 'വീട്ടിൽ കേക്ക് നിർമ്മാണം.\nFSSAI നമ്പർ\nഎവിടെ വെക്കണം?', [('A', 'wide', 'അരുണേ, പാക്കറ്റിൽ നമ്പർ കൊടുക്കണം എന്ന് കേട്ടു.'), ('V', 'V', 'സ്നേഹേ, എല്ലാ പാക്കറ്റിലും നമ്പർ വേണോ?'), ('A', 'A', '14 അക്ക നമ്പർ പാക്കറ്റിൽ പ്രിന്റ് ചെയ്യണം.'), ('V', 'wide', 'വ്യക്തമായ സ്ഥലത്ത് ഡിസ്പ്ലേ ചെയ്യുകയും വേണം.')],
 '14 അക്ക നമ്പർ\nപാക്കറ്റിൽ ഉണ്ടാകണം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who is starting a food business.',
 cap_mg='Ee reel puthiya business thudangunna ningalude suhruthinu ayachu kodukoo.')

