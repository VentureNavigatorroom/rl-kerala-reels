# roc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd065', 'late_filer', 'B', 'office', 'സെപ്റ്റംബർ കഴിഞ്ഞാൽ\nഓരോ ദിവസവും 100\nപകരം എന്ത് ചെയ്യാം?', [('A', 'wide', 'രാഹുലേ, സെപ്റ്റംബർ 30 കഴിഞ്ഞു. ഇനി അടുത്ത വർഷം ഫയൽ ചെയ്താൽ പോരെ?'), ('V', 'V', 'നേഹ, അങ്ങനെ പറ്റില്ല. ഓരോ ദിവസവും 100 വെച്ച് കൂടും.'), ('A', 'A', 'ലിമിറ്റ് ഒന്നുമില്ലേ? എത്ര ദിവസം വൈകിയാലും ഇതാണോ?'), ('V', 'wide', 'അതെ. ROC ഫയലിംഗിന് ക്യാപ്പ് ഇല്ല. വൈകും തോറും കൂടും.')],
 'സമയത്തിന് ഫയൽ ചെയ്യൂ\nപണം ലാഭിക്കൂ', topics.CTAS['roc'][1], theme='faq',
 cap_ml='കമ്പനി ഫയലിംഗ് വൈകിയാൽ ഓരോ ദിവസവും സർക്കാർ പിഴ വരും. സെപ്റ്റംബർ 30 ആണ് ഡ്യൂ ഡേറ്റ്. വൈകിയാൽ എന്ത് സംഭവിക്കും?',
 cap_en='Missing the ROC filing deadline can be expensive. There is no upper limit on late fees. Have you filed your returns for this year?',
 cap_mg='Company filing vaikiyal oro divasavum fine varum. September 30 aanu due date. Ningal filing kazhinjo?')

duo('rcd066', 'dormant_company', 'B', 'home', '3 വർഷം കമ്പനി\nമിണ്ടാതെ ഇരുന്നാൽ\nപിന്നെ തുറക്കാൻ പറ്റില്ല', [('A', 'wide', 'അരുണേ, പഴയ കമ്പനി കുറച്ചു കാലമായിട്ട് ഒന്നും ചെയ്യുന്നില്ല. അത് അവിടെ ഇരുന്നോട്ടെ.'), ('V', 'V', 'സ്നേഹേ, 3 വർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ കമ്പനി സ്ട്രക്ക് ഓഫ് ആകും.'), ('A', 'A', 'അപ്പോ ഡയറക്ടർമാർക്കോ? അവർക്ക് വേറെ കമ്പനി തുടങ്ങാമല്ലോ?'), ('V', 'wide', 'പറ്റില്ല. 5 വർഷത്തേക്ക് ഡയറക്ടറെ ഡിസ്ക്വാളിഫൈ ചെയ്യും.')],
 'കമ്പനി വെറുതെ ഇടരുത്\nഫയലിംഗ് കൃത്യമാക്കൂ', topics.CTAS['roc'][0], theme='crm',
 cap_ml='തുടർച്ചയായി മൂന്ന് വർഷം ഫയലിംഗ് ചെയ്തില്ലെങ്കിൽ കമ്പനി റദ്ദാക്കും. ഡയറക്ടർമാർക്ക് 5 വർഷം വിലക്കും വരും. നിങ്ങളുടെ പഴയ കമ്പനിയുടെ സ്റ്റാറ്റസ് അറിയാമോ?',
 cap_en='Non-filing for 3 years leads to company strike-off and director disqualification for 5 years. Do you have an inactive company?',
 cap_mg='3 varsham filing cheythillenkil company cancel aakum. Director markku vilakkum varum. Ningalkku inactve company undo?')

duo('rcd067', 'late_filer', 'A', 'gym', 'AGM കഴിഞ്ഞാൽ\nകൗണ്ട് ഡൗൺ തുടങ്ങി\nഈ 2 ഫോം മറക്കരുത്', [('A', 'wide', 'ജസ്റ്റിനേ, സെപ്റ്റംബറിൽ AGM കഴിഞ്ഞു. ഇനി അടുത്ത വർഷം കാണാം.'), ('V', 'V', 'റിയാ, അടുത്ത 30 ദിവസത്തിനുള്ളിൽ AOC-4 ചെയ്യണ്ടേ?'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ വേറെയും ഉണ്ടോ? എല്ലാം ഒരുമിച്ച് പറ്റില്ലേ?'), ('V', 'wide', '60 ദിവസത്തിനുള്ളിൽ MGT-7 കൂടി ചെയ്യണം. ഇല്ലെങ്കിൽ പിഴ വരും.')],
 'AGM കഴിഞ്ഞാൽ\nജോലി തീർന്നിട്ടില്ല', topics.CTAS['roc'][1], theme='faq',
 cap_ml='AGM കഴിഞ്ഞാൽ 30 ദിവസത്തിനുള്ളിൽ AOC-4 ഉം 60 ദിവസത്തിനുള്ളിൽ MGT-7 ഉം ഫയൽ ചെയ്യണം. ഇത് നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Post AGM, you have 30 days for AOC-4 and 60 days for MGT-7 filings. Are you keeping track of these ROC deadlines?',
 cap_mg='AGM kazhinjal AOC-4, MGT-7 enniva file cheyanam. Ningal compliance shradhikaarundo?')

