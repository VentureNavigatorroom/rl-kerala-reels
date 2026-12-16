# gtm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd108', 'first_customers', 'A', 'classroom', 'എല്ലാവരും വാങ്ങുമെന്ന് ചിന്തിച്ചോ?\nഒരാൾ മാത്രം തിരയൂ\nനിങ്ങളുടെ GTM തെറ്റായാൽ ഓർഡർ ഇല്ല', [('A', 'wide', 'ആദർശേ, പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ ആദ്യം ആരാണ് വാങ്ങാൻ പോകുന്നത്?'), ('V', 'V', 'നിമ്മീ, എല്ലാവരും വാങ്ങുമല്ലോ എന്ന് ചിന്തയുണ്ടോ?'), ('A', 'A', 'ഒരു നിശ്ചിത വിഭാഗം, ഒരിടം, ഒരു പ്രശ്നം മാത്രം നോക്ക്.'), ('V', 'wide', 'എല്ലാവർക്കും വിൽക്കാൻ ശ്രമിച്ചാൽ ആരും വാങ്ങില്ല.')],
 'ഒരാളിനായി വിൽക്കൂ\nപിന്നെ വളരൂ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='പുതിയ ബിസിനസിൽ ആദ്യ കസ്റ്റമർ ആരാണെന്ന് കൃത്യമായി നിർണ്ണയിക്കുക. ഒരു നിശ്ചിത വിഭാഗം, ഒരിടം, ഒരു പ്രശ്നം മാത്രം ശ്രദ്ധിക്കുക. നിങ്ങളുടെ ആദ്യ ലക്ഷ്യം ആര്?',
 cap_en='Identify your first customer clearly in a new business. Focus on one niche, one location, and one problem. Who is your first target?',
 cap_mg='Puthiya business-il aartha customer aara? Nirnchita vibhagam, orim, oru prashnam. Ngingalude aartha target aare?')

duo('jmd109', 'local_shop_gtm', 'B', 'home', 'കട തുറന്നു. ആളുകൾ അറിഞ്ഞില്ല\nലോക്കൽ ഹോട്ടൽ മാത്രം\nനിങ്ങളുടെ GTM റൂട്ട് ശരിയോ?', [('A', 'wide', 'അരുണേ, കട തുറന്നു, പക്ഷേ അടുത്തുള്ള ആളുകൾ അറിഞ്ഞില്ല.'), ('V', 'V', 'സ്നേഹേ, എങ്ങനെയാണ് ആദ്യ വെക്കേഷൻ കിട്ടി വേണ്ടത്?'), ('A', 'A', 'അവിടെ സമയം ചെലവഴിക്കുന്നവർ; ഒരു ചാനൽ മാത്രം. വാട്സ്ആപ്പ് അല്ലെങ്കിൽ ഗൂഗിൾ പ്രൊഫൈൽ.'), ('V', 'wide', 'ഒരിടം മുഴുവൻ തെറ്റിയാൽ പരസ്യം വേണ്ട.')],
 'ഒരിടം മുഴുവൻ\nഅങ്ങനെ വളരൂ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='ലോക്കൽ ബിസിനസിൽ ആദ്യം ഒരു ചാനൽ മാത്രം ഉപയോഗിക്കുക. ആളുകൾ സമയം ചെലവഴിക്കുന്ന ഇടം കണ്ടെത്തുക. നിങ്ങളുടെ കടയുടെ പ്രധാന ചാനൽ ഏതാണ്?',
 cap_en="Use only one channel first for local business. Find where people spend their time. What is your shop's main channel?",
 cap_mg='Local business-il ekkum channel mutherum. Aalukal samayam chelvathundum idam. Ngingalude kadu pradhana channel ethan?')

duo('jmd110', 'd2c_launch', 'B', 'rooftop', 'മാർക്കറ്റ്പ്ലേസിൽ ഓർഡർ വരുന്നു\nപക്ഷേ കസ്റ്റമർ ആരെന്നറിയില്ല\nനിങ്ങളുടെ GTM ഡാറ്റ ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ഓൺലൈൻ മാർക്കറ്റ്പ്ലേസിൽ ഓർഡർ വരുന്നു, പക്ഷേ കസ്റ്റമർ ആരാ?'), ('V', 'V', 'ആര്യേ, മാർക്കറ്റ്പ്ലേസ് കമ്മീഷൻ കഴിഞ്ഞാൽ ലാഭം എപ്പോൾ?'), ('A', 'A', 'ഓരോ കസ്റ്റമറെ കിട്ടാനുള്ള ചെലവും, അവർ നൽകുന്ന മൂല്യവും താരതമ്യം ചെയ്യുക.'), ('V', 'wide', 'ലാഭമില്ലാത്ത ചാനലുകളിൽ വിൽപ്പന നിലത്താക്കുക.')],
 'ലാഭം ഇല്ലേ\nചാനൽ അടയ്ക്കൂ', topics.CTAS['gtm'][0], theme='new',
 cap_ml='ഓൺലൈൻ വിൽപ്പനയിൽ ഓർഡർ വന്നാലും ലാഭം ഉണ്ടോ എന്ന് പരിശോധിക്കുക. കസ്റ്റമർ കിട്ടാനുള്ള ചെലവ് നോക്കുക. നിങ്ങളുടെ ഓൺലൈൻ ലാഭം എങ്ങനെ?',
 cap_en='Check if there is profit in online sales, even with orders. Look at the cost to win each customer. How is your online profit?',
 cap_mg='Online vilpanil order vannalum labham undo? Customer kittanullu chelavum nokku. Ngingalude online labham engane?')

duo('jmd112', 'first_customers', 'B', 'gym', 'ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ\nഒരാൾ മാത്രം തിരയൂ\nനിങ്ങളുടെ GTM റൂട്ട് ശരിയോ?', [('A', 'wide', 'ജസ്റ്റിനേ, കോപ്പി ചെയ്ത് ഷെയർ ചെയ്താൽ മതി.'), ('V', 'V', 'റിയാ, ആരാണത്? ഒരു ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തോട്.'), ('A', 'A', 'ഒരു നിശ്ചിത വിഭാഗം,ഒരിടം,ഒരു പ്രശ്നം മാത്രം നോക്കും.'), ('V', 'wide', 'എല്ലാവർക്കും വിൽക്കാൻ ശ്രമിച്ചാൽ പരാജയം.')],
 'ഒരാളിനായി\nവിൽക്കൂ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='ഒരാളിനായി വിൽക്കുക. എല്ലാവർക്കും വിൽക്കാൻ ശ്രമിക്കരുത്. നിങ്ങളുടെ അവരുടെ ഒരാൾ ആര്? അവർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Sell to one person. Do not try to sell to everyone. Who is that one person for you? Send this video to them.',
 cap_mg='Oraar-naay vilukku. Elavar-kum vilkanam shramikaruth. Ngingalude avar oraaar aaru? Avar-ku e video ayachu kodukku.')

