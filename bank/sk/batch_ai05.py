# sk: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md080', 'idea_stage', 'A', 'office', 'അക്കൗണ്ടിൽ ഗ്രാന്റ് തുക\nഎത്തുന്നില്ലേ?', [('A', 'wide', 'രാഹുലേ, ഇൻക്യുബേഷൻ അപ്ലൈ ചെയ്തു. ഗ്രാന്റ് തുക അക്കൗണ്ടിൽ വരുന്നില്ല.'), ('V', 'V', 'നേഹ, കെ എസ് യു എം പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്തിരുന്നോ?'), ('A', 'A', 'പോർട്ടൽ വഴി യൂണിക്ക് ഐഡി എടുത്ത ശേഷമേ പണം ലഭിക്കൂ.'), ('V', 'wide', 'ആദ്യം പോർട്ടൽ വഴി ഐഡി സ്വന്തമാക്കൂ.')],
 'പോർട്ടൽ ഐഡി ആദ്യം\nപണം പിന്നെ', topics.CTAS['sk'][0], theme='crm',
 cap_ml='കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ പദ്ധതികൾക്ക് പോർട്ടൽ ഐഡി നിർബന്ധമാണ്. അപേക്ഷ സമർപ്പിക്കുന്നതിന് മുൻപ് രജിസ്ട്രേഷൻ പൂർത്തിയാക്കൂ. KSUM സംശയങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ?',
 cap_en='KSUM Unique ID is mandatory for accessing startup schemes in Kerala. Complete your portal registration before applying for benefits. Have questions about KSUM?',
 cap_mg='Kerala Startup Mission schemes-nu portal ID nirbandham aanu. Application nalkunnathinu munpu registration poorthiyaakkoo. KSUM doubts undo?')

duo('md081', 'kerala_registered', 'A', 'library', 'പ്രൈവറ്റ് ലിമിറ്റഡ് ആയിട്ടും\nഗ്രാന്റ് കിട്ടിയില്ലേ?', [('A', 'wide', 'അനൂപേ, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയായിട്ടും ഗ്രാന്റ് കിട്ടിയില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, DPIIT അംഗീകാരവും MCA ആക്ടീവ് സ്റ്റാറ്റസും ഉണ്ടോ?'), ('A', 'A', 'ഗ്രാന്റുകൾക്ക് ഇവ രണ്ടും പോർട്ടലിൽ അനിവാര്യമാണ്.'), ('V', 'wide', 'കമ്പനി സ്റ്റാറ്റസ് എപ്പോഴും ചെക്ക് ചെയ്യണം.')],
 'ആക്ടീവ് സ്റ്റാറ്റസ്\nഎന്നും പ്രധാനം', topics.CTAS['sk'][0], theme='faq',
 cap_ml='കെ എസ് യു എം ഗ്രാന്റുകൾ ലഭിക്കാൻ DPIIT അംഗീകാരവും കമ്പനിക്ക് ആക്ടീവ് സ്റ്റാറ്റസും വേണം. പോർട്ടൽ വിശദാംശങ്ങൾ കൃത്യമാണോ എന്ന് പരിശോധിച്ചോ?',
 cap_en='DPIIT recognition and Active status at MCA are essential for startup grants in Kerala. Have you checked your company details on the portal?',
 cap_mg='KSUM grants labhikkaan DPIIT recognition-um MCA active status-um venam. Portal details krithyamaano enn urappakkiyo?')

duo('md083', 'idea_stage', 'A', 'home', 'കമ്പനി തുടങ്ങും മുൻപ്\nഐഡിയ ഗ്രാന്റോ?', [('A', 'wide', 'അരുണേ, കമ്പനി രജിസ്റ്റർ ചെയ്യുന്നതിന് മുൻപ് ഐഡിയ ഗ്രാന്റ് കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, മുൻകൂട്ടി അപേക്ഷിക്കാം, പക്ഷേ പണം കിട്ടാൻ വഴി വേണം.'), ('A', 'A', 'ഫണ്ട് കിട്ടും മുൻപ് കമ്പനിയും യൂണിക്ക് ഐഡിയും വേണം.'), ('V', 'wide', 'തുടക്കത്തിലേ പേപ്പർവർക്കുകൾ പൂർത്തിയാക്കൂ.')],
 'ഐഡിയയ്ക്കൊപ്പം\nരജിസ്ട്രേഷനും വേണം', topics.CTAS['sk'][0], theme='crm',
 cap_ml='ഐഡിയ ഗ്രാന്റിന് കമ്പനി രജിസ്ട്രേഷന് മുൻപ് അപേക്ഷിക്കാം. എന്നാൽ പണം ലഭിക്കുന്നതിന് മുൻപ് രജിസ്ട്രേഷനും പോർട്ടൽ ഐഡിയും വേണം. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='You can apply for an idea grant before registering your company, but incorporation and Unique ID are required before funds are released. Questions about early-stage grants?',
 cap_mg='Idea grant-nu company registration-u munpu apply cheyyam. Ennal money tharum munpu registration-um ID-yum venam. Doubts undo?')

