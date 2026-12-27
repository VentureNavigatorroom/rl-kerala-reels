# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud235', 'traditional_innovator', 'A', 'rooftop', 'നടത്തിയ ബിസിനസ്സ്\nപത്ത് വർഷം കഴിഞ്ഞു.\nഇനി അപേക്ഷിക്കാമോ?', [('A', 'wide', 'ശ്യാമേ, പത്ത് വർഷം കഴിഞ്ഞ കമ്പനിക്ക് സാധാരണ അംഗീകാരം കിട്ടില്ല.'), ('V', 'V', 'ആര്യേ, എന്നാൽ ഡീപ് ടെക് ആണെങ്കിൽ ഇളവുകൾ ഉണ്ടോ?'), ('A', 'A', 'ഇരുപത് വർഷം വരെ ഡീപ് ടെക് വിഭാഗത്തിൽ പരിഗണിക്കാം.'), ('V', 'wide', 'ശരിയായ വിഭാഗം തിരഞ്ഞെടുക്കാൻ ശ്രദ്ധിക്കുക.')],
 'കാലപരിധി നോക്കുക,\nശരിയായ അപേക്ഷ നൽകുക.', topics.CTAS['sui'][1], theme='crm',
 cap_ml='ബിസിനസ്സ് തുടങ്ങി പത്ത് വർഷം കഴിഞ്ഞാൽ സ്റ്റാർട്ടപ്പ് അംഗീകാരം കിട്ടുമോ? ഡീപ് ടെക് കമ്പനികളുടെ പ്രത്യേകതകൾ അറിയൂ.',
 cap_en='Can an older company get startup recognition? Learn about the time limits and deep tech rules.',
 cap_mg='ബിസിനസ്സ് തുടങ്ങി പത്ത് വർഷം കഴിഞ്ഞാൽ സ്റ്റാർട്ടപ്പ് അംഗീകാരം കിട്ടുമോ? BENEFITS എന്ന് കമന്റ് ചെയ്യൂ.')

duo('ud236', 'tech_founder', 'B', 'home', 'എല്ലാ സ്റ്റാർട്ടപ്പുകൾക്കും\nസർക്കാർ ഇളവുകൾ\nലഭ്യമാണോ?', [('A', 'wide', 'അരുണേ, പുതിയ ആശയങ്ങളുമായി പ്രവർത്തിക്കുന്നവർക്ക് അവസരമുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, എന്നാൽ എല്ലാ സ്ഥാപനങ്ങളും ഇതിൽ വരുമോ?'), ('A', 'A', 'വളർച്ചാ സാധ്യതയുള്ള ബിസിനസ്സ് മാതൃകകൾ വേണം.'), ('V', 'wide', 'ഇന്നൊവേഷൻ തന്നെയാടോ പ്രധാനം.')],
 'വ്യക്തമായ ലക്ഷ്യം,\nശരിയായ വഴി.', topics.CTAS['sui'][0], theme='faq',
 cap_ml='എല്ലാ പുതിയ സംരംഭങ്ങൾക്കും സർക്കാർ ആനുകൂല്യങ്ങൾ കിട്ടുമോ? ഏത് ধরণের ബിസിനസ്സുകൾക്കാണ് അർഹതയെന്ന് നോക്കാം.',
 cap_en='Do all new businesses qualify for startup benefits? Check what kind of business models are eligible.',
 cap_mg='എല്ലാ പുതിയ സംരംഭങ്ങൾക്കും സർക്കാർ ആനുകൂല്യങ്ങൾ കിട്ടുമോ? DPIIT എന്ന് കമന്റ് ചെയ്യൂ.')

duo('ud237', 'investor_ready', 'A', 'office', 'സർക്കാർ ആനുകൂല്യം\nതേടുന്ന സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, ബിസിനസ്സ് വികസിപ്പിക്കാൻ ആഗ്രഹിക്കുന്നവർ പലരുണ്ട്.'), ('V', 'V', 'നേഹ, എന്നാൽ ശരിയായ അംഗീകാരങ്ങളെക്കുറിച്ച് അറിവില്ല.'), ('A', 'A', 'ചെറുപ്പക്കാർക്ക് ഈ വിവരങ്ങൾ ഏറെ ഉപകാരപ്പെടും.'), ('V', 'wide', 'എല്ലാവരിലേക്കും ഈ അറിവ് എത്തിക്കുക.')],
 'സംരംഭകനായ\nകൂട്ടുകാരന് അയക്കൂ.', topics.CTAS['sui'][1], theme='crm',
 cap_ml='സ്റ്റാർട്ടപ്പ് അംഗീകാരങ്ങളെക്കുറിച്ചും ആനുകൂല്യങ്ങളെക്കുറിച്ചും അറിയേണ്ട കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this reel with a friend who is planning to build a startup and needs to know about recognition benefits.',
 cap_mg='സ്റ്റാർട്ടപ്പ് അംഗീകാരങ്ങളെക്കുറിച്ച് അറിയേണ്ട കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. BENEFITS എന്ന് കമന്റ് ചെയ്യൂ.')

desk('uk009', 'grant_seeker', 'A', 'സ്റ്റാർട്ടപ്പ് ടാക്സ് ഒഴിവ്\nതനിയെ കിട്ടുമോ?', [('W', 'wide', 'സ്റ്റാർട്ടപ്പ് ടാക്സ് ഒഴിവ് തനിയെ കിട്ടുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ സക്കീർ വേറെ അപേക്ഷ നൽകണം.'), ('W', 'close', 'അത് എവിടെയാണ് നൽകേണ്ടത്?'), ('K', 'panel:docs', 'അവൻ ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡിനാണ് അപേക്ഷിക്കേണ്ടത്.'), ('K', 'panel:approved', 'അവർ അംഗീകരിച്ചാൽ മാത്രമേ ടാക്സ് ഇളവ് ലഭിക്കൂ.'), ('W', 'think:calendar', 'അതെത്ര വർഷത്തേക്ക് കിട്ടും?'), ('K', 'panel:shield', 'ആദ്യത്തെ പത്ത് വർഷത്തിൽ മൂന്ന് വർഷം ലാഭത്തിന്റെ നൂറുശതമാനം.'), ('K', 'panel:tick', 'ഇത് പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്കും എൽഎൽപികൾക്കും മാത്രമാണ്.'), ('W', 'gag:papers', 'ഇത് ഞാൻ അറിഞ്ഞിരുന്നില്ല!'), ('K', 'react:laugh', 'ശരിയായി അറിഞ്ഞ് മുന്നോട്ട് പോകൂ.')],
 'ശരിയായി ചെയ്യൂ\nവിജയം നേടൂ', topics.CTAS['sui'][0], example='സക്കീർ', theme='faq', opener='certificate',
 cap_ml='DPIIT രജിസ്ട്രേഷൻ കിട്ടിയാൽ മാത്രം ടാക്സ് ഇളവ് ലഭിക്കില്ല. അതിനായി പ്രത്യേക അപേക്ഷ നൽകണം. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്കും എൽഎൽപികൾക്കും മാത്രമാണ് ഇത് ബാധകമാവുന്നത്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='DPIIT recognition does not automatically grant tax exemption. A separate application is required for eligible entities.',
 cap_mg='DPIIT recognition tax exemption application details for startups.')

