# hire tips 02 (3 Dec, 08:17 slot, session B): tip reels as duo3d scenes, theme="tip". Facts only from topics.FACTS_HIRE.
# Curriculum angles: 7 where to find people, 8 probation and onboarding, 5 references with consent, 10 thresholds 10 / 20.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CH, CI = topics.CTA_HIRING, topics.CTA_INTERVIEW

# tip: where to look first (angle 7)
duo('hxt005', 'first_employee', 'A', 'bakery', 'ഒരു പോസ്റ്റർ ഇട്ടു.\nരണ്ടാഴ്ചയായി.\nഒരു കോൾ പോലുമില്ല', [
 ('A', 'wide', 'സാബു, ബേക്കറിയിൽ ഒരാളെ വേണം. ചില്ലിൽ പോസ്റ്റർ ഒട്ടിച്ചിട്ട് രണ്ടാഴ്ചയായി, ആരും വന്നില്ല.'),
 ('V', 'V', 'ജിഷ, ഒരു വഴി മാത്രം നോക്കല്ലേ. പരിചയക്കാരുടെ റെഫറൽ, ജോബ് പോർട്ടൽ, കോളേജ് പ്ലേസ്മെന്റ് സെൽ, നാട്ടിലെ ഗ്രൂപ്പുകൾ.'),
 ('A', 'A', 'എല്ലായിടത്തും ഒരേ കുറിപ്പ് മതിയോ?'),
 ('V', 'V', 'മതി: ജോലി, സമയം, സ്ഥലം, ശമ്പള റേഞ്ച്. വ്യക്തമായ കുറിപ്പിന് ശരിയായ ആൾ വിളിക്കും.'),
 ('A', 'wide', 'ഒരു ചില്ല് പോരാ, നാല് വാതിൽ വേണം.')],
 'ഒരു ചില്ല് പോരാ,\nനാല് വാതിൽ വേണം', CH, theme='tip',
 cap_ml='ആളെ കിട്ടുന്നില്ലേ? റെഫറൽ, ജോബ് പോർട്ടൽ, കോളേജ് പ്ലേസ്മെന്റ് സെൽ, നാട്ടിലെ ഗ്രൂപ്പുകൾ എന്നിവയിൽ ഒരേ വ്യക്തമായ കുറിപ്പ് ഇടൂ: ജോലി, സമയം, സ്ഥലം, ശമ്പള റേഞ്ച്. നിങ്ങൾക്ക് നല്ല ആളെ കിട്ടിയത് എവിടെ നിന്നാ?',
 cap_en='No one applying? Post the same clear note through referrals, job portals, college placement cells and local groups: the job, hours, place and pay band. Where did you find your best hire?',
 cap_mg='Aale kittunnille? Referral, job portal, college placement cell, naattile groups ennivayil ore vyakthamaaya kurippu idu: joli, samayam, sthalam, shambala range. Ningalkku nalla aale kittiyathu evide ninna?')

# tip: written probation goals (angle 8)
duo('hxt006', 'shop_staff', 'B', 'textile', 'മൂന്നാം മാസം:\n"നീ ശരിയാവില്ല."\n"എന്താ ശരിയാവേണ്ടത്?"', [
 ('A', 'wide', 'പ്രകാശ്, പുതിയ സെയിൽസ് പയ്യനോട് പ്രൊബേഷൻ കഴിഞ്ഞു, ശരിയാവില്ല എന്ന് പറഞ്ഞു. അവൻ ചോദിച്ചു എന്താ ശരിയാവേണ്ടിയിരുന്നത്.'),
 ('V', 'V', 'രമ്യ, പ്രൊബേഷൻ എന്നാൽ ജോലി ഉറപ്പാകും മുമ്പുള്ള പരീക്ഷണ കാലം. അതിന്റെ ലക്ഷ്യങ്ങൾ ആദ്യ ദിവസം എഴുതി കൊടുക്കണം.'),
 ('A', 'A', 'പിന്നെ ഇടയ്ക്ക്?'),
 ('V', 'V', 'മാസത്തിൽ ഒരു ചെറിയ സംസാരം. എവിടെ എത്തി, എന്ത് മാറ്റണം. അവസാനം ആർക്കും അത്ഭുതം ഉണ്ടാവരുത്.'),
 ('A', 'wide', 'ലക്ഷ്യം ആദ്യം, വിധി അവസാനം.')],
 'ലക്ഷ്യം ആദ്യം,\nവിധി അവസാനം', CH, theme='tip',
 cap_ml='പ്രൊബേഷൻ (ജോലി ഉറപ്പാകും മുമ്പുള്ള പരീക്ഷണ കാലം) ലക്ഷ്യങ്ങൾ ആദ്യ ദിവസം തന്നെ എഴുതി കൊടുക്കൂ, മാസത്തിൽ ഒരിക്കൽ ചെറിയ റിവ്യൂ. അവസാനം ആർക്കും അത്ഭുതം വേണ്ട. നിങ്ങളുടെ പ്രൊബേഷൻ ലക്ഷ്യങ്ങൾ എഴുതിയതാണോ?',
 cap_en='Write probation (the trial period before a job is confirmed) goals on day one and hold a short review every month. Nobody should be surprised at the end. Are your probation goals written down?',
 cap_mg='Probation (joli urappaakum mumbulla pareekshana kaalam) lakshyangal aadya divasam thanne ezhuthi kodukku, maasathil orikkal cheriya review. Avasaanam aarkkum athbhutham venda. Ningalude probation lakshyangal ezhuthiyathaano?')

