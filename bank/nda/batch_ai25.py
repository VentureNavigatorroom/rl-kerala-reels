# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd155', 'founder_pitching', 'B', 'office', 'ഇൻവെസ്റ്റർ NDA\nഒപ്പിടില്ലെന്ന് പറഞ്ഞാൽ\nഐഡിയ നഷ്ടപ്പെടുമോ?', [('A', 'wide', 'രാഹുലേ, പിച്ച് സ്റ്റേജിൽ വച്ച് ഇൻവെസ്റ്റർ എൻഡിഎ ഒപ്പിടാൻ മടിക്കുന്നു.'), ('V', 'V', 'നേഹ, അങ്ങനെയാണെങ്കിൽ എന്റെ ഐഡിയ സേഫ് അല്ലേ?'), ('A', 'A', 'പല ഇൻവെസ്റ്റർമാരും ആദ്യ ഘട്ടത്തിൽ എൻഡിഎ ഒപ്പിടാറില്ല.'), ('V', 'wide', 'അതുകൊണ്ട് ബിസിനസ് ആശയങ്ങൾ പങ്കിടുമ്പോൾ ശ്രദ്ധിക്കുക.')],
 'ആദ്യ ഘട്ടത്തിൽ\nശ്രദ്ധ വേണം', topics.CTAS['nda'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാർ ആദ്യ ഘട്ടത്തിൽ എൻഡിഎ ഒപ്പിടാത്തത് എന്തുകൊണ്ടാണെന്ന് അറിയാമോ? ഈ വീഡിയോ കാണൂ.',
 cap_en='Why investors often refuse to sign an NDA at the pitch stage. Watch this reel.',
 cap_mg='Investors pitch stage-il NDA sign cheyyathathu enthukondanennu ariyamo? ee video kaanu.')

duo('ndd156', 'agency_client', 'B', 'library', 'പബ്ലിക്കായ വിവരങ്ങൾ\nNDA സംരക്ഷിക്കുമോ?', [('A', 'wide', 'അനൂപേ, എല്ലാവർക്കും അറിയാവുന്ന വിവരങ്ങൾ രഹസ്യമാണെന്ന് പറയാമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇൻറർനെറ്റിൽ ഉള്ള വിവരങ്ങൾക്ക് എൻഡിഎ ബാധകമാണോ?'), ('A', 'A', 'പബ്ലിക്കായ കാര്യങ്ങൾക്ക് എൻഡിഎ ബാധകമല്ല.'), ('V', 'wide', 'മുമ്പേ പുറത്തുവന്ന വിവരങ്ങൾ ഈ നിയമത്തിൽ വരാറില്ല.')],
 'പബ്ലിക്കായ വിവരങ്ങൾ\nസംരക്ഷിക്കാൻ പറ്റില്ല', topics.CTAS['nda'][1], theme='faq',
 cap_ml='പബ്ലിക്കായ വിവരങ്ങൾക്ക് എൻഡിഎ ബാധകമാണോ? സംശയങ്ങൾ മാറ്റാൻ ഈ വീഡിയോ കാണൂ.',
 cap_en='Is public information protected by an NDA? Find out in this short reel.',
 cap_mg='Public aaya vivarangalkku NDA baadhakamano? Samshyangal mattan ee video kaanu.')

duo('ndd157', 'freelancer_nda', 'A', 'rooftop', 'കോടതിയിൽ നിൽക്കാൻ\nNDA-യ്ക്ക് എന്ത് വേണം?', [('A', 'wide', 'ശ്യാമേ, സാധാരണ പേപ്പറിൽ ഒപ്പിട്ട എൻഡിഎ കോടതിയിൽ നിൽക്കുമോ?'), ('V', 'V', 'ആര്യേ, അതൊരു വലിയ ചോദ്യമാണല്ലോ.'), ('A', 'A', 'ശരിയായി ഡ്രാഫ്റ്റ് ചെയ്ത് സ്റ്റാമ്പ് ചെയ്താൽ മാത്രമേ അത് സാധ്യമാകൂ.'), ('V', 'wide', 'സംസ്ഥാനത്തെ സ്റ്റാമ്പ് നിയമങ്ങൾ ഇവിടെ പാലിക്കണം.')],
 'നിയമപരമായ മുദ്ര\nവളരെ പ്രധാനം', topics.CTAS['nda'][0], theme='new',
 cap_ml='എൻഡിഎ കോടതിയിൽ നിയമപരമായി നിൽക്കാൻ എന്തൊക്കെ വേണം? അറിയാൻ ഈ വീഡിയോ കാണൂ.',
 cap_en='What makes an NDA legally enforceable in court? Watch this reel to know.',
 cap_mg='NDA kodathiyil niyamaparamaayi nilkkan enthokke venam? Ariyan ee video kaanu.')

