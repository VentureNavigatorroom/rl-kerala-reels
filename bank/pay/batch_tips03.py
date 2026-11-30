# pay tips 03 (30 Nov, 12:17 slot): tip reels as duo3d scenes. theme="tip". Facts only from topics.FACTS_PAY. No fees, no promised incentive.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_ESIC, CTA_PAYROLL = topics.CTA_ESIC, topics.CTA_PAYROLL

# tip: ESIC vs EPF side by side (staff count and wage ceiling)
duo("pyt004", "ten_staff", "B", "garage", "ESIC-ഉം EPF-ഉം\nഒന്നാണോ?\n2 നമ്പർ മതി", [
 ("V","wide","ഐശ്വര്യേ, ESIC-ഉം EPF-ഉം എപ്പോഴും കൂടിക്കുഴയും. രണ്ട് നമ്പർ വെച്ച് ഒന്ന് വേർതിരിച്ച് പറയാമോ?"),
 ("A","A","ജിതിനേ, ESIC ജോലിക്കാരുടെ ഇൻഷുറൻസ്. 10-ഓ കൂടുതലോ സ്റ്റാഫ്, മാസം 21,000 രൂപ വരെ ശമ്പളം."),
 ("V","V","EPF പ്രൊവിഡന്റ് ഫണ്ട്, ഭാവിക്കുള്ള സമ്പാദ്യം. 20-ഓ കൂടുതലോ സ്റ്റാഫ്."),
 ("A","A","EPF ശമ്പള പരിധി 2026 സെപ്റ്റംബർ 17 മുതൽ മാസം 25,000 രൂപ. പഴയ 15,000 ഇനി ഇല്ല."),
 ("V","wide","10 ആയാൽ ഇൻഷുറൻസ്, 20 ആയാൽ സമ്പാദ്യവും.")],
 "ESIC 10+ / 21,000\nEPF 20+ / 25,000", CTA_PAYROLL, theme="tip",
 cap_ml="ESIC-ഉം EPF-ഉം ഒറ്റനോട്ടത്തിൽ: ESIC (ജോലിക്കാർക്കുള്ള ഇൻഷുറൻസ്) 10-ഓ കൂടുതലോ സ്റ്റാഫ് ഉള്ളിടത്ത്, മാസം 21,000 രൂപ വരെ ശമ്പളം. EPF (പ്രൊവിഡന്റ് ഫണ്ട്) 20-ഓ കൂടുതലോ സ്റ്റാഫ് ഉള്ളിടത്ത്, ശമ്പള പരിധി 2026 സെപ്റ്റംബർ 17 മുതൽ മാസം 25,000 രൂപ. നിങ്ങളുടെ സ്ഥാപനത്തിൽ എത്ര പേരുണ്ട്?",
 cap_en="ESIC and EPF at a glance: ESIC (workers' insurance) at 10+ employees, for wages up to 21,000 rupees a month. EPF (provident fund) at 20+ employees, wage ceiling 25,000 rupees a month from 17 Sep 2026. How many staff do you have?",
 cap_mg="ESIC-um EPF-um ottanottathil: ESIC (jolikkaarkkulla insurance) 10-o kooduthalo staff ullidathu, maasam 21,000 rupees vare shambalam. EPF (provident fund) 20-o kooduthalo staff ullidathu, shambala paridhi 2026 September 17 muthal maasam 25,000 rupees. Ningalude sthaapanathil ethra perundu?")

# tip: three things the Labour Codes changed for a small employer
duo("pyt005", "first_hire", "B", "salon", "ലേബർ കോഡുകൾ വന്നു.\nചെറിയ സ്ഥാപനം\nമാറ്റേണ്ട 3 കാര്യം", [
 ("A","wide","വിനീതേ, നാല് ലേബർ കോഡുകൾ 2025 നവംബർ 21 മുതൽ നിലവിലുണ്ട്. പഴയ തൊഴിൽ നിയമങ്ങൾക്ക് പകരം വന്ന പുതിയ ദേശീയ നിയമങ്ങൾ."),
 ("A","A","ഒന്ന്: ഓരോ ജോലിക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കണം. വാട്സാപ്പ് മെസേജ് പോരാ."),
 ("V","V","രണ്ട്: അലവൻസുകൾ ശമ്പളത്തിന്റെ 50%-ൽ കൂടിയാൽ, കൂടുതലുള്ള ഭാഗം വേതനത്തിൽ തിരിച്ചുകൂട്ടും."),
 ("A","A","മൂന്ന്: PF, ESI കണക്ക് ആ വേതനം വെച്ചാ. സോഫ്റ്റ്‌വെയറിലെ പഴയ സെറ്റിംഗ് ഒന്ന് നോക്കണം."),
 ("V","wide","നിയമം മാറിയാൽ, സ്ലിപ്പും മാറണം.")],
 "ലെറ്റർ, 50% നിയമം,\nപുതിയ വേതന കണക്ക്", CTA_PAYROLL, theme="tip",
 cap_ml="ലേബർ കോഡുകൾ (2025 നവംബർ 21 മുതൽ നിലവിലുള്ള നാല് പുതിയ ദേശീയ തൊഴിൽ നിയമങ്ങൾ) വന്നപ്പോൾ ചെറിയ സ്ഥാപനങ്ങൾ നോക്കേണ്ടത്: ഓരോ ജോലിക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ; ശമ്പളത്തിന്റെ 50%-ൽ കൂടുതൽ അലവൻസ് ആണെങ്കിൽ ആ ഭാഗം വേതനത്തിൽ കൂട്ടും; PF, ESI കണക്കുകൾ അതനുസരിച്ച്. നിങ്ങൾ ഇതിൽ ഏതാണ് മാറ്റിയത്?",
 cap_en="What the Labour Codes (four national labour laws in force from 21 Nov 2025) mean for a small employer: an appointment letter for every worker; allowances above 50% of pay are added back to wages; PF and ESI follow that wage figure. Which of these have you changed?",
 cap_mg="Labour Codes (2025 November 21 muthal nilavilulla naalu puthiya desheeya thozhil niyamangal) vannappol cheriya sthaapanangal nokkendathu: oro jolikkaaranum appointment letter; shambalathinte 50%-il kooduthal allowance aanenkil aa bhaagam vethanathil koottum; PF, ESI kanakkukal athanusarichu. Ningal ithil ethaanu maattiyathu?")
