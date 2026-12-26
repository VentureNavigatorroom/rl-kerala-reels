# sk: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('md112', 'idea_stage', 'B', 'office', 'സ്റ്റാർട്ടപ്പിന് KSUM Unique ID\nഎന്തിനാണ്?', [('A', 'wide', 'രാഹുലേ, കേരളത്തിൽ സ്റ്റാർട്ടപ്പ് തുടങ്ങുമ്പോൾ പലരും ആദ്യം ചോദിക്കുന്നത് ഈ ഐഡിയയെക്കുറിച്ചാണ്.'), ('V', 'V', 'നേഹ, കേരള സ്റ്റാർട്ടപ്പ് മിഷന്റെ ഔദ്യോഗിക പോർട്ടലിൽ അപേക്ഷിച്ചാണ് ഇത് നേടുന്നത്.'), ('A', 'A', 'ഈ ഐഡി ഉണ്ടെങ്കിൽ മാത്രമാണ് ഗ്രാന്റുകൾക്കും ഇൻക്യുബേഷനും അപേക്ഷിക്കാൻ സാധിക്കുന്നത്.'), ('V', 'wide', 'രജിസ്റ്റർ ചെയ്ത സ്റ്റാർട്ടപ്പുകൾക്ക് മാത്രമാണ് ഈ ആനുകൂല്യം ലഭിക്കുക.')],
 'ഐഡി ഉടൻ നേടൂ\nഗ്രാന്റുകൾക്കായി ശ്രമിക്കൂ', topics.CTAS['sk'][0], theme='faq',
 cap_ml='കേരള സ്റ്റാർട്ടപ്പ് മിഷന്റെ ആനുകൂല്യങ്ങൾ ലഭിക്കാൻ KSUM Unique ID എങ്ങനെ സഹായിക്കുന്നു എന്ന് അറിയാമോ? വിശദമായി അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know how a KSUM Unique ID helps your startup access government grants in Kerala? Comment below to know more.',
 cap_mg='KSUM Unique ID enthegiri anukulyangalkkayi eppol use cheyyam? Comment cheyyu.')

duo('md114', 'returnee', 'B', 'metro', 'ഗൾഫ് അനുഭവം നാട്ടിൽ ഉപയോഗപ്പെടുത്താം', [('A', 'wide', 'കിരണേ, വർഷങ്ങളോളം വിദേശത്ത് ജോലി ചെയ്ത ശേഷം നാട്ടിൽ തിരിച്ചെത്തിയ ആളാണ്.'), ('V', 'V', 'അഞ്ജലീ, നാട്ടിൽ പുതിയൊരു ബിസിനസ് തുടങ്ങാൻ ഏത് ഫണ്ടിംഗ് വഴികളാണ് ഉള്ളത്?'), ('A', 'A', 'ഡിപിഐഐടി അംഗീകാരമുള്ള പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് മികച്ച അവസരങ്ങളുണ്ട്.'), ('V', 'wide', 'ശരിയായ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി ബാങ്ക് ലോണുകളും പ്രയോജനപ്പെടുത്താം.')],
 'അനുഭവ സമ്പത്ത്\nനാടിന്റെ വളർച്ചയ്ക്ക്', topics.CTAS['sk'][0], theme='crm',
 cap_ml='പ്രവാസികൾക്കായി നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ സഹായിക്കുന്ന വഴികൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്ത് ചോദിക്കൂ.',
 cap_en='What are the ways for NRIs to start a business back home? Comment to ask.',
 cap_mg='Pravasikalkku nattil business thudangaan ulla vazhikal entokkeyanu? Comment cheyyu.')