duo('ndd158', 'vendor_supplier', 'A', 'home', 'വൺ വേ NDA\nമ്യൂച്വൽ NDA തമ്മിൽ\nഎന്താണ് വ്യത്യാസം?', [('A', 'wide', 'അരുണേ, രണ്ട് കമ്പനികൾ തമ്മിൽ കരാർ ഒപ്പിടുമ്പോൾ ഏതാണ് നല്ലത്?'), ('V', 'V', 'സ്നേഹേ, ഒരാൾ മാത്രം രഹസ്യം സൂക്ഷിക്കുന്നതാണോ അതോ രണ്ടുംകൂടിയോ?'), ('A', 'A', 'കരാറിന്റെ സ്വഭാവമനുസരിച്ച് വൺ വേയോ മ്യൂച്വലോ തിരഞ്ഞെടുക്കാം.'), ('V', 'wide', 'പരസ്പരമുള്ള വിവര കൈമാറ്റത്തിന് മ്യൂച്വൽ ആണ് നല്ലത്.')],
 'ആവശ്യമനുസരിച്ച്\nകരാർ തിരഞ്ഞെടുക്കുക', topics.CTAS['nda'][1], theme='crm',
 cap_ml='വൺ വേ എൻഡിഎയും മ്യൂച്വൽ എൻഡിഎയും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? ഈ വീഡിയോ കാണൂ.',
 cap_en='What is the difference between a one-way and mutual NDA? Watch this reel.',
 cap_mg='One way NDA-yum mutual NDA-yum thammilulla vyathyasam enthanu? Ee video kaanu.')

duo('ndd159', 'employee_nda', 'A', 'metro', 'ജീവനക്കാർ പോയാലും\nNDA ബാധകമാണോ?', [('A', 'wide', 'കിരണേ, കമ്പനി വിട്ടുപോയ ജീവനക്കാരൻ രഹസ്യങ്ങൾ പുറത്തുവിട്ടാലോ?'), ('V', 'V', 'അഞ്ജലീ, അതിന് എൻഡിഎ സഹായിക്കുമോ?'), ('A', 'A', 'കരാറിൽ പറഞ്ഞ കാലയളവ് വരെ ഈ നിയമം ബാധകമാണ്.'), ('V', 'wide', 'രഹസ്യ വിവരങ്ങൾ സൂക്ഷിക്കാൻ ഇത് സഹായിക്കും.')],
 'കാലയളവ് തീരുംവരെ\nബാധകമാണ്', topics.CTAS['nda'][0], theme='faq',
 cap_ml='ജീവനക്കാർ സ്ഥാപനം വിട്ടുപോയാലും എൻഡിഎ ബാധകമാണോ? ഈ ചെറിയ വീഡിയോ കാണൂ.',
 cap_en='Does an NDA apply even after employees leave the company? Watch this reel.',
 cap_mg='Jeevanakkarkku stapanam vittupoyalum NDA baadhakamano? Ee cheriya video kaanu.')

duo('ndd160', 'founder_pitching', 'B', 'office', 'NDA ലംഘിച്ചാൽ\nഎന്ത് പരിഹാരം കിട്ടും?', [('A', 'wide', 'രാഹുലേ, രഹസ്യങ്ങൾ ചോർത്തിയാൽ കമ്പനിക്ക് എന്ത് ചെയ്യാൻ പറ്റും?'), ('V', 'V', 'നേഹ, നഷ്ടപരിഹാരം ചോദിക്കാൻ നിയമപരമായി വഴിയുണ്ടോ?'), ('A', 'A', 'കോടതിയിൽ നിന്ന് തടസ്സവാദ ഉത്തരവുകൾ നേടാം.'), ('V', 'wide', 'കരാറിലെ വ്യവസ്ഥകൾ അനുസരിച്ച് നടപടി എടുക്കാം.')],
 'നിയമപരമായ പരിഹാരങ്ങൾ\nനമ്മുടെ കയ്യിലുണ്ട്', topics.CTAS['nda'][1], theme='new',
 cap_ml='എൻഡിഎ ലംഘനം ഉണ്ടായാൽ കമ്പനിക്ക് ലഭിക്കുന്ന നിയമപരമായ പരിഹാരങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What legal remedies are available if an NDA is breached? Find out here.',
 cap_mg='NDA langhanam undayal companykku labhikkana niyamaparamaaya pariharangal enthokkeyanu?')

duo('ndt161', 'agency_client', 'A', 'office', '3 കാര്യം:\nNDA ഉണ്ടാക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടവ', [('A', 'wide', 'രാഹുലേ, രഹസ്യ വിവരങ്ങളുടെ കൃത്യമായ നിർവചനം കരാറിൽ വേണം.'), ('V', 'V', 'നേഹ, എന്തൊക്കെ ഒഴിവാക്കണം എന്ന് വ്യക്തമായി എഴുതണം.'), ('A', 'A', 'കരാർ നിൽക്കുന്ന കാലയളവും വ്യക്തമായി പരാമർശിക്കണം.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ കരാർ ശക്തമാകും.')],
 'ഇത് കൂട്ടുകാരന്\nഅയച്ചുകൊടുക്കൂ', topics.CTAS['nda'][1], theme='tip',
 cap_ml='ഒരു നല്ല എൻഡിഎ തയ്യാറാക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Three key things to keep in mind when drafting a solid NDA contract.',
 cap_mg='Oru nalla NDA thayarakkumbol arinjirikkenda pradhana karyangal enthokkeyanu? Send this to your friend starting a business.')

