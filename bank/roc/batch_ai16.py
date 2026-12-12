# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd107', 'new_company_roc', 'B', 'office', 'കമ്പനി തുടങ്ങി 6 മാസം കഴിഞ്ഞു.\nഫസ്റ്റ് ഓഡിറ്റർ ആരെന്ന്\nവെച്ചോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ കമ്പനിയല്ലേ, ആരും പറഞ്ഞില്ല.'), ('V', 'V', 'നേഹ, ആദ്യം ഓഡിറ്ററെ വെക്കണ്ടേ?'), ('A', 'A', 'മുപ്പത് ദിവസത്തിനകം വെക്കണം.'), ('V', 'wide', 'വൈകിയാൽ കുഴപ്പമാകും.')],
 'ആദ്യം ഓഡിറ്റർ\nകൃത്യസമയത്ത് വേണം', topics.CTAS['roc'][0], theme='faq',
 cap_ml='പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്താൽ ആദ്യ മുപ്പത് ദിവസത്തിനകം ഓഡിറ്ററെ വെക്കണം. ഇത് പലരും മറന്നുപോകുന്ന കാര്യമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en="Appointing the first auditor within 30 days of company incorporation is mandatory. Don't miss this crucial compliance step.",
 cap_mg='New company tudangiyaal first auditor-ne 30 days-il vekkanam. Ithu miss cheyyaruthu.')

duo('rcd110', 'llp_owner', 'A', 'library', 'എൽ.എൽ.പി ആണ്.\nഫോം 11 എപ്പോൾ?', [('A', 'wide', 'അനൂപേ, എൽ.എൽ.പി രജിസ്റ്റർ ചെയ്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഫോം 11 എപ്പോഴാണ്?'), ('A', 'A', 'മെയ് മുപ്പത്തിനകം കൊടുക്കണം.'), ('V', 'wide', 'ഈ തീയതി മറക്കരുത്.')],
 'എൽ.എൽ.പി റിട്ടേൺ\nസമയത്ത് നൽകുക', topics.CTAS['roc'][0], theme='faq',
 cap_ml='ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ് സ്ഥാപനങ്ങളുടെ ഫോം 11 എല്ലാ വർഷവും മെയ് മുപ്പത്തിനകം സമർപ്പിക്കണം.',
 cap_en='LLP Form 11 must be filed on or before May 30 every year without fail.',
 cap_mg='LLP Form 11 ella kollam May 30-inu munpu file cheyyanam. Marakkathe irikkanam.')

duo('rct111', 'nri_director', 'A', 'home', '3 കാര്യം:\nഡയറക്ടർമാർ ചെയ്യേണ്ടത്', [('A', 'wide', 'അരുണേ, ഡയറക്ടർമാരുടെ കെ.വൈ.സി നിർബന്ധമാണ്.'), ('V', 'V', 'സ്നേഹേ, എല്ലാ വർഷവും സെപ്റ്റംബർ മുപ്പത്.'), ('A', 'A', 'എൻ.ആർ.ഐ ആണെങ്കിലും ഇത് വേണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് ഇത് പൂർത്തിയാക്കുക.')],
 'ഡി ഐ ആർ മൂന്ന്\nകെ.വൈ.സി ഓർക്കുക', topics.CTAS['roc'][1], theme='tip',
 cap_ml='എല്ലാ ഡയറക്ടർമാരും ഡി ഐ ആർ മൂന്ന് കെ.വൈ.സി സെപ്റ്റംബർ മുപ്പത്തിനകം പൂർത്തിയാക്കണം. ഈ നിയമം എല്ലാവർക്കും ബാധകമാണ്.',
 cap_en='Every director must complete DIR-3 KYC by September 30 every year to avoid penalties.',
 cap_mg='Ella directors-um DIR-3 KYC September 30-inu munpu complete cheyyanam. Ithuromba important aanu.')

duo('rcd112', 'late_filer', 'A', 'office', 'മൂന്ന് വർഷമായി\nഫയലിംഗ് ചെയ്തില്ലേ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് ശ്രദ്ധിക്കാൻ പറ്റിയില്ല.'), ('V', 'V', 'നേഹ, മൂന്ന് വർഷം വിട്ടുപോയി.'), ('A', 'A', 'ഡയറക്ടർമാരെ അഞ്ച് വർഷത്തേക്ക് മാറ്റും.'), ('V', 'wide', 'കമ്പനിയും ഒഴിവാക്കിയേക്കാം.')],
 'സുഹൃത്തേ, ഇത്\nഅവന് അയച്ചു കൊടുക്കൂ', topics.CTAS['roc'][0], theme='crm',
 cap_ml='തുടർച്ചയായി മൂന്ന് വർഷം ഫയലിംഗ് മുടങ്ങിയാൽ കമ്പനി പിരിച്ചുവിടാനും ഡയറക്ടർമാരെ വിലക്കാനും സാധ്യതയുണ്ട്. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Failing to file for three consecutive years can lead to director disqualification and company strike-off. Send this to a friend who needs to see this.',
 cap_mg='3 years filing illengil company-kku pani varum. Ithu puthiya business tudangunna andha friend-ukku send cheyyu.')