desk('mk004', 'kerala_registered', 'A', 'KSUM ഐഡിയ ഗ്രാന്റിന്\nകമ്പനി വേണോ?', [('W', 'wide', 'സത്യം പറ, ബെറ്റിക്ക് ഐഡിയ ഗ്രാന്റ് കിട്ടി, കമ്പനി ഇല്ലാതെ പൈസ കിട്ടുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ അപേക്ഷിക്കാൻ കമ്പനി വേണമെന്നില്ല നീ തന്നെ അറിയണം.'), ('W', 'close', 'അപ്പോൾ അപേക്ഷിക്കുന്ന സമയത്ത് കമ്പനി ഇല്ലെങ്കിലും കുഴപ്പമില്ലേ?'), ('K', 'panel:docs', 'അവൾ ഐഡിയ സ്റ്റേജിൽ അപ്ലൈ ചെയ്തു, ഷോർട്ട്\u200cലിസ്റ്റ് ആയി.'), ('K', 'panel:approved', 'പക്ഷേ പൈസ അക്കൗണ്ടിൽ എത്തും മുൻപ് പ്രൈവേറ്റ് ലിമിറ്റഡ് കമ്പനി രജിസ്റ്റർ ചെയ്യണം.'), ('W', 'think:office', 'അതുകൊണ്ട് ഗ്രാന്റ് കിട്ടുന്നതിന് മുൻപ് തന്നെ കമ്പനി രജിസ്റ്റർ ചെയ്യേണ്ടി വരുമോ?'), ('K', 'panel:scale', 'അതെ, KSUM യൂണീക്ക് ഐഡിയും കമ്പനിയും ഉണ്ടെങ്കിൽ മാത്രമേ തുക അനുവദിക്കൂ.'), ('K', 'panel:calendar', 'അതുകൊണ്ട് നടപടിക്രമങ്ങൾ നേരത്തെ തന്നെ പൂർത്തിയാക്കി വെക്കുക.'), ('W', 'gag:shake', 'ഇത്രയും കടമ്പകൾ ഉണ്ടെന്ന് ഞാൻ കരുതിയില്ലേ!'), ('K', 'react:laugh', 'ശരിയായ പ്ലാനിങ് ഉണ്ടെങ്കിൽ കാര്യങ്ങൾ വളരെ എളുപ്പമാണ്.'), ('W', 'close', 'ഇനി പേടിക്കാതെ കാര്യങ്ങൾ ചെയ്യാം.')],
 'ഐഡിയ ഗ്രാന്റിന് മുമ്പ്\nകമ്പനി രജിസ്ട്രേഷൻ വേണം', topics.CTAS['sk'][0], example='ബെറ്റി', theme='faq', opener='notice',
 cap_ml='KSUM ഐഡിയ ഗ്രാന്റിന് അപേക്ഷിക്കാൻ കമ്പനി വേണോ? അപേക്ഷിക്കാം, പക്ഷെ ഫണ്ട് കിട്ടാൻ കമ്പനിയും യൂണീക്ക് ഐഡിയും വേണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Do you need a registered company before applying for a KSUM idea grant? You can apply early, but funds require registration and Unique ID. Comment your questions below.',
 cap_mg='KSUM ഐഡിയ ഗ്രാന്റിന് കമ്പനി വേണോ?')

desk('mk005', 'idea_stage', 'A', 'KSUM ഗ്രാന്റ്\nകിട്ടാൻ വഴി', [('W', 'wide', 'സത്യം പറ, അന്നയ്ക്ക് KSUM ഗ്രാന്റ് മുഴുവൻ ഒറ്റയടിക്ക് കിട്ടുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഗ്രാന്റ് ഗഡുക്കളായാണ് അക്കൗണ്ടിൽ എത്തുക.'), ('W', 'close', 'ഒറ്റയടിക്ക് തരാത്തത് എന്തുകൊണ്ടാണത്?'), ('K', 'panel:split', 'അവൾക്ക് കിട്ടിയ ഗ്രാന്റ് പകുതി തുക മാത്രമാണ് ആദ്യം നൽകിയത്.'), ('K', 'panel:docs', 'ബാക്കി തുക കിട്ടാൻ യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് വേണം.'), ('W', 'think:scale', 'ഈ തുക ഉപയോഗിച്ച് ശമ്പളം കൊടുക്കാൻ പറ്റുമോ?'), ('K', 'panel:cross', 'ഇല്ല, ഗ്രാന്റ് തുകയിൽ നിന്ന് ശമ്പളമോ വാടകയോ നൽകാൻ പാടില്ല.'), ('K', 'panel:shield', 'കൂടാതെ സ്വന്തം മാർജിൻ തുകയും ഇതിനൊപ്പം ചേർക്കണം.'), ('W', 'gag:papers', 'ഈ കണക്കുകൾ നോക്കി എന്റെ തല പെരുത്തു!'), ('K', 'wide', 'നിയമങ്ങൾ കൃത്യമായി പാലിച്ചാൽ ഗ്രാന്റ് സുരക്ഷിതമായി കൈപ്പറ്റാം.')],
 'ഗ്രാന്റ് തുക\nഗഡുക്കളായി മാത്രം', topics.CTAS['sk'][0], example='അന്ന', theme='faq', opener='bank',
 cap_ml='KSUM ഗ്രാന്റുകൾ എങ്ങനെയാണ് ലഭിക്കുന്നത്? ഗ്രാന്റ് തുക ഗഡുക്കളായാണ് ലഭിക്കുക, ഇതിന് യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് വേണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='How are KSUM grants disbursed? Grants are paid in tranches and require utilization certificates. Comment your questions below.',
 cap_mg='KSUM ഗ്രാന്റ് തുക കിട്ടാൻ എന്ത് ചെയ്യണം?')