# tip: references only with written consent (angle 5)
duo('hxt007', 'hiring_mistake', 'A', 'courier', 'പഴയ ഓഫീസിൽ\nരഹസ്യമായി വിളിച്ചു.\nഅവൻ അറിഞ്ഞു.', [
 ('A', 'wide', 'അരവിന്ദ്, പുതിയ ഡ്രൈവറുടെ പഴയ കമ്പനിയിൽ ഞാൻ അവനോട് പറയാതെ വിളിച്ചു. അവൻ അറിഞ്ഞു, ദേഷ്യത്തിലാ.'),
 ('V', 'V', 'ജയ, റെഫറൻസും ബാക്ക്ഗ്രൗണ്ട് ചെക്കും ഉദ്യോഗാർത്ഥിയുടെ എഴുതിയ സമ്മതം വാങ്ങിയിട്ട് മാത്രം.'),
 ('A', 'A', 'സമ്മതം എങ്ങനെ വാങ്ങും?'),
 ('V', 'V', 'ആരെ വിളിക്കും, എന്ത് ചോദിക്കും എന്ന് ഒരു ഫോമിൽ എഴുതി ഒപ്പിടീക്കുക. ആളുടെ നമ്പർ അവരിൽ നിന്ന് തന്നെ.'),
 ('A', 'wide', 'ചോദിച്ചിട്ട് വിളിക്ക്, ഒളിച്ചല്ല.')],
 'ചോദിച്ചിട്ട് വിളിക്ക്,\nഒളിച്ചല്ല', CI, theme='tip',
 cap_ml='റെഫറൻസ് വിളിക്കുന്നതും ബാക്ക്ഗ്രൗണ്ട് ചെക്കും ഉദ്യോഗാർത്ഥിയുടെ എഴുതിയ സമ്മതത്തോടെ മാത്രം. ആരെ വിളിക്കും, എന്ത് ചോദിക്കും എന്ന് ഫോമിൽ എഴുതി ഒപ്പ് വാങ്ങൂ. നിങ്ങൾ റെഫറൻസ് വിളിക്കാറുണ്ടോ?',
 cap_en="Call references and run background checks only with the candidate's written consent. Put who you will call and what you will ask on a signed form. Do you call references?",
 cap_mg='Reference vilikkunnathum background check-um udyogaarthiyude ezhuthiya sammathathode maathram. Aare vilikkum, enthu chodikkum ennu form-il ezhuthi oppu vaangu. Ningal reference vilikkaarundo?')

# tip: count heads at 10 and 20 (angle 10, link pay, team)
duo('hxt008', 'first_employee', 'C', 'pharmacy', 'ഒമ്പതാമത്തെ ആളെ എടുത്തു.\nപത്താമത്തേത് വരുമ്പോൾ\nനിയമം മാറും', [
 ('A', 'wide', 'പ്രവീൺ, മെഡിക്കൽ ഷോപ്പ് ചെയിനിൽ ഇപ്പോൾ ഒമ്പത് പേർ. ഒരാളെ കൂടി എടുക്കണം. വല്ലതും മാറുമോ?'),
 ('V', 'V', 'സിനി, പത്ത് ആയാൽ ESIC, അതായത് ജീവനക്കാരുടെ ആരോഗ്യ ഇൻഷുറൻസ്, പിന്നെ POSH ഇന്റേണൽ കമ്മിറ്റിയും.'),
 ('A', 'A', 'ഇരുപത് ആയാലോ?'),
 ('V', 'V', 'EPF, അതായത് പ്രോവിഡന്റ് ഫണ്ട്. ഇന്റേണും പാർട്ട് ടൈമും POSH എണ്ണത്തിൽ കൂട്ടും. എടുക്കും മുമ്പേ എണ്ണം നോക്ക്.'),
 ('A', 'wide', 'പത്തും ഇരുപതും, രണ്ട് വാതിൽ.')],
 'പത്തും ഇരുപതും,\nരണ്ട് വാതിൽ', CH, theme='tip',
 cap_ml='ടീം 10 ആകുമ്പോൾ ESIC (ജീവനക്കാരുടെ ആരോഗ്യ ഇൻഷുറൻസ്) പിന്നെ POSH ഇന്റേണൽ കമ്മിറ്റി; 20 ആകുമ്പോൾ EPF (പ്രോവിഡന്റ് ഫണ്ട്). ഇന്റേണും പാർട്ട് ടൈമും POSH എണ്ണത്തിൽ വരും. നിങ്ങളുടെ ടീമിൽ ഇപ്പോൾ എത്ര പേർ?',
 cap_en='At 10 people: ESIC (employee health insurance) and a POSH Internal Committee; at 20: EPF (provident fund). Interns and part-timers count for POSH. How many are on your team now?',
 cap_mg='Team 10 aakumbol ESIC (jeevanakkaarude aarogya insurance) pinne POSH Internal Committee; 20 aakumbol EPF (provident fund). Intern-um part time-um POSH ennathil varum. Ningalude team-il ippol ethra per?')
