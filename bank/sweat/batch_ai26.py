# sweat: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd164', 'tech_cofounder', 'B', 'metro', 'ഷെയർ നൽകിയ പാർട്ണർ\nപണി നിർത്തി പോയാൽ?', [('A', 'wide', 'കിരണേ, ടെക് കോ-ഫൗണ്ടർ പകുതിക്ക് വെച്ച് പോയി, ഷെയർ തിരികെ കിട്ടില്ലേ?'), ('V', 'V', 'അഞ്ജലീ, നിങ്ങളുടെ അഗ്രീമെന്റിൽ വെസ്റ്റിംഗ് ക്ലിഫ് എന്നൊരു നിബന്ധന ഉണ്ടോ?'), ('A', 'A', 'അതില്ലെങ്കിൽ പണി നിർത്തി പോയാലും അയാൾക്ക് ഷെയർ നിലനിർത്താം.'), ('V', 'wide', 'തുടങ്ങുമ്പോൾ തന്നെ വെസ്റ്റിംഗ് നിബന്ധനകൾ വെക്കുന്നത് ഇതിനാണ്.')],
 'വെസ്റ്റിംഗ് ക്ലിഫ് ഇല്ലാതെ\nഷെയർ നൽകരുത്', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='പാർട്ണർമാർ പാതിവഴിയിൽ പോയാൽ കമ്പനിയുടെ ഷെയർ എങ്ങനെ സംരക്ഷിക്കാം? വെസ്റ്റിംഗ് ക്ലിഫ് നിബന്ധനകളെക്കുറിച്ച് നിങ്ങൾ കേട്ടിട്ടുണ്ടോ? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en="What happens if a partner leaves halfway? Learn how vesting cliffs protect your company's equity from dead weight.",
 cap_mg='Partner pathivazhiyil poyal share thirike kittumo? Vesting cliff enna nibandhana ningalude agreementil undo?')

duo('swd165', 'left_halfway', 'B', 'beach', 'ഷെയർ വാങ്ങി മുങ്ങിയവർ\nകമ്പനിയെ തകർക്കുമോ?', [('A', 'wide', 'നിഖിലേ, ജോലി നിർത്തി പോയവരുടെ കയ്യിൽ ഷെയർ ഇരിക്കുന്നത് പ്രശ്നമാണോ?'), ('V', 'V', 'ദിവ്യേ, അതിനെ ഡെഡ് ഇക്വിറ്റി എന്ന് പറയും, ഇൻവെസ്റ്റർമാർക്ക് ഇത് പേടിയാണ്.'), ('A', 'A', 'അഗ്രീമെന്റിൽ ബൈ-ബാക്ക് നിബന്ധന ഉണ്ടെങ്കിൽ ഇത് ഒഴിവാക്കാം.'), ('V', 'wide', 'പണി എടുക്കാത്തവർ ഷെയർ വെക്കുന്നത് കമ്പനിയുടെ വളർച്ചയെ ബാധിക്കും.')],
 'ഡെഡ് ഇക്വിറ്റി\nഒഴിവാക്കാൻ ശ്രദ്ധിക്കൂ', topics.CTAS['sweat'][0], theme='new',
 cap_ml='കമ്പനിയിൽ ഇല്ലാത്തവരുടെ കയ്യിൽ ഷെയർ ഇരിക്കുന്നത് ഇൻവെസ്റ്റർമാരെ അകറ്റും. ബൈ-ബാക്ക് നിബന്ധനകൾ അഗ്രീമെന്റിൽ ഉൾപ്പെടുത്തുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Dead equity can scare away future investors. Do you have a buy-back clause in your shareholder agreement? Ask your questions in the comments.',
 cap_mg='Dead equity investorsine akattumo? Buy-back clause ningalude agreementil undo? Ningalude samshayam comment cheyyoo.')

duo('swd167', 'advisor_equity', 'B', 'library', 'അഡ്വൈസർക്ക് നൽകുന്ന\nഷെയർ ലാഭമാണോ?', [('A', 'wide', 'അനൂപേ, വലിയൊരു അഡ്വൈസർ വരുന്നുണ്ട്, ഷെയർ നൽകി കൂടെ കൂട്ടിയാലോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അവർ സഹായിക്കുന്ന കാലം മാത്രം ഷെയർ വെസ്റ്റ് ചെയ്യുന്ന രീതിയാക്കിക്കോ.'), ('A', 'A', 'അങ്ങനെ ചെയ്തില്ലെങ്കിൽ പിന്നീട് അവർ സഹായിച്ചില്ലെങ്കിലും ഷെയർ പോകും.'), ('V', 'wide', 'അഡ്വൈസർ ഇക്വിറ്റിക്ക് എപ്പോഴും ഒരു പരിധി വെക്കുന്നത് നല്ലതാണ്.')],
 'സഹായിക്കുന്ന കാലം മാത്രം\nഷെയർ നൽകുക', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='അഡ്വൈസർമാർക്ക് ഷെയർ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ ഇവയാണ്. അവർ സഹായിക്കുന്ന കാലയളവിൽ മാത്രം ഷെയർ ലഭിക്കുന്ന രീതിയിൽ ക്രമീകരിക്കുക. ഈ വീഡിയോ ഒരു ബിസിനസ് പാർട്ണർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Be strategic with advisor equity. Ensure it vests only as long as they are actively helping your startup. Send this to a business partner.',
 cap_mg='Advisor equity nalkumbol ee karyangal sradhikkuka. Sahayikkunna kaalam mathram share nalkunnathalle nallath? Send this to a business partner.')

duo('swd168', 'dev_for_equity', 'A', 'gym', 'ഷെയർ വാങ്ങുന്നവർക്ക്\nനികുതി വരുമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, പണത്തിന് പകരം ഷെയർ വാങ്ങുമ്പോൾ എനിക്ക് ടാക്സ് വരുമോ?'), ('V', 'V', 'റിയാ, ഷെയർ ലഭിക്കുന്ന വ്യക്തിക്ക് അതിന്റെ മൂല്യം അനുസരിച്ച് നികുതി വരാം.'), ('A', 'A', 'കമ്പനിക്ക് മാത്രമല്ലേ ടാക്സ് വരുന്നത് എന്നാണ് ഞാൻ കരുതിയത്.'), ('V', 'wide', 'ഇല്ല, ഷെയർ ലഭിക്കുന്ന ആൾക്കും ഇത് വരുമാനമായി കണക്കാക്കാം.')],
 'നികുതി കാര്യങ്ങൾ\nമുൻകൂട്ടി അറിയുക', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='ഷെയർ ലഭിക്കുന്നവർക്കും നികുതി ബാധ്യതകൾ ഉണ്ടായേക്കാം. ഓരോരുത്തരുടെയും സാമ്പത്തിക സാഹചര്യം അനുസരിച്ച് ഇത് മാറും. ഷെയർ കൈമാറുന്നതിന് മുൻപ് ഇത് പരിശോധിച്ചോ?',
 cap_en='Receiving equity can have tax implications for the individual. Make sure to understand the tax rules before signing the agreement. Do you have tax doubts?',
 cap_mg='Share labhikkunnavarkkum tax varumo? Equity compensationile tax karyangal ningal sradhichirunno? Ningalkku ithil samshayam undo?')