duo('md084', 'women_founder', 'A', 'metro', 'ഗ്രാന്റ് പണം മുഴുവൻ\nഒന്നിച്ചു കിട്ടില്ലേ?', [('A', 'wide', 'കിരണേ, ഗ്രാന്റ് തുക മുഴുവൻ ഒറ്റത്തവണയായി കിട്ടുമെന്നാ വിചാരിച്ചത്.'), ('V', 'V', 'അഞ്ജലീ, അത് ഗഡുക്കളായിട്ടല്ലേ നൽകുന്നത്?'), ('A', 'A', 'ഗഡുക്കളായി കിട്ടാൻ റിപ്പോർട്ടും സ്വന്തം പങ്കാളിത്തവും വേണം.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞ് മുന്നോട്ട് പോകാം.')],
 'റിപ്പോർട്ട് നൽകൂ\nഅടുത്ത ഗഡു വാങ്ങൂ', topics.CTAS['sk'][0], theme='faq',
 cap_ml='കെ എസ് യു എം ഗ്രാന്റുകൾ ഘട്ടങ്ങളായാണ് നൽകുന്നത്. ഇടക്കാല റിപ്പോർട്ടും സ്വന്തം വിഹിതവും നൽകേണ്ടതുണ്ട്. അപേക്ഷിക്കാൻ തയ്യാറാണോ?',
 cap_en='KSUM innovation grants are paid in tranches based on interim reports and founder margin money. Ready to prepare your application?',
 cap_mg='KSUM innovation grants ghattangal aayi aanu nalkunnath. Interim report-um margin money-yum venam. Apply cheyyaan thayaaraano?')

duo('md085', 'returnee', 'A', 'rooftop', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന കൂട്ടുകാരന്\nഇതറിയാമോ?', [('A', 'wide', 'ശ്യാമേ, എന്റെ കൂട്ടുകാരൻ പുതിയൊരു സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ പോകുന്നു.'), ('V', 'V', 'ആര്യേ, അവൻ KSUM പോർട്ടലിൽ അക്കൗണ്ട് എടുത്തോ?'), ('A', 'A', 'കെ എസ് യു എം പദ്ധതികൾക്ക് യൂണിക്ക് ഐഡി നിർബന്ധമാണ്.'), ('V', 'wide', 'ഈ വിവരം അവനെ ഉടൻ അറിയിക്കൂ.')],
 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['sk'][0], theme='faq',
 cap_ml='കേരളത്തിൽ സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ പദ്ധതിയുണ്ടോ? KSUM ആനുകൂല്യങ്ങൾക്ക് യൂണിക്ക് ഐഡി നിർബന്ധമാണ്. പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to start a startup in Kerala? Unique ID is mandatory for KSUM benefits. Share this reel with your friend starting a new business!',
 cap_mg='Kerala-il startup thudangan plan undo? KSUM benefits-nu Unique ID nirbandham aanu. Puthiya business thudangunna ningalude koottukaranu ithu ayachu kodukkoo.')

duo('mt086', 'kerala_registered', 'A', 'beach', '3 കാര്യങ്ങൾ:\nKSUM ഗ്രാന്റിന് മുൻപ്', [('A', 'wide', 'നിഖിലേ, KSUM ഗ്രാന്റിന് അപേക്ഷിക്കും മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ദിവ്യേ, മൂന്ന് പ്രധാന കാര്യങ്ങൾ ചെക്ക് ചെയ്യണം.'), ('A', 'A', 'യൂണിക്ക് ഐഡി, DPIIT സർട്ടിഫിക്കറ്റ്, MCA ആക്ടീവ് സ്റ്റാറ്റസ്.'), ('V', 'wide', 'ഇവയുണ്ടെങ്കിൽ പ്രക്രിയകൾ എളുപ്പമാകും.')],
 'മുൻകൂട്ടി തയ്യാറാകൂ\nഅവസരങ്ങൾ നേടൂ', topics.CTAS['sk'][0], theme='tip',
 cap_ml='ഗ്രാന്റ് അപേക്ഷകൾ സമർപ്പിക്കുന്നതിന് മുൻപ് യൂണിക്ക് ഐഡി, DPIIT അംഗീകാരം, ആക്ടീവ് കമ്പനി സ്റ്റാറ്റസ് എന്നിവ ഉറപ്പാക്കുക. കൂടുതൽ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ?',
 cap_en='Before applying for startup grants, check your Unique ID, DPIIT recognition, and active MCA status. Want to learn more about registration?',
 cap_mg='Grant applications nalkunnathinu munpu Unique ID, DPIIT recognition, MCA active status enniva urappakkuk. Kooduthal ariyan parayo?')
